"""Full text of every PDF on the site, for readers and AI tools.

For each PDF under pdf/ this extracts the text page by page (pdftotext, with
OCR from tesseract for any page that has an image but almost no text layer),
keeps a cache in _src/textcache/ keyed by the PDF's checksum, and returns the
pages so seo.py can write:

  documents/<slug>/text/            the full text as plain HTML, page by page
  documents/<slug>/text/2/ ...      further parts when a document is long
  text/<slug>.md, text/<slug>-2.md  the same text as Markdown

The PDFs themselves are never changed. Each part stays under PART_CHARS
characters so web fetchers that cut off long pages still get a whole part.
"""
import hashlib
import json
import os
import re
import statistics
import subprocess
import tempfile

PART_CHARS = 90000
LOW_WORDS = 40
CACHE_VERSION = 2


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ocr_page(pdf, n):
    with tempfile.TemporaryDirectory() as td:
        base = os.path.join(td, "p")
        subprocess.run(["pdftoppm", "-r", "300", "-gray", "-png", "-f", str(n), "-l", str(n), pdf, base],
                       capture_output=True, timeout=180)
        pngs = [f for f in os.listdir(td) if f.endswith(".png")]
        if not pngs:
            return ""
        r = subprocess.run(["tesseract", os.path.join(td, pngs[0]), "-", "--psm", "3"],
                           capture_output=True, text=True, timeout=300)
        return r.stdout


def extract_pages(pdf):
    out = subprocess.run(["pdftotext", "-enc", "UTF-8", pdf, "-"], capture_output=True, text=True, timeout=600).stdout
    pages = out.split("\f")
    if pages and not pages[-1].strip():
        pages = pages[:-1]
    result = []
    for n, t in enumerate(pages, 1):
        words = len(t.split())
        rec = {"text": t, "ocr": False}
        if words < LOW_WORDS:
            o = ocr_page(pdf, n)
            if len(o.split()) > max(2 * words, words + 20):
                rec = {"text": o, "ocr": True}
        result.append(rec)
    return result


def cached_pages(root, rel_pdf):
    slug = os.path.splitext(os.path.basename(rel_pdf))[0]
    cache_dir = os.path.join(root, "_src", "textcache")
    os.makedirs(cache_dir, exist_ok=True)
    cpath = os.path.join(cache_dir, slug + ".json")
    digest = sha256(os.path.join(root, rel_pdf))
    if os.path.exists(cpath):
        c = json.load(open(cpath))
        if c.get("sha256") == digest and c.get("version") == CACHE_VERSION:
            return c["pages"]
    pages = extract_pages(os.path.join(root, rel_pdf))
    json.dump({"version": CACHE_VERSION, "pdf": rel_pdf, "sha256": digest, "pages": pages},
              open(cpath, "w"), ensure_ascii=False, indent=0)
    return pages


ROMAN = re.compile(r"^(?=[ivxlc]+$)c{0,3}(xc|xl|l?x{0,3})(ix|iv|v?i{0,3})$")
BARE = re.compile(r"[-–(]?\s*(\d{1,4})\s*[-–)]?")


def _candidates(text):
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    edge = lines[:6] + lines[-3:]
    arabic, roman = [], []
    for l in edge:
        m = BARE.fullmatch(l)
        if m:
            arabic.append(int(m.group(1)))
        elif len(l) <= 6 and ROMAN.match(l):
            roman.append(l)
    for l in lines[:3] + lines[-3:]:
        m = re.match(r"^\d{1,3}\s+[A-Z][A-Z .’'&]{4,}\s(\d{1,4})$", l)
        if m:
            return [int(m.group(1))] * 3, roman
    for l in lines[:3]:
        m = re.match(r"^\d{4}\]\s.*?\s(\d{1,4})$", l) or re.match(r"^(\d{1,4})\s+\S.*\[Vol\.", l)
        if m:
            arabic.append(int(m.group(1)))
    return arabic, roman


def printed_pages(pages):
    """The page number printed on each page, where it can be read with confidence.

    A number counts when it fits a run of at least three pages with the same
    offset from the PDF page. A run that only repeats the PDF page (offset 0,
    as repositories stamp on every page) gives way to the publisher's own
    numbers when those cover much of the document. Lower-case roman numerals
    count only in front matter, before the first numbered page."""
    cands = [_candidates(p["text"]) for p in pages]
    counts = {}
    for n, (ar, _) in enumerate(cands, 1):
        for v in set(ar):
            counts[v - n] = counts.get(v - n, 0) + 1
    good = {o for o, c in counts.items() if c >= 3 or (c >= 1 and len(pages) <= 3)}
    if 0 in good and any(o != 0 and counts[o] >= 0.3 * len(pages) for o in good):
        good.discard(0)
    out, seen_arabic = [], False
    for n, (ar, ro) in enumerate(cands, 1):
        hit = [v for v in ar if v - n in good]
        if hit:
            best = max(hit, key=lambda v: counts[v - n])
            out.append(str(best))
            seen_arabic = True
        elif ro and not seen_arabic:
            out.append(ro[0])
        else:
            out.append("")
    return out


def printed_page(lines):
    """Kept for callers that look at one page alone."""
    return printed_pages([{"text": "\n".join(lines)}])[0]


def paragraphs(text, printed=""):
    """Join the lines of one page into paragraphs and repair words split at line ends.

    A line that is only the printed page number is dropped, since the page
    heading already gives it."""
    text = text.replace("\u00ad", "").replace("\r", "")
    lines = [l.rstrip() for l in text.split("\n")]
    if printed:
        idx = [i for i, l in enumerate(lines) if l.strip()]
        for i in idx[:6] + idx[-3:]:
            if re.fullmatch(r"[-–(]?\s*" + re.escape(printed) + r"\s*[-–)]?", lines[i].strip(), re.I):
                lines[i] = ""
                break
    lens = [len(l.strip()) for l in lines if len(l.strip()) > 25]
    full = statistics.median(lens) if lens else 60
    paras, cur = [], ""
    prev_len = 0
    for raw in lines:
        l = raw.strip()
        if not l:
            if cur:
                paras.append(cur)
                cur = ""
            prev_len = 0
            continue
        if cur and prev_len >= 0.8 * full and not re.search(r"[:]$", cur):
            if re.search(r"[A-Za-z]-$", cur) and re.match(r"[a-z]", l):
                cur = cur[:-1] + l
            else:
                cur += " " + l
        else:
            if cur:
                paras.append(cur)
            cur = l
        prev_len = len(l)
    if cur:
        paras.append(cur)
    # a footnote number left on its own line belongs with the note that follows it
    merged = []
    for p in paras:
        if merged and re.fullmatch(r"\*?\d{1,3}\.?", merged[-1].strip()):
            merged[-1] = merged[-1].strip() + " " + p
        else:
            merged.append(p)
    return [re.sub(r"[ \t]+", " ", p) for p in merged]


def build_parts(pages):
    """Split pages into parts of at most PART_CHARS characters."""
    parts, cur, size = [], [], 0
    for n, p in enumerate(pages, 1):
        t = len(p["text"])
        if cur and size + t > PART_CHARS:
            parts.append(cur)
            cur, size = [], 0
        cur.append(n)
        size += t
    if cur:
        parts.append(cur)
    return parts


def quality(pages):
    words = [len(p["text"].split()) for p in pages]
    alltext = "".join(p["text"] for p in pages)
    bad = alltext.count("�")
    return {"pages": len(pages), "words": sum(words),
            "low_text_pages": [n for n, w in enumerate(words, 1) if w < LOW_WORDS],
            "ocr_pages": [n for n, p in enumerate(pages, 1) if p["ocr"]],
            "replacement_chars": bad}


def collect(root):
    """Extract (or load from cache) every PDF under pdf/. Returns {rel_pdf: info}."""
    out = {}
    for dp, _, fs in os.walk(os.path.join(root, "pdf")):
        if os.path.relpath(dp, root).startswith(os.path.join("pdf", "section-321-appendix")):
            continue  # the Section 321(a) appendix has its own OCR'd Markdown (jobs_docs.py)
        for f in sorted(fs):
            if not f.endswith(".pdf"):
                continue
            rel = os.path.relpath(os.path.join(dp, f), root)
            pages = cached_pages(root, rel)
            slug = os.path.splitext(f)[0]
            out[rel] = {"slug": slug, "pages": pages, "parts": build_parts(pages), "quality": quality(pages)}
    return out


def part_url(slug, k):
    return f"documents/{slug}/text/" + ("" if k == 1 else f"{k}/")


def md_name(slug, k):
    return f"text/{slug}" + ("" if k == 1 else f"-{k}") + ".md"

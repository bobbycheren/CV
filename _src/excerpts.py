"""Render highlighted page pictures from PDFs the site already hosts.

Each excerpt names a PDF, a page, the exact phrases to highlight, and how much
of the page to show. Phrases are matched word for word against the PDF's own
text layer, so a highlight can only fall on words that are really on the page.
"""
import os, re, subprocess, sys, tempfile, html
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DPI = 130

def words(pdf, page):
    out = subprocess.run(["pdftotext", "-f", str(page), "-l", str(page), "-bbox-layout", pdf, "-"],
                         capture_output=True, text=True).stdout
    pw = float(re.search(r'<page width="([\d.]+)" height="([\d.]+)"', out).group(1))
    ph = float(re.search(r'<page width="([\d.]+)" height="([\d.]+)"', out).group(2))
    ws = []
    for line in re.findall(r"<line[^>]*>(.*?)</line>", out, re.S):
        for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', line):
            ws.append((float(m[1]), float(m[2]), float(m[3]), float(m[4]), html.unescape(m[5])))
    return ws, pw, ph

def ocr_words(pdf, page, dpi=300):
    """Word boxes from Tesseract, for scanned pages with no usable text layer.
    Coordinates come back in PDF points, the same units words() uses."""
    import pymupdf
    pg = pymupdf.open(pdf)[page - 1]
    pw, ph = pg.rect.width, pg.rect.height
    with tempfile.TemporaryDirectory() as d:
        pg.get_pixmap(dpi=dpi).save(f"{d}/o.png")
        tsv = subprocess.run(["tesseract", f"{d}/o.png", "-", "--psm", "1", "tsv"],
                             capture_output=True, text=True).stdout
    k = 72 / dpi
    ws = []
    for row in tsv.splitlines()[1:]:
        c = row.split("\t")
        if len(c) == 12 and c[11].strip() and float(c[10]) >= 0:
            l, t, w, h = (int(v) for v in c[6:10])
            ws.append((l * k, t * k, (l + w) * k, (t + h) * k, c[11]))
    return ws, pw, ph

def norm(t):
    return re.sub(r"[^a-z0-9§]", "", t.lower().replace("’", "'"))

def find(ws, phrase):
    # A leading "#2 " picks the second place the phrase appears on the page, and so on.
    nth = 1
    m = re.match(r"#(\d+) ", phrase)
    if m:
        nth, phrase = int(m.group(1)), phrase[m.end():]
    target = [norm(t) for t in phrase.split() if norm(t)]
    seq = [(i, norm(w[4])) for i, w in enumerate(ws) if norm(w[4])]
    for s in range(len(seq) - len(target) + 1):
        if all(seq[s + k][1] == target[k] for k in range(len(target))):
            nth -= 1
            if nth == 0:
                return [ws[seq[s + k][0]] for k in range(len(target))]
    raise SystemExit(f"phrase not found on page: {phrase!r}")

def render(x, outdir="cpp"):
    pdf = os.path.join(ROOT, x["pdf"])
    ws, pw, ph = ocr_words(pdf, x["page"]) if x.get("ocr") else words(pdf, x["page"])
    if x.get("margin"):
        # Transcript line numbers sit in the left margin; drop them so a phrase
        # that wraps from one numbered line to the next still matches.
        ws = [w for w in ws if not (w[2] < x["margin"] and w[4].isdigit())]
    hits = [w for p in x["highlight"] for w in find(ws, p)]
    with tempfile.TemporaryDirectory() as d:
        # MuPDF substitutes a serif face for briefs whose fonts are not embedded,
        # where pdftoppm falls back to a sans face that does not look like the filing.
        import pymupdf
        pymupdf.open(pdf)[x["page"] - 1].get_pixmap(dpi=x.get("dpi", DPI)).save(f"{d}/p.png")
        img = Image.open(f"{d}/p.png").convert("RGB")
    sx, sy = img.width / pw, img.height / ph
    over = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dr = ImageDraw.Draw(over)
    rows = {}
    for w in hits:
        key = round(w[1] / 4)
        r = rows.setdefault(key, [w[0], w[1], w[2], w[3]])
        r[0], r[1], r[2], r[3] = min(r[0], w[0]), min(r[1], w[1]), max(r[2], w[2]), max(r[3], w[3])
    for x0, y0, x1, y1 in rows.values():
        dr.rectangle([x0 * sx - 3, y0 * sy - 2, x1 * sx + 3, y1 * sy + 3], fill=(255, 226, 64, 110))
    img = Image.alpha_composite(img.convert("RGBA"), over).convert("RGB")
    if x.get("pieces"):
        # Two-column pages: crop each column piece and stack them in reading order.
        # A piece may name another page as a fifth value (shown without highlights).
        def other(pg):
            import pymupdf
            with tempfile.TemporaryDirectory() as d2:
                pymupdf.open(pdf)[pg - 1].get_pixmap(dpi=x.get("dpi", DPI)).save(f"{d2}/q.png")
                return Image.open(f"{d2}/q.png").convert("RGB")
        parts = []
        for pc in x["pieces"]:
            a, b, c, d = pc[:4]
            src = img if len(pc) < 5 or pc[4] == x["page"] else other(pc[4])
            parts.append(src.crop((int(a * sx), int(b * sy), int(c * sx), int(d * sy))))
        gap = 18
        w = max(p.width for p in parts)
        out_img = Image.new("RGB", (w, sum(p.height for p in parts) + gap * (len(parts) - 1)), "white")
        y = 0
        dr2 = ImageDraw.Draw(out_img)
        for i, p in enumerate(parts):
            if i:
                dr2.line([(int(w * 0.1), y - gap // 2), (int(w * 0.9), y - gap // 2)], fill=(200, 200, 200), width=1)
            out_img.paste(p, (0, y))
            y += p.height + gap
        img = out_img
    elif x.get("crop") != "full":
        ys = [w[1] for w in hits] + [w[3] for w in hits]
        top = max(0, (min(ys) - x.get("above", 60)) * sy)
        bot = min(img.height, (max(ys) + x.get("below", 60)) * sy)
        left, right = (x["xr"][0] * sx, x["xr"][1] * sx) if x.get("xr") else (pw * 0.06 * sx, img.width - pw * 0.06 * sx)
        img = img.crop((int(left), int(top), int(right), int(bot)))
    elif x.get("xr"):
        top, bot = x.get("yr", (0, ph))
        img = img.crop((int(x["xr"][0] * sx), int(top * sy), int(x["xr"][1] * sx), int(bot * sy)))
    out = os.path.join(ROOT, "assets", outdir, x["key"] + ".webp")
    img.save(out, "WEBP", quality=82)
    return out, img.size

if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(__file__))
    import cpp, jobs, dea, amg
    which = sys.argv[1:] or ["cpp", "jobs", "dea", "amg"]
    for mod, d in ((cpp, "cpp"), (jobs, "jobs"), (dea, "dea"), (amg, "amg")):
        if d not in which:
            continue
        os.makedirs(os.path.join(ROOT, "assets", d), exist_ok=True)
        for x in mod.EXCERPTS:
            print(*render(x, d))

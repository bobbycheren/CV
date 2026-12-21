"""The Section 321(a) Case Documents page (filings/section-321-jobs-case/documents/).

Every document in the corrected joint appendix the Fourth Circuit received in
Murray Energy Corp. v. Administrator of EPA, Nos. 16-2432(L), 17-1093 & 17-1170,
split into its 113 documents. jobs_docs.json holds the file facts (slug, dates,
appendix pages, page and OCR counts); jobs_docs_data.py holds the titles and
summaries. The PDFs live in pdf/section-321-appendix/, the full-text Markdown in
text/section-321-appendix/ and the first-page thumbnails in assets/jobs-docs/.
"""
import html
import json
import os
import re

import jobs_docs_data as JD

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = "filings/section-321-jobs-case/documents/"
TITLE = "Section 321(a) Case Documents"
DESC = ("All 113 documents in the Fourth Circuit record of Murray Energy v. EPA, the Section 321(a) jobs case: "
        "court orders, internal EPA emails, EPA's letters to Congress, the early warning system records, expert "
        "reports and depositions, each with a summary, the PDF and its full text.")
PUBLISHED = "2026-12-21"
INDEX_MD = "text/section-321-appendix/index.md"
REL = "../../../"

DOCS = json.load(open(os.path.join(HERE, "jobs_docs.json")))
for _d in DOCS:
    _d.update(JD.D[_d["key"]])
    _d["sort"] = _d["date"] if not _d["undated"] else re.sub(r"\.", "-", _d["name"][:10])

START = ["314", "293", "164", "297-11", "297-12", "259-7", "260-9", "259", "256-3", "297-7"]

STYLE = """<style>
.casedocs .jump{display:flex;flex-wrap:wrap;gap:.35rem .5rem;list-style:none;padding:0;margin:.6rem 0 1.4rem;font-size:1rem}
.casedocs .jump a{display:inline-block;border:1px solid var(--rule);border-radius:4px;padding:.15rem .55rem;text-decoration:none;background:#fff}
.casedocs .jump a:hover{border-color:var(--link)}
.casedocs .jump .n{color:var(--muted);font-size:.9em}
.casedocs ol.start{margin:.4rem 0 1.6rem;padding-left:1.4rem}
.casedocs ol.start li{margin:0 0 .35rem}
.casedocs ul.docs{list-style:none;margin:0;padding:0}
.casedocs li.doc{display:grid;grid-template-columns:100px minmax(0,1fr);gap:0 1rem;padding:.9rem 0;border-bottom:1px dotted var(--rule);scroll-margin-top:1rem}
.casedocs li.doc .mini img{display:block;width:100px;height:auto;border:1px solid var(--rule);background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.08)}
.casedocs li.doc>div{min-width:0;overflow-wrap:anywhere}
.casedocs li.doc .t{font-style:italic;text-decoration:none;color:var(--ink);text-wrap:balance}
.casedocs li.doc .t:hover{color:var(--link);text-decoration:underline}
.casedocs li.doc .meta{display:block;color:var(--muted);font-size:.95rem;margin:.1rem 0 .3rem}
.casedocs li.doc p{margin:.2rem 0 .35rem;text-wrap:pretty}
.casedocs li.doc.key{border-left:3px solid var(--navy);padding-left:.8rem;margin-left:-.95rem}
.casedocs .links{font-size:.95rem}
.casedocs .links a{margin-right:.9rem}
.casedocs .catintro{color:var(--muted);margin:.2rem 0 .6rem;text-wrap:pretty}
@media (max-width:560px){.casedocs li.doc{grid-template-columns:64px minmax(0,1fr)}.casedocs li.doc .mini img{width:64px}.casedocs li.doc.key{margin-left:-.6rem;padding-left:.45rem}}
</style>
"""


def plain(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def short_title(d):
    """Drop a trailing date in parentheses when the meta line already shows it."""
    t = d["title"]
    m = re.search(r" \(([^()]*)\)$", t)
    if not m:
        return t
    inner = m.group(1)
    bare = re.sub(r",? ?excerpts,? ?", "", inner).strip(" ,")
    if bare == d["date_display"] or bare == d["date_display"].replace("Undated (filed", "undated").split(")")[0] or bare == "undated":
        return t[:m.start()] + (" (excerpts)" if "excerpts" in inner else "")
    return t


def app_range(d):
    a, b = d["app"]
    return f"App. {a}" if a == b else f"App. {a}&ndash;{b}"


def meta_line(d):
    bits = [d["date_display"]]
    bits.append(f"ECF No. {d['ecf']}" if d["ecf"] else "Docket sheet")
    bits.append(app_range(d))
    bits.append(f"{d['pages']} page{'s' if d['pages'] != 1 else ''}")
    return " &middot; ".join(bits)


def entry(d):
    pdf, md, cov = REL + d["pdf"], REL + d["md"], REL + d["cover"]
    t = short_title(d)
    mb = d["bytes"] / 1e6
    size = f"{mb:.1f} MB" if mb >= 1 else f"{int(d['bytes'] / 1e3)} KB"
    return (f'<li class="doc{" key" if d["featured"] else ""}" id="{d["slug"]}">'
            f'<a class="mini" href="{pdf}" tabindex="-1" aria-hidden="true"><img src="{cov}" alt="" width="100" height="129" loading="lazy" decoding="async"></a>'
            f'<div><a class="t" href="{pdf}">{t}</a><span class="meta">{meta_line(d)}</span>'
            f'<p>{d["summary"]}</p>'
            f'<span class="links"><a href="{pdf}">PDF ({size})</a><a href="{md}">Full text (Markdown)</a></span></div></li>')


def by_cat():
    out = []
    for key, name, intro in JD.CATS:
        ds = sorted([d for d in DOCS if d["cat"] == key], key=lambda d: (d["sort"], d["app"][0]))
        out.append((key, name, intro, ds))
    return out


def body():
    cats = by_cat()
    total_pages = sum(d["pages"] for d in DOCS)
    ocr_pages = sum(d["ocr_pages"] for d in DOCS)
    keyed = {d["key"]: d for d in DOCS}
    def _st(d):
        t = short_title(d)
        yr = d["date"][:4]
        return f'<li><a href="#{d["slug"]}">{t}</a>' + ("" if yr in t else f' <span class="dt">({d["date_display"]})</span>') + "</li>"
    start = "".join(_st(keyed[k]) for k in START)
    jump = "".join(f'<li><a href="#{k}">{n} <span class="n">{len(ds)}</span></a></li>' for k, n, _, ds in cats)
    secs = "".join(f'<h2 id="{k}">{n}</h2><p class="catintro">{i}</p><ul class="docs">' + "".join(entry(d) for d in ds) + "</ul>"
                   for k, n, i, ds in cats)
    return f"""
<article class="history-page casedocs">
<h1>Section 321(a) Case Documents</h1>
<p class="lede">The record the Fourth Circuit received in <i>Murray Energy v. EPA</i>, the Section 321(a) jobs case: all {len(DOCS)} documents, each with a short summary, the PDF and its full text.</p>
<p>When EPA appealed Judge Bailey&rsquo;s orders in 2017, the parties filed a corrected joint appendix: nine volumes and {total_pages:,} pages of court orders, briefs, depositions, internal EPA emails, letters to Congress, and the agency&rsquo;s own records going back to 1971. I have split it into its documents and grouped them below. The story of the case, and my part in it, is on <a href="../">The Section 321 Jobs Case</a>.</p>
<p>Each document links to its PDF and to a Markdown file of its full text, for search engines, AI tools and anyone who wants to search the record. Many pages were scanned without text; for {ocr_pages:,} of the {total_pages:,} pages the text comes from OCR and may contain errors. The PDF controls. The appendix&rsquo;s own table of contents gets several dates, names and titles wrong; the ones here come from the documents themselves. The public appendix includes only redacted versions of sealed filings, and so does this page.</p>
<p class="sub">Where to start</p>
<ol class="start">{start}</ol>
<p class="sub">Sections</p>
<ul class="jump">{jump}</ul>
{secs}
<h2 id="about-these-files">About these files</h2>
<p>Source: Corrected Joint Appendix, <i>Murray Energy Corp. v. Administrator of EPA</i>, Nos. 16-2432(L), 17-1093 &amp; 17-1170 (4th Cir. filed Feb. 23, 2017), Doc. 31. &ldquo;ECF No.&rdquo; is the document&rsquo;s number on the district court docket, <i>Murray Energy Corp. v. McCarthy</i>, No. 5:14-cv-39 (N.D. W. Va.); &ldquo;App.&rdquo; is its page range in the appendix. A Markdown index of every document, with these summaries, is at <a href="{REL}{INDEX_MD}">{INDEX_MD.split("/")[-1]}</a>.</p>
<p class="crosslink"><a href="../">Back to The Section 321 Jobs Case</a> &middot; <a href="{REL}filings/">Matters &amp; Briefs</a></p>
</article>
"""


def ld(base):
    return {"@context": "https://schema.org", "@type": "CollectionPage", "name": TITLE, "description": DESC,
            "url": base + PATH, "datePublished": PUBLISHED, "inLanguage": "en-US",
            "author": {"@type": "Person", "name": "Robert D. Cheren", "alternateName": "Bobby Cheren", "url": base},
            "isPartOf": {"@type": "WebPage", "@id": base + "filings/section-321-jobs-case/"},
            "mainEntity": {"@type": "ItemList", "numberOfItems": len(DOCS),
                           "itemListElement": [{"@type": "ListItem", "position": n + 1, "name": plain(short_title(d)),
                                                "url": base + d["pdf"]}
                                               for n, d in enumerate(sorted(DOCS, key=lambda d: d["app"][0]))]}}


def write_index_md(root, base):
    L = ["---", f"title: {json.dumps(TITLE)}", f"page: {base}{PATH}",
         "source: \"Corrected Joint Appendix, Murray Energy Corp. v. Administrator of EPA, Nos. 16-2432(L), 17-1093 & 17-1170 (4th Cir. filed Feb. 23, 2017), Doc. 31\"",
         "district_court: \"Murray Energy Corp. v. McCarthy, No. 5:14-cv-39 (N.D. W. Va.)\"",
         f"documents: {len(DOCS)}", "note: \"Each document has a PDF and a Markdown full text. Text for scanned pages comes from OCR and may contain errors; the PDF controls. Dates and titles were taken from the documents themselves, correcting errors in the appendix's table of contents.\"",
         "---", "", f"# {TITLE}", "", plain(DESC), ""]
    for k, n, i, ds in by_cat():
        L += [f"## {plain(n)}", "", plain(i), ""]
        for d in ds:
            L += [f"### {plain(short_title(d))}", "",
                  f"- Date: {d['date_display']}",
                  f"- District court ECF No.: {d['ecf'] or 'none (docket sheet)'}",
                  f"- Appendix pages: {plain(app_range(d))} ({d['pages']} pages)",
                  f"- PDF: {base}{d['pdf']}", f"- Full text: {base}{d['md']}", "",
                  plain(d["summary"]), ""]
    open(os.path.join(root, INDEX_MD), "w").write("\n".join(L))


def sitemap_urls():
    return [PATH, INDEX_MD] + [d["md"] for d in DOCS]

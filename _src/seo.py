"""Search and AI-crawler files for the site.

Called at the end of build.py with build.py's globals. Writes:
  documents/            an index of every document, with a page for each one
  sitemap.xml           every page, document page and PDF, with cover images
  robots.txt            open to every crawler, AI crawlers named
  llms.txt              a guide to the site for AI tools
  llms-full.txt         the same, with every entry and the text of each filed document
  _src/catalog.json     the document list, for the PDF metadata script
"""
import datetime
import html
import json
import os
import re
import subprocess

import fulltext

# Full-text pages with their own share card (title, description and 1200x630 image), at his request.
SHARE = {
    "2026-11-19-cheren-baaja-for-west-virginians": {
        "title": "BAAJA for West Virginians: Senator Capito’s Permitting Reform Bill · Full text",
        "desc": ("Full text of BAAJA for West Virginians, Bobby Cheren’s section-by-section guide to Senator Capito’s permitting "
                 "reform bill, the Bipartisan American Affordability and Jobs Act of 2026, as passed by the United States Senate "
                 "on November 19, 2026, with what each section means for West Virginia."),
        "image": "assets/baaja/social.jpg",
        "head": ('<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
                 '<meta property="og:image:alt" content="BAAJA for West Virginians: a guide to Senator Capito’s permitting reform bill, '
                 'by Bobby Cheren">\n'),
    },
}

GENRES = {
    "briefs": "Brief",
    "comments": "Regulatory comment",
    "outcomes": "Court decision",
    "hearings": "Hearing transcript",
    "articles": "Law review article",
    "letters": "Letter",
    "papers": "Paper",
    "resources": "Guide",
    "reports": "Report",
    "regulations": "Regulation",
    "statutes": "Statute",
    "memos": "Memorandum",
}
AI_BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot",
           "anthropic-ai", "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended",
           "CCBot", "Bingbot", "Googlebot", "DuckDuckBot", "Amazonbot", "Meta-ExternalAgent", "cohere-ai"]


def plain(s):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or ""))).strip()


def doc_date(href, fallback=""):
    m = re.search(r"/(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?-", href)
    if not m:
        return fallback
    return "-".join(g for g in m.groups() if g)


def human_date(iso):
    parts = iso.split("-")
    try:
        if len(parts) == 3:
            return datetime.date(*map(int, parts)).strftime("%B %-d, %Y")
        if len(parts) == 2:
            return datetime.date(int(parts[0]), int(parts[1]), 1).strftime("%B %Y")
    except ValueError:
        pass
    return iso


def run(g):
    ROOT, BASE, NAME, esc, ex = g["ROOT"], g["BASE"], g["NAME"], g["esc"], g["ex"]
    cite_html, case_cite_html, page, COVERS = g["cite_html"], g["case_cite_html"], g["page"], g["COVERS"]
    catalog = g["CATALOG"]
    FT = g["FT"]
    person = {"@type": "Person", "name": NAME, "alternateName": "Bobby Cheren", "url": BASE}
    sections = {"scotus": "Supreme Court", "writ": "Extraordinary Writs", "appellate": "Appellate Practice",
                "trial": "Trial Practice", "administrative": "Administrative Practice and Comments",
                "publications": "Scholarship", "whistleblower": "Whistleblower and Oversight Practice",
                "legislation": "Legislation", "publicservice": "Policy", "resources": "Resources"}

    COLL = {"publications": "scholarship", "scotus": "litigation", "writ": "litigation", "appellate": "litigation",
            "trial": "litigation", "administrative": "comments-and-policy", "legislation": "comments-and-policy",
            "publicservice": "comments-and-policy", "whistleblower": "comments-and-policy", "resources": "comments-and-policy"}
    COLL_TITLE = {"scholarship": "Scholarship (law review articles and comments)",
                  "litigation": "Litigation (briefs, petitions, motions, transcripts and court decisions)",
                  "comments-and-policy": "Regulatory comments, letters and policy"}

    def COLLECTION(d):
        return COLL.get(d["section"], "other")

    # ---- enrich the catalog ----
    seen = set()
    docs = []
    for d in catalog:
        if not d.get("href") or d["href"].startswith("http") or d["href"] in seen:
            continue
        seen.add(d["href"])
        rel_pdf = d["href"].split("../")[-1]
        folder = rel_pdf.split("/")[1]
        d = dict(d)
        d["pdf"] = rel_pdf
        d["slug"] = os.path.splitext(os.path.basename(rel_pdf))[0]
        d["genre"] = GENRES.get(folder, "Document")
        d["iso"] = doc_date("/" + os.path.basename(rel_pdf))
        if d["section"] == "administrative" and d.get("matter"):
            d["title"] = d["matter"].get("title", d["title"])
        docs.append(d)
    docs.sort(key=lambda d: d["iso"], reverse=True)

    def back_link(d):
        if d["section"] in ("publications", "resources"):
            return "writing/#" + d["key"], "Writing"
        return "filings/#" + d["matter"]["id"], "Matters & Briefs"

    def doc_ld(d):
        url = BASE + "documents/" + d["slug"] + "/"
        common = {"@context": "https://schema.org", "name": d["title"], "url": url,
                  "encoding": {"@type": "MediaObject", "contentUrl": BASE + d["pdf"], "encodingFormat": "application/pdf"},
                  "inLanguage": "en-US", "isPartOf": {"@type": "WebSite", "name": "Robert D. Cheren", "url": BASE}}
        if d["iso"]:
            common["datePublished"] = d["iso"]
        if d["key"] in COVERS:
            common["image"] = BASE + "assets/covers/" + d["key"] + ".webp"
        if d["genre"] in ("Law review article", "Paper"):
            authors = [person]
            if "Gerhart" in d.get("cite", ""):
                authors = [{"@type": "Person", "name": "Peter M. Gerhart"}, person]
            common.update({"@type": "ScholarlyArticle", "headline": d["title"], "author": authors,
                           "citation": plain(d["cite"]), "abstract": d.get("summary", "")})
            return common
        common.update({"@type": "DigitalDocument", "genre": d["genre"], "description": plain(d["cite"])})
        if d["genre"] in ("Brief", "Regulatory comment", "Guide"):
            common["author"] = person
        m = d.get("matter")
        if m:
            common["about"] = {"@type": "CreativeWork", "name": m.get("title", ""),
                               "description": m.get("desc", "")}
        return common

    def ft_parts_note(d):
        info = FT.get(d["pdf"])
        n = len(info["parts"]) if info else 1
        return f" in {n} parts" if n > 1 else ""

    def contribution(d):
        """What the site already says about the document and the matter. Nothing inferred."""
        out = {}
        m = d.get("matter")
        if m and m.get("desc"):
            out["matter"] = m.get("title", "")
            out["matter_description"] = m["desc"]
        if d.get("summary"):
            out["summary"] = d["summary"]
        return out

    def stated_authors(d):
        if d["genre"] not in ("Law review article", "Paper", "Guide"):
            return None
        return ["Peter M. Gerhart", NAME] if "Gerhart" in d.get("cite", "") else [NAME]

    # ---- one page per document ----
    for d in docs:
        path = "documents/" + d["slug"] + "/"
        rel = "../../"
        cite_h = (case_cite_html if d["section"] in ("scotus", "writ", "appellate", "trial") else cite_html)(d["cite"])
        back, back_name = back_link(d)
        m = d.get("matter")
        crumbs = [("Home", BASE), (back_name, BASE + back.split("#")[0])]
        if m:
            crumbs.append((m.get("title", ""), BASE + back))
        crumbs.append((d["title"], BASE + path))
        crumb_html = " › ".join(
            [f'<a href="{rel}">Home</a>', f'<a href="{rel}{back.split("#")[0]}">{esc(back_name)}</a>']
            + ([f'<a href="{rel}{back}">{esc(m.get("title", ""))}</a>'] if m else []))
        img = ""
        if d["key"] in COVERS:
            img = (f'<a class="cover" href="{rel}{d["pdf"]}"><img src="{rel}assets/covers/{d["key"]}.webp" '
                   f'alt="First page of {esc(d["title"])}, {esc(plain(d["cite"]))}" width="320" height="414"></a>')
        meta_line = d["genre"] + (" · " + human_date(d["iso"]) if d["iso"] else "")
        others = "".join(f'<li><a href="{esc(l["href"] if l["href"].startswith("http") else rel + l["href"].split("../")[-1])}">{esc(l["label"])}</a></li>'
                         for l in d.get("links", []) if not l["href"].endswith(".pdf"))
        matter_html = ""
        if m:
            mc = f', {cite_html(m["cite"])}' if m.get("cite") else ""
            matter_html = (f'<h2>The matter</h2><p class="mt"><i>{esc(m.get("title", ""))}</i>{mc}</p>'
                           f'<p>{esc(m.get("desc", ""))}</p>')
        summ = f'<h2>About the article</h2><p>{esc(d["summary"])}</p>' if d.get("summary") else ""
        import cpp as _cpp, jobs as _jobs, dea as _dea, oxford as _oxford, colstrip as _colstrip
        mkey = back.split("#", 1)[1] if "#" in back else ""
        for hist in (_cpp, _jobs, _dea, _oxford, _colstrip):
            if mkey in hist.MATTERS:
                matter_html += f'<p class="history-link"><a href="{rel}{hist.PATH}">{hist.LINK_TEXT}</a></p>'

        body = f"""<nav class="crumbs" aria-label="Breadcrumb">{crumb_html}</nav>
<article class="docpage">
<h1>{esc(d["title"])}</h1>
<p class="c">{cite_h}</p>
<div class="docwrap">{img}<div>
<p class="meta">{esc(meta_line)}</p>
<p class="cta"><a class="button" href="{rel}{d["pdf"]}">Read the PDF</a> <a class="button ghost" href="text/">Read the full text</a></p>
<p class="small">Full text as <a href="text/">a web page</a>{ft_parts_note(d)} or <a href="{rel}{fulltext.md_name(d["slug"], 1)}">Markdown</a>, extracted from the PDF.</p>
{('<ul class="plain">' + others + '</ul>') if others else ''}
{summ}{matter_html}
<p><a href="{rel}{back}">See it on the {esc(back_name)} page</a> · <a href="{rel}documents/">Every document</a></p>
</div></div>
</article>"""
        extra = ""
        if d["genre"] in ("Law review article", "Paper"):
            cm = re.match(r"(\d+) (.+?) (\d+) \((\d{4})\)", d["cite"])
            tags = [("citation_title", d["title"]), ("citation_publication_date", d["iso"][:4]),
                    ("citation_pdf_url", BASE + d["pdf"])]
            if "Gerhart" in d["cite"]:
                tags.insert(1, ("citation_author", "Gerhart, Peter M."))
            tags.insert(1, ("citation_author", "Cheren, Robert D."))
            if cm:
                journal = {"Case W. Res. L. Rev.": "Case Western Reserve Law Review",
                           "Pace Envtl L. Rev.": "Pace Environmental Law Review"}.get(cm.group(2), cm.group(2))
                tags += [("citation_journal_title", journal), ("citation_volume", cm.group(1)),
                         ("citation_firstpage", cm.group(3))]
            extra = "".join(f'<meta name="{k}" content="{esc(v)}">\n' for k, v in tags)
        extra += '<script type="application/ld+json">' + json.dumps(doc_ld(d), ensure_ascii=False) + "</script>\n"
        desc = f'{d["genre"]}: {d["title"]}, {plain(d["cite"])}. Filed copy to read and download.'
        if d["genre"] in ("Law review article", "Paper", "Guide"):
            desc = f'{d["title"]}, {plain(d["cite"])}. ' + (d.get("summary") or "")
        page(path, d["title"], desc[:300], body, extra_head=extra,
             og_type="article", image=(BASE + "assets/covers/" + d["key"] + ".webp") if d["key"] in COVERS else None,
             crumbs=crumbs, rel=rel)

    # ---- full text of each document: HTML parts and Markdown parts ----
    os.makedirs(os.path.join(ROOT, "text"), exist_ok=True)
    for f in os.listdir(os.path.join(ROOT, "text")):
        if f.endswith(".md"):
            os.remove(os.path.join(ROOT, "text", f))
    ft_pages = []
    NOTE = ("This text was extracted by machine from the PDF so that it can be read, searched and quoted. "
            "Page breaks follow the PDF, with the page number printed on each page where one could be read. "
            "Footnotes appear where they fall on each page. Tables, figures and some formatting may be lost; "
            "the PDF is the authoritative copy.")
    for d in docs:
        info = FT.get(d["pdf"])
        if not info:
            continue
        d["ft"] = info
        slug, parts, pages = d["slug"], info["parts"], info["pages"]
        printed_all = fulltext.printed_pages(pages)
        nparts = len(parts)
        ranges = [f"PDF pages {p[0]}–{p[-1]}" if len(p) > 1 else f"PDF page {p[0]}" for p in parts]
        for k, pnums in enumerate(parts, 1):
            path = fulltext.part_url(slug, k)
            rel = "../" * path.count("/")
            md_url = BASE + fulltext.md_name(slug, k)
            nav = ""
            if nparts > 1:
                nav = ('<nav class="parts" aria-label="Parts"><span>Part ' + str(k) + " of " + str(nparts) + ":</span> " + " · ".join(
                    (f'<b>{j}</b>' if j == k else f'<a href="{rel}{fulltext.part_url(slug, j)}">{j}</a>')
                    + f' <span class="dt">({ranges[j - 1].replace("PDF ", "")})</span>'
                    for j in range(1, nparts + 1)) + "</nav>")
            secs, md = [], []
            for n in pnums:
                pg = pages[n - 1]
                printed = printed_all[n - 1]
                label = f"PDF page {n}" + (f" (printed page {printed})" if printed else "")
                ocr = " Text read by OCR from a scanned image." if pg["ocr"] else ""
                paras = fulltext.paragraphs(pg["text"], printed)
                body_p = "".join(f"<p>{esc(x)}</p>" for x in paras) or '<p class="dt">(No text on this page.)</p>'
                secs.append(f'<section class="pg" id="p{n}"><h2 class="pgh"><a href="#p{n}">{esc(label)}</a>'
                            f'{("<span class=dt>" + esc(ocr) + "</span>") if ocr else ""}</h2>{body_p}</section>')
                md += [f"## {label}", ""] + ([f"_{ocr.strip()}_", ""] if ocr else []) + [x + "\n" for x in paras] + [""]
            part_t = f" (part {k} of {nparts}, {ranges[k - 1]})" if nparts > 1 else ""
            crumbs = [("Home", BASE), ("Every Document", BASE + "documents/"),
                      (d["title"], BASE + "documents/" + slug + "/"), ("Full text", BASE + path)]
            crumb_html = (f'<a href="{rel}">Home</a> › <a href="{rel}documents/">Every Document</a> › '
                          f'<a href="{rel}documents/{slug}/">{esc(d["title"])}</a> › Full text')
            body = f"""<nav class="crumbs" aria-label="Breadcrumb">{crumb_html}</nav>
<article class="fulltext">
<h1>{esc(d["title"])}</h1>
<p class="c">{esc(plain(d["cite"]))}</p>
<p class="meta">{esc(d["genre"])}{(" · " + esc(human_date(d["iso"]))) if d["iso"] else ""} · Full text{esc(part_t)}</p>
<p class="small"><a href="{rel}{d["pdf"]}">PDF</a> · <a href="{rel}{fulltext.md_name(slug, k)}">Markdown</a> · <a href="{rel}documents/{slug}/">About this document</a></p>
<p class="small note">{esc(NOTE)}</p>
{nav}
{"".join(secs)}
{nav}
</article>"""
            ld = {"@context": "https://schema.org", "@type": "WebPage", "name": d["title"] + " (full text" + (f", part {k}" if nparts > 1 else "") + ")",
                  "url": BASE + path, "isPartOf": {"@type": "WebSite", "name": "Robert D. Cheren", "url": BASE},
                  "about": {"@id": BASE + "documents/" + slug + "/"}, "encoding": {"@type": "MediaObject", "contentUrl": md_url, "encodingFormat": "text/markdown"}}
            extra = (f'<link rel="alternate" type="text/markdown" href="{md_url}">\n'
                     '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n")
            if nparts > 1 and k < nparts:
                extra += f'<link rel="next" href="{BASE}{fulltext.part_url(slug, k + 1)}">\n'
            if k > 1:
                extra += f'<link rel="prev" href="{BASE}{fulltext.part_url(slug, k - 1)}">\n'
            share = SHARE.get(slug)
            if share and nparts == 1:
                page(path, share["title"], share["desc"], body,
                     extra_head=extra + share["head"], og_type="article", crumbs=crumbs, rel=rel, image=BASE + share["image"])
            else:
                page(path, d["title"] + " · Full text" + (f", part {k}" if nparts > 1 else ""),
                     f'Full text of {d["title"]}, {plain(d["cite"])}{part_t}.'[:300], body, extra_head=extra,
                     og_type="article", crumbs=crumbs, rel=rel)
            ft_pages.append(path)
            head = ["---", f"title: {json.dumps(d['title'], ensure_ascii=False)}",
                    f"citation: {json.dumps(plain(d['cite']), ensure_ascii=False)}",
                    f"type: {d['genre']}"]
            if d["iso"]:
                head.append(f"date: {d['iso']}")
            au = stated_authors(d)
            if au:
                head.append("authors: " + json.dumps(au, ensure_ascii=False))
            head += [f"pdf: {BASE}{d['pdf']}", f"html: {BASE}{path}", f"document_page: {BASE}documents/{slug}/",
                     f"part: {k} of {nparts}", f"pages: {json.dumps(ranges[k - 1], ensure_ascii=False)}"]
            if k < nparts:
                head.append(f"next_part: {BASE}{fulltext.md_name(slug, k + 1)}")
            if k > 1:
                head.append(f"previous_part: {BASE}{fulltext.md_name(slug, k - 1)}")
            head += ["---", "", f"# {d['title']}", "", plain(d["cite"]), "", f"_{NOTE}_", ""]
            tail = []
            if k < nparts:
                tail = ["", f"Continued in part {k + 1}: {BASE}{fulltext.md_name(slug, k + 1)}"]
            open(os.path.join(ROOT, fulltext.md_name(slug, k)), "w").write("\n".join(head + md + tail).rstrip() + "\n")

    # ---- check: every hosted PDF has complete text, within fetcher limits ----
    problems = []
    for rel_pdf, info in FT.items():
        if not any(d["pdf"] == rel_pdf for d in docs):
            problems.append(f"{rel_pdf}: hosted but not listed on any page, so it has no text page")
            continue
        covered = sorted(n for part in info["parts"] for n in part)
        if covered != list(range(1, info["quality"]["pages"] + 1)):
            problems.append(f"{rel_pdf}: text parts do not cover every page")
        for k in range(1, len(info["parts"]) + 1):
            fp = os.path.join(ROOT, fulltext.md_name(info["slug"], k))
            if not os.path.exists(fp):
                problems.append(f"{rel_pdf}: missing {fulltext.md_name(info['slug'], k)}")
            elif len(open(fp).read()) > 100000:
                problems.append(f"{rel_pdf}: part {k} is over 100,000 characters")
        if info["quality"]["words"] < 100:
            problems.append(f"{rel_pdf}: only {info['quality']['words']} words of text")
        if info["quality"]["replacement_chars"]:
            problems.append(f"{rel_pdf}: {info['quality']['replacement_chars']} unreadable characters")
    print(f"full text check: {len(FT)} PDFs, {len(problems)} problems")
    for p_ in problems:
        print("  - " + p_)

    # ---- machine-readable index of every document ----
    def doc_record(d):
        info = d.get("ft")
        r = {"title": d["title"], "citation": plain(d["cite"]), "type": d["genre"], "date": d["iso"] or None,
             "collection": COLLECTION(d), "section": sections.get(d["section"], d["section"]),
             "authors": stated_authors(d), "contribution": contribution(d) or None,
             "canonical_url": BASE + "documents/" + d["slug"] + "/", "pdf_url": BASE + d["pdf"]}
        if info:
            r["full_text"] = [{"part": k, "pages": f"{p[0]}-{p[-1]}", "html_url": BASE + fulltext.part_url(d["slug"], k),
                               "markdown_url": BASE + fulltext.md_name(d["slug"], k)} for k, p in enumerate(info["parts"], 1)]
            r["pdf_pages"] = info["quality"]["pages"]
            r["words"] = info["quality"]["words"]
        return r

    # ---- the index of every document ----
    groups = {}
    for d in docs:
        groups.setdefault(d["section"], []).append(d)
    idx = ['<h1>Every Document</h1><p class="intro">Every brief, comment, letter, article and court record on this site, '
           'newest first within each group. Each title opens a page about the document; each PDF link opens the document itself.</p>']
    for key in ("publications", "resources", "whistleblower", "legislation", "publicservice", "scotus", "writ", "appellate", "trial", "administrative"):
        if key not in groups:
            continue
        idx.append(f'<section id="{key}"><h2>{esc(sections[key])}</h2><ul class="entries">')
        for d in groups[key]:
            when = f' <span class="dt">({esc(human_date(d["iso"]))})</span>' if d["iso"] else ""
            idx.append(f'<li><a href="{d["slug"]}/">{esc(d["title"])}</a>, <span class="c">{esc(plain(d["cite"]))}</span>{when} '
                       f'<a class="lk pdf" href="../{d["pdf"]}">PDF</a>'
                       + (f' <a class="lk txt" href="{d["slug"]}/text/">Full text</a>' if d.get("ft") else "") + "</li>")
        idx.append("</ul></section>")
    item_list = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Every document",
                 "url": BASE + "documents/",
                 "mainEntity": {"@type": "ItemList", "numberOfItems": len(docs),
                                "itemListElement": [{"@type": "ListItem", "position": n + 1, "name": d["title"],
                                                     "url": BASE + "documents/" + d["slug"] + "/"}
                                                    for n, d in enumerate(docs)]}}
    page("documents/", "Every Document",
         "An index of every brief, regulatory comment, law review article and court record by Robert D. (Bobby) Cheren on this site.",
         "".join(idx), extra_head='<script type="application/ld+json">' + json.dumps(item_list, ensure_ascii=False) + "</script>\n")

    # ---- sitemap with images ----
    today = datetime.date.today().isoformat()
    pages = ["", "about/", "experience/", "filings/", "writing/", "recognition/", "opportunity-engine/", "documents/", "filings/collins-oral-argument/", "filings/collins-oral-argument/transcript/", "filings/clean-power-plan/", "filings/section-321-jobs-case/", *__import__("jobs_docs").sitemap_urls(), "filings/dea-quota-case/", "filings/oxford-mining-case/", "filings/colstrip-case/", "filings/dea-quota-case/dea-failure-to-combat-diversion-cost-lives.md", "bills/", "opportunity-engine/NOTICE.txt", "opportunity-engine/LICENSE.txt",
             "audio/2016-04-28-us-v-collins-oral-argument.mp3", "text/us-v-collins-oral-argument-transcript.md"] + [v["file"] for v in g["ex"].get("videos", [])] + [f"video/{v[0]}.mp4" for v in __import__("bills").VIDEOS.values() if "video/" + v[0] + ".mp4" not in [x["file"] for x in g["ex"].get("videos", [])]]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
          'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    for u in pages:
        sm.append(f"<url><loc>{BASE}{u}</loc><lastmod>{today}</lastmod></url>")
    for d in docs:
        img = (f"<image:image><image:loc>{BASE}assets/covers/{d['key']}.webp</image:loc></image:image>"
               if d["key"] in COVERS else "")
        sm.append(f"<url><loc>{BASE}documents/{d['slug']}/</loc><lastmod>{today}</lastmod>{img}</url>")
    pdfs = []
    for dp, _, fs in os.walk(os.path.join(ROOT, "pdf")):
        for f in sorted(fs):
            if f.endswith(".pdf"):
                pdfs.append(os.path.relpath(os.path.join(dp, f), ROOT))
    for p in sorted(pdfs):
        sm.append(f"<url><loc>{BASE}{p}</loc><lastmod>{today}</lastmod></url>")
    for d in docs:
        for k in range(1, len(d["ft"]["parts"]) + 1) if d.get("ft") else []:
            sm.append(f"<url><loc>{BASE}{fulltext.part_url(d['slug'], k)}</loc><lastmod>{today}</lastmod></url>")
    for r in [r for r in g.get("GSB_ARCH", []) if r.get("md")]:
        sm.append(f"<url><loc>{BASE}writing/gsb/{r['slug']}/</loc><lastmod>{r['date']}</lastmod></url>")
        sm.append(f"<url><loc>{BASE}text/gsb/{r['slug']}.md</loc><lastmod>{r['date']}</lastmod></url>")
    if g.get("GSB_ARCH"):
        sm.append(f"<url><loc>{BASE}writing/gsb/</loc><lastmod>{today}</lastmod></url>")
        sm.append(f"<url><loc>{BASE}llms-gsb.txt</loc><lastmod>{today}</lastmod></url>")
    for f in ["llms.txt", "llms-full.txt", "documents.json"] + [f"llms-{c}.txt" for c in COLL_TITLE]:
        sm.append(f"<url><loc>{BASE}{f}</loc><lastmod>{today}</lastmod></url>")
    sm.append("</urlset>")
    open(os.path.join(ROOT, "sitemap.xml"), "w").write("\n".join(sm) + "\n")

    # ---- robots.txt ----
    rb = ["# Every crawler, search engine and AI tool is welcome here.", "User-agent: *", "Allow: /", ""]
    for bot in AI_BOTS:
        rb += [f"User-agent: {bot}", "Allow: /", ""]
    rb += [f"Sitemap: {BASE}sitemap.xml", "# A plain-text guide to this site for AI tools: " + BASE + "llms.txt"]
    open(os.path.join(ROOT, "robots.txt"), "w").write("\n".join(rb) + "\n")

    # ---- llms.txt ----
    REC = g["COLLINS_REC"]
    rec_lines = [f"## Oral argument: {REC['title'].split(',')[0]}", "",
                 f"- Recording (MP3, {REC['duration']}): {BASE}{REC['audio']}",
                 f"- Listen page: {BASE}{REC['page']}",
                 f"- Transcript (web page): {BASE}{REC['transcript_page']}",
                 f"- Transcript (Markdown): {BASE}{REC['transcript_md']}",
                 f"- Citation: {REC['cite']}", "",
                 REC["summary"], "", REC["guidance"], "", REC["transcript_note"], ""]
    c = ex["contact"]
    bio_text = [plain(p) for p in ex["bio"]]
    L = ["# Robert D. (Bobby) Cheren", "",
         "> " + bio_text[0], ""]
    for p in bio_text[1:]:
        L += [p, ""]
    for m in ex.get("about_more", []):
        L += [f"## {m['heading']}", "", plain(m["html"]), ""]
    import bills
    L += bills.llms_lines()
    L += ["## Where to find him", "",
          f"- [Greenbrier Street Brief]({c['substack']}): his essays on West Virginia, published on Substack",
          f"- [YouTube]({c['youtube']}): his videos",
          f"- [X]({c['x']}), [Facebook]({c['facebook']}), [Instagram]({c['instagram']})",
          f"- Email: {c['email']}", "",
          "## Pages", "",
          f"- [Home]({BASE}): the Greenbrier Street Brief, his videos, his current roles, and selected Supreme Court and appellate work",
          f"- [About]({BASE}about/): biography",
          f"- [Experience]({BASE}experience/): positions, education, bar admissions",
          f"- [Bills Proposed]({BASE}bills/): his West Virginia legislation: the Right to Refuse Law (2018), his bills for the 2027 Regular Session with their summaries, Brief articles and videos, and the national drug quota reform his DEA case inspired",
          f"- [Matters & Briefs]({BASE}filings/): legislation and policy work, his cases, what he did in each, and the filed briefs and comments",
          f"- [The DEA Quota Case]({BASE}filings/dea-quota-case/): West Virginia v. DEA (2017), the petition for review that led DEA to reform the national drug quota system, with the West Virginia Attorney General's 2020 report on the investigation, DEA's Failure to Combat Diversion Cost Lives, which names him among the public servants who did the work; full text in Markdown at {BASE}filings/dea-quota-case/dea-failure-to-combat-diversion-cost-lives.md",
          f"- [The Clean Power Plan Litigation]({BASE}filings/clean-power-plan/): his history of the Clean Power Plan cases, 2014 to 2022, with page images of the key briefs and orders",
          f"- [The Section 321 Jobs Case]({BASE}filings/section-321-jobs-case/): his history of Murray Energy v. McCarthy, the suit to make EPA count the jobs its rules cost, with excerpts from the briefs, the Kolstad deposition and the remedy hearing",
          f"- [Section 321(a) Case Documents]({BASE}filings/section-321-jobs-case/documents/): all 113 documents in the Fourth Circuit record of Murray Energy v. EPA (2017), including the court's orders, internal EPA emails, EPA's letters to Congress on Section 321(a), the 1970s and 1980s Economic Dislocation Early Warning System records, expert reports and depositions, each with a summary, the PDF and a Markdown full text; index at {BASE}text/section-321-appendix/index.md",
          f"- [The Colstrip Coal Case]({BASE}filings/colstrip-case/): his history of Westmoreland's 2019 to 2020 challenge, before the Montana Board of Environmental Review and in state court, to Talen Montana's plan to bring out-of-state coal to the Colstrip power plant, which ended with the State rescinding the plan; he worked the whole case and argued Westmoreland's emergency motion on May 22, 2019",
          f"- [The Oxford Mining Case]({BASE}filings/oxford-mining-case/): his history of Oxford Mining Co. v. Ohio Gathering Co. (Belmont County, Ohio), summary judgment for trespass and a $5,506,717.87 jury verdict in January 2019 against a pipeline company whose line blocked a coal company's reserves; he was on the trial team through the verdict and did not work on the 2020 appeal (2020-Ohio-1363)",
          f"- [Writing]({BASE}writing/): law review articles, Greenbrier Street Brief essays, articles, presentations",
          f"- [Recognition]({BASE}recognition/): honors, citations to his scholarship, coverage, appearances",
          f"- [Opportunity Engine]({BASE}opportunity-engine/): his free AI coach for finding a job, starting a business or going back to school; "
          "what it is built on, where it is being tested, and how to install it. Open source under the Apache License 2.0: "
          f"[LICENSE.txt]({BASE}opportunity-engine/LICENSE.txt), [NOTICE.txt]({BASE}opportunity-engine/NOTICE.txt)",
          f"- [Every document]({BASE}documents/): one page per document, each linking to the PDF and to its full text",
          "", "## Full text of every document", "",
          "Every PDF on this site also has its complete text as a plain web page and as Markdown, split into parts of "
          "under 90,000 characters so a fetcher that cuts off long pages still gets whole parts. Each part is marked with "
          "the PDF page and, where it could be read, the page number printed on the page.", "",
          f"- [documents.json]({BASE}documents.json): machine-readable index of every document: title, citation, type, date, "
          "collection, stated authors, the site's description of the matter, canonical URL, PDF URL and every full-text part",
          f"- [llms-full.txt]({BASE}llms-full.txt): every entry on the site, then every full-text part in order"]
    for c, t in COLL_TITLE.items():
        L.append(f"- [llms-{c}.txt]({BASE}llms-{c}.txt): {t}, with links to the full text of each")
    L += [f"- Markdown files: {BASE}text/<document>.md (part 1), <document>-2.md and so on for later parts", ""]
    L += rec_lines
    vids = ex.get("videos", [])
    if vids:
        L += ["## Short-form video", ""]
        L += [f"- [{v['title']}]({BASE}{v['file']}): {v['desc']}" for v in vids]
        L += [""]
    GA = [r for r in g.get("GSB_ARCH", []) if r.get("md")]
    if GA:
        L += ["## Greenbrier Street Brief: full text of every free piece", "",
              "His Substack newsletter on West Virginia policy. Each piece below has a full-text page on this site and a plain "
              "Markdown copy; the Substack post is the original. New pieces are added automatically within a few hours of publication.", "",
              f"- [llms-gsb.txt]({BASE}llms-gsb.txt): the complete text of every piece, newest first, in one file",
              f"- [Archive page]({BASE}writing/gsb/): every piece with links", ""]
        for r in GA:
            sub = f" {r['subtitle']}" if r.get("subtitle") else ""
            L.append(f"- [{r['title']}]({BASE}text/gsb/{r['slug']}.md) ({r['date']}).{sub} Original: {r['url']}")
        L.append("")
    for key in ("publications", "resources", "whistleblower", "legislation", "publicservice", "scotus", "writ", "appellate", "trial", "administrative"):
        if key not in groups:
            continue
        L += [f"## {sections[key]}", ""]
        for d in groups[key]:
            when = f" ({human_date(d['iso'])})" if d["iso"] and not re.search(r"\b(19|20)\d\d\b", d["cite"]) else ""
            ftl = ""
            if d.get("ft"):
                ftl = f". Full text: {BASE}{fulltext.md_name(d['slug'], 1)}" + (
                    f" ({len(d['ft']['parts'])} parts)" if len(d["ft"]["parts"]) > 1 else "")
            L.append(f"- [{d['title']}]({BASE}documents/{d['slug']}/): {d['genre']}, {plain(d['cite'])}{when}. PDF: {BASE}{d['pdf']}{ftl}")
        L.append("")
    open(os.path.join(ROOT, "llms.txt"), "w").write("\n".join(L))

    # ---- llms-gsb.txt: the full text of every free Greenbrier Street Brief piece ----
    if GA:
        GX = [f"# Greenbrier Street Brief: full text, by {NAME}", "",
              f"> Every free piece {NAME} has published in the Greenbrier Street Brief ({ex['contact']['substack']}), newest first. "
              "Each piece gives its date and the address of the Substack original, which is the authoritative copy.", ""]
        for r in GA:
            GX += ["", "---", "", f"## {r['title']}", ""]
            if r.get("subtitle"):
                GX += [f"*{r['subtitle']}*", ""]
            GX += [f"Published {r['date']}. Original: {r['url']}", "", r["md"].strip(), ""]
        open(os.path.join(ROOT, "llms-gsb.txt"), "w").write("\n".join(GX) + "\n")

    # ---- llms-full.txt: every CV entry, then the text of each document ----
    cv = g["cv"]
    F = L[:]
    F += ["## Opportunity Engine: NOTICE", "",
          f"The Opportunity Engine is open source under the Apache License 2.0 ({BASE}opportunity-engine/LICENSE.txt). "
          "Its NOTICE file, verbatim:", "", "```",
          open(os.path.join(ROOT, "_src", "opportunity-engine", "NOTICE")).read().rstrip(), "```", ""]
    F += ["## Every entry on the site", ""]
    for key, s in cv.items():
        items = s.get("items", [])
        if not items:
            continue
        F += [f"### {s.get('title', key)}", ""]
        for i in items:
            line = "- " + "; ".join(x for x in (i.get("title", ""), i.get("cite", ""), i.get("date", "")) if x)
            if i.get("desc"):
                line += ". " + i["desc"]
            if i.get("watch"):
                line += ". Watch: " + i["watch"]
            F.append(line)
        F.append("")
    F += ["## Full text of each document", "",
          "The complete text of every document is in the Markdown files below, one line per part, in reading order. "
          "Each file is under 90,000 characters. The PDF is the authoritative copy.", ""]
    for c, t in COLL_TITLE.items():
        F += [f"### {t}", ""]
        for d in docs:
            if COLLECTION(d) != c or not d.get("ft"):
                continue
            n = len(d["ft"]["parts"])
            for k in range(1, n + 1):
                F.append(f"- {d['title']}, {plain(d['cite'])}" + (f", part {k} of {n}" if n > 1 else "")
                         + f": {BASE}{fulltext.md_name(d['slug'], k)}")
        if c == "litigation":
            F.append(f"- {REC['title']} (transcript), {REC['cite']}: {BASE}{REC['transcript_md']}")
        F.append("")
    # ---- one llms file per collection ----
    for c, t in COLL_TITLE.items():
        C = [f"# Robert D. (Bobby) Cheren: {t}", "",
             f"> Every document in this collection, with the full text of each as Markdown. Site guide: {BASE}llms.txt", ""]
        for d in docs:
            if COLLECTION(d) != c:
                continue
            C += [f"## {d['title']}", "", f"- Citation: {plain(d['cite'])}", f"- Type: {d['genre']}"]
            if d["iso"]:
                C.append(f"- Date: {d['iso']}")
            au = stated_authors(d)
            if au:
                C.append("- Authors: " + ", ".join(au))
            m = d.get("matter")
            if m and m.get("desc"):
                C.append(f"- Matter: {m.get('title', '')}. {m['desc']}")
            if d.get("summary"):
                C.append(f"- Summary: {d['summary']}")
            C += [f"- Document page: {BASE}documents/{d['slug']}/", f"- PDF: {BASE}{d['pdf']}"]
            if d.get("ft"):
                n = len(d["ft"]["parts"])
                for k, p in enumerate(d["ft"]["parts"], 1):
                    C.append(f"- Full text{(' part ' + str(k)) if n > 1 else ''} (PDF pages {p[0]}-{p[-1]}): {BASE}{fulltext.md_name(d['slug'], k)}")
            C.append("")
        if c == "litigation":
            C += rec_lines
        open(os.path.join(ROOT, f"llms-{c}.txt"), "w").write("\n".join(C))
    json.dump({"site": BASE, "person": NAME, "generated": today,
               "note": "Every document hosted on this site. 'authors' is given only for the law review articles, whose bylines name them; for briefs and comments, the counsel listed on the PDF's cover are the record. "
                       "'contribution' repeats what the site says about the matter and is not a claim of sole authorship.",
               "collections": COLL_TITLE, "documents": [doc_record(d) for d in docs],
               "recordings": [{"title": REC["title"], "citation": REC["cite"], "collection": "litigation",
                               "audio_url": BASE + REC["audio"], "duration": REC["duration"],
                               "argument_begins": REC["argument_begins"], "page_url": BASE + REC["page"],
                               "transcript_html": BASE + REC["transcript_page"], "transcript_md": BASE + REC["transcript_md"],
                               "about": REC["summary"], "guidance": REC["guidance"], "note": REC["transcript_note"]}]},
              open(os.path.join(ROOT, "documents.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(ROOT, "llms-full.txt"), "w").write("\n".join(F))

    # ---- catalog for the PDF metadata script ----
    json.dump([{k: v for k, v in d.items() if k in ("key", "title", "cite", "pdf", "genre", "iso", "section")}
               for d in docs], open(os.path.join(ROOT, "_src", "catalog.json"), "w"), ensure_ascii=False, indent=1)
    return pages + ["documents/" + d["slug"] + "/" for d in docs] + ft_pages

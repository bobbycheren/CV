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

GENRES = {
    "briefs": "Brief",
    "comments": "Regulatory comment",
    "outcomes": "Court decision",
    "hearings": "Hearing transcript",
    "articles": "Law review article",
    "letters": "Letter",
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
    person = {"@type": "Person", "name": NAME, "alternateName": "Bobby Cheren", "url": BASE}
    sections = {"scotus": "Supreme Court", "writ": "Extraordinary Writs", "appellate": "Appellate Practice",
                "trial": "Trial Practice", "administrative": "Administrative Practice and Comments",
                "publications": "Scholarship", "whistleblower": "Whistleblower and Oversight Practice",
                "legislation": "Legislation", "publicservice": "Policy"}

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
        if d["section"] == "publications":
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
        if d["genre"] == "Law review article":
            authors = [person]
            if "Gerhart" in d.get("cite", ""):
                authors = [{"@type": "Person", "name": "Peter M. Gerhart"}, person]
            common.update({"@type": "ScholarlyArticle", "headline": d["title"], "author": authors,
                           "citation": plain(d["cite"]), "abstract": d.get("summary", "")})
            return common
        common.update({"@type": "DigitalDocument", "genre": d["genre"], "description": plain(d["cite"])})
        if d["genre"] in ("Brief", "Regulatory comment"):
            common["author"] = person
        m = d.get("matter")
        if m:
            common["about"] = {"@type": "CreativeWork", "name": m.get("title", ""),
                               "description": m.get("desc", "")}
        return common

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
        others = "".join(f'<li><a href="{esc(l["href"])}">{esc(l["label"])}</a></li>'
                         for l in d.get("links", []) if not l["href"].endswith(".pdf"))
        matter_html = ""
        if m:
            mc = f', {cite_html(m["cite"])}' if m.get("cite") else ""
            matter_html = (f'<h2>The matter</h2><p class="mt"><i>{esc(m.get("title", ""))}</i>{mc}</p>'
                           f'<p>{esc(m.get("desc", ""))}</p>')
        summ = f'<h2>About the article</h2><p>{esc(d["summary"])}</p>' if d.get("summary") else ""
        body = f"""<nav class="crumbs" aria-label="Breadcrumb">{crumb_html}</nav>
<article class="docpage">
<h1>{esc(d["title"])}</h1>
<p class="c">{cite_h}</p>
<div class="docwrap">{img}<div>
<p class="meta">{esc(meta_line)}</p>
<p class="cta"><a class="button" href="{rel}{d["pdf"]}">Read the PDF</a></p>
{('<ul class="plain">' + others + '</ul>') if others else ''}
{summ}{matter_html}
<p><a href="{rel}{back}">See it on the {esc(back_name)} page</a> · <a href="{rel}documents/">Every document</a></p>
</div></div>
</article>"""
        extra = ""
        if d["genre"] == "Law review article":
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
        if d["genre"] == "Law review article":
            desc = f'{d["title"]}, {plain(d["cite"])}. ' + (d.get("summary") or "")
        page(path, d["title"], desc[:300], body, extra_head=extra,
             og_type="article", image=(BASE + "assets/covers/" + d["key"] + ".webp") if d["key"] in COVERS else None,
             crumbs=crumbs, rel=rel)

    # ---- the index of every document ----
    groups = {}
    for d in docs:
        groups.setdefault(d["section"], []).append(d)
    idx = ['<h1>Every Document</h1><p class="intro">Every brief, comment, letter, article and court record on this site, '
           'newest first within each group. Each title opens a page about the document; each PDF link opens the document itself.</p>']
    for key in ("publications", "whistleblower", "legislation", "publicservice", "scotus", "writ", "appellate", "trial", "administrative"):
        if key not in groups:
            continue
        idx.append(f'<section id="{key}"><h2>{esc(sections[key])}</h2><ul class="entries">')
        for d in groups[key]:
            when = f' <span class="dt">({esc(human_date(d["iso"]))})</span>' if d["iso"] else ""
            idx.append(f'<li><a href="{d["slug"]}/">{esc(d["title"])}</a>, <span class="c">{esc(plain(d["cite"]))}</span>{when} '
                       f'<a class="lk pdf" href="../{d["pdf"]}">PDF</a></li>')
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
    pages = ["", "about/", "experience/", "filings/", "writing/", "recognition/", "opportunity-engine/", "documents/"]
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
    for f in ("llms.txt", "llms-full.txt"):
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
    c = ex["contact"]
    bio_text = [plain(p) for p in ex["bio"]]
    L = ["# Robert D. (Bobby) Cheren", "",
         "> " + bio_text[0], ""]
    for p in bio_text[1:]:
        L += [p, ""]
    for m in ex.get("about_more", []):
        L += [f"## {m['heading']}", "", plain(m["html"]), ""]
    L += ["## Where to find him", "",
          f"- [Greenbrier Street Brief]({c['substack']}): his essays on West Virginia, published on Substack",
          f"- [YouTube]({c['youtube']}): his videos",
          f"- [X]({c['x']}), [Facebook]({c['facebook']}), [Instagram]({c['instagram']})",
          f"- Email: {c['email']}", "",
          "## Pages", "",
          f"- [Home]({BASE}): the Greenbrier Street Brief, his videos, his current roles, and selected Supreme Court and appellate work",
          f"- [About]({BASE}about/): biography",
          f"- [Experience]({BASE}experience/): positions, education, bar admissions",
          f"- [Matters & Briefs]({BASE}filings/): legislation and policy work, his cases, what he did in each, and the filed briefs and comments",
          f"- [Writing]({BASE}writing/): law review articles, Greenbrier Street Brief essays, articles, presentations",
          f"- [Recognition]({BASE}recognition/): honors, citations to his scholarship, coverage, appearances",
          f"- [Opportunity Engine]({BASE}opportunity-engine/): his free AI coach for finding a job, starting a business or going back to school; "
          "what it is built on, where it is being tested, and how to install it",
          f"- [Every document]({BASE}documents/): one page per document, each linking to the PDF",
          f"- [Full text for AI tools]({BASE}llms-full.txt): every entry on the site and the text of each document", ""]
    for key in ("publications", "whistleblower", "legislation", "publicservice", "scotus", "writ", "appellate", "trial", "administrative"):
        if key not in groups:
            continue
        L += [f"## {sections[key]}", ""]
        for d in groups[key]:
            when = f" ({human_date(d['iso'])})" if d["iso"] and not re.search(r"\b(19|20)\d\d\b", d["cite"]) else ""
            L.append(f"- [{d['title']}]({BASE}documents/{d['slug']}/): {d['genre']}, {plain(d['cite'])}{when}. PDF: {BASE}{d['pdf']}")
        L.append("")
    open(os.path.join(ROOT, "llms.txt"), "w").write("\n".join(L))

    # ---- llms-full.txt: every CV entry, then the text of each document ----
    cv = g["cv"]
    F = L[:]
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
    F += ["## Text of each document", "",
          "Extracted from the PDFs on this site. Page layout, footnote placement and tables may be lost; the PDF is the authoritative copy.", ""]
    for d in docs:
        try:
            txt = subprocess.run(["pdftotext", "-layout", os.path.join(ROOT, d["pdf"]), "-"],
                                 capture_output=True, text=True, timeout=120).stdout
        except Exception:
            txt = ""
        txt = re.sub(r"[ \t]+", " ", txt)
        txt = re.sub(r"\n\s*\n\s*\n+", "\n\n", txt).strip()
        F += [f"### {d['title']}", f"{d['genre']}, {plain(d['cite'])}", f"PDF: {BASE}{d['pdf']}", "", txt, "", "---", ""]
    open(os.path.join(ROOT, "llms-full.txt"), "w").write("\n".join(F))

    # ---- catalog for the PDF metadata script ----
    json.dump([{k: v for k, v in d.items() if k in ("key", "title", "cite", "pdf", "genre", "iso", "section")}
               for d in docs], open(os.path.join(ROOT, "_src", "catalog.json"), "w"), ensure_ascii=False, indent=1)
    return pages + ["documents/" + d["slug"] + "/" for d in docs]

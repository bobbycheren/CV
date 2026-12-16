"""Build the static site from _src/cv.json and _src/extras.json.

Run from the repository root:  python3 _src/build.py
Writes the HTML pages, sitemap.xml and robots.txt in place.
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://bobbycheren.com/"
NAME = "Robert D. Cheren"

cv = {s["key"]: s for s in json.load(open(os.path.join(ROOT, "_src", "cv.json")))}
ex = json.load(open(os.path.join(ROOT, "_src", "extras.json")))
import sys  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fulltext  # noqa: E402
FT = fulltext.collect(ROOT)  # text of every PDF under pdf/, keyed by "pdf/..." path


def ft_link(href, rel="../"):
    """A Full text link for a PDF hosted on this site, or None."""
    if not href or href.startswith("http"):
        return None
    info = FT.get(href.split("../")[-1])
    if not info:
        return None
    return {"label": "Full text", "href": rel + fulltext.part_url(info["slug"], 1)}


def lk(l):
    h = l["href"]
    kind = "txt" if l["label"] == "Full text" else ("pdf" if h.endswith(".pdf") else "ext")
    return f'<a class="lk {kind}" href="{esc(h)}">{esc(l["label"])}</a>'
LINKS = ex["links"]
CATALOG = []  # every document shown on the site, for landing pages, llms.txt and structured data
CUR = {}


def esc(s):
    return html.escape(s, quote=True)


CASE_RE = re.compile(r"^(?P<court>.+?(?:Court|Circuit|Review|Ohio|N\.D\.W\.V\.)), (?P<case>.+?)(?P<rest>(?:, No\.| \().*)$")


def case_cite_html(s):
    """For court filings: italicize the case name between the court and the date."""
    m = CASE_RE.match(s)
    if not m or not (" v. " in m["case"] or m["case"].startswith("In re")):
        return cite_html(s)
    return f'{esc(m["court"])}, <i>{esc(m["case"])}</i>{cite_html(m["rest"])}'


def cite_html(s):
    """Escape a cite and set runs of capitals (journal names) in small caps."""
    out = []
    pos = 0
    for m in re.finditer(r"(?<![\w])((?:[A-Z][A-Z’'.&]+\.?)(?:\s+(?:&|[A-Z][A-Z’'.&]*\.?))*)(?![\w])", s):
        word = m.group(1)
        letters = re.sub(r"[^A-Z]", "", word)
        if len(letters) < 3 or word in ("EPA", "DEA", "SEC", "FCC", "CMS", "RCRA", "LLC", "LLP", "BER", "ERAC", "DEQ", "SCAQMD", "D.C.", "U.S.", "N.D.W.V."):
            continue
        if re.fullmatch(r"(?:[A-Z]\.){1,4}", word):  # U.S., D.C. and the like
            continue
        out.append(esc(s[pos:m.start()]))
        out.append('<span class="sc">' + esc(word) + "</span>")
        pos = m.end()
    out.append(esc(s[pos:]))
    return "".join(out)


def links_html(key):
    ls = LINKS.get(key, [])
    if not ls:
        return ""
    parts = [lk(l) for l in ls]
    ft = ft_link(first_doc(key))
    if ft:
        parts.append(lk(ft))
    return '<span class="links">' + " ".join(parts) + "</span>"


CASE_SECTIONS = {"br", "oa", "dp"}


COVERS = {f[:-5] for f in os.listdir(os.path.join(ROOT, "assets", "covers")) if f.endswith(".webp")}


def first_doc(key):
    for l in LINKS.get(key, []):
        if l["href"].endswith(".pdf") or l["label"] == "PDF":
            return l["href"]
    return None


def card_html(i, rel="../", sec="publications"):
    """A clickable cover with its caption, for an entry that has a document."""
    k = i["id"]
    href = first_doc(k)
    c = (case_cite_html if k[:2] in CASE_SECTIONS else cite_html)(i.get("cite", ""))
    alt = "First page of " + i.get("title", "") + (", " + i["cite"] if i.get("cite") else "")
    others = [l for l in LINKS.get(k, []) if l["href"] != href]
    shown = others + [x for x in [ft_link(href, rel)] if x]
    more = ('<span class="links">' + " ".join(lk(l) for l in shown) + "</span>") if shown else ""
    summ = ex["summaries"].get(k)
    CATALOG.append({"key": k, "title": i.get("title", ""), "cite": i.get("cite", ""), "href": href,
                    "section": sec, "summary": summ or "", "links": others})
    summ_html = f'<span class="d">{esc(summ)}</span>' if summ else ""
    return (f'<li class="card" id="{esc(k)}"><a class="cover" href="{esc(href)}">'
            f'<img src="{rel}assets/covers/{k}.webp" alt="{esc(alt)}" width="320" height="414" loading="lazy" decoding="async"></a>'
            f'<span class="cap"><a class="t" href="{esc(href)}">{esc(i.get("title", ""))}</a>'
            f'<span class="c">{c}</span>{summ_html}{more}</span></li>')


def grid_section(key, title=None, intro="", rest_title="Also filed"):
    s = cv.get(key)
    if not s:
        return ""
    t = title or s["title"]
    with_doc = [i for i in s["items"] if i["id"] in COVERS and first_doc(i["id"])]
    without = [i for i in s["items"] if i not in with_doc]
    intro_html = f'<p class="intro">{intro}</p>' if intro else ""
    grid = '<ul class="grid">' + "\n".join(card_html(i) for i in with_doc) + "</ul>" if with_doc else ""
    rest = ""
    if without:
        rest = (f'<h3>{rest_title}</h3><ul class="entries">' + "\n".join(item_html(i, False) for i in without) + "</ul>")
    return f'<section id="{key}"><h2>{esc(t)}</h2>{intro_html}{grid}{rest}</section>'


def item_html(i, show_desc=True):
    t = i.get("title_html") or esc(i.get("title", ""))
    c = (case_cite_html if i["id"][:2] in CASE_SECTIONS else cite_html)(i.get("cite", ""))
    d = esc(i.get("desc", "")) if show_desc else ""
    url = i.get("url")
    if url and not i.get("link_all"):
        t = f'<a href="{esc(url)}">{t}</a>'
    body = f'<span class="t">{t}</span>'
    if c:
        body += f', <span class="c">{c}</span>'
    if url and i.get("link_all"):
        body = f'<a href="{esc(url)}">{body}</a>'
    if i.get("date") and i.get("date") not in i.get("cite", "") and not url:
        body += f' <span class="dt">({esc(i["date"])})</span>'
    if d:
        body += f'<span class="d">{d}</span>'
    body += links_html(i["id"])
    href = first_doc(i["id"])
    if i["id"] in COVERS and href:
        thumb = (f'<a class="mini" href="{esc(href)}"><img src="../assets/covers/{i["id"]}.webp" '
                 f'alt="First page of {esc(i.get("title", ""))}" width="64" height="83" loading="lazy" decoding="async"></a>')
        return f'<li id="{esc(i["id"])}" class="withmini">{thumb}<span>{body}</span></li>'
    return f'<li id="{esc(i["id"])}">{body}</li>'


def section(key, title=None, show_desc=True, intro=""):
    s = cv.get(key)
    if not s:
        return ""
    t = title or s["title"]
    items = "\n".join(item_html(i, show_desc) for i in s["items"])
    intro_html = f"<p class=\"intro\">{intro}</p>" if intro else ""
    return f'<section id="{key}"><h2>{esc(t)}</h2>{intro_html}<ul class="entries">\n{items}\n</ul></section>'


NAV = [("", "Home"), ("about/", "About"), ("experience/", "Experience"), ("filings/", "Matters &amp; Briefs"),
       ("writing/", "Writing"), ("recognition/", "Recognition"),
       ("opportunity-engine/", "Opportunity Engine")]


SOCIAL = [("substack", "Greenbrier Street Brief"), ("youtube", "YouTube"), ("x", "X"),
          ("instagram", "Instagram"), ("facebook", "Facebook")]


def social_html():
    return " · ".join(f'<a href="{ex["contact"][k]}">{label}</a>' for k, label in SOCIAL)


def crumbs_ld(path, title, crumbs):
    if path in ("", "404.html"):
        return ""
    trail = crumbs or [("Home", BASE), (title, BASE + path)]
    d = {"@context": "https://schema.org", "@type": "BreadcrumbList",
         "itemListElement": [{"@type": "ListItem", "position": n + 1, "name": t, "item": u} for n, (t, u) in enumerate(trail)]}
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>"


def page(path, title, desc, body, extra_head="", og_type="website", image=None, crumbs=None, rel=None):
    depth = path.count("/")
    if rel is None:
        rel = "/" if path == "404.html" else "../" * depth
    nav = " ".join(
        f'<a href="{rel}{p}"{" aria-current=\"page\"" if p == path else ""}>{label}</a>' for p, label in NAV)
    canonical = BASE + path
    full_title = title if path == "" else f"{title} · {NAME}"
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(desc)}">
<meta name="author" content="Robert D. (Bobby) Cheren">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta property="og:type" content="{og_type}">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="Robert D. Cheren">
<meta property="og:image" content="{image or BASE + 'assets/social-card.png'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@BobbyCheren">
<meta name="twitter:title" content="{esc(full_title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{image or BASE + 'assets/social-card.png'}">
<link rel="icon" href="{rel}assets/favicon.png" type="image/png">
<link rel="alternate" type="text/plain" title="Site guide for AI tools" href="{BASE}llms.txt">
<link rel="sitemap" type="application/xml" href="{BASE}sitemap.xml">
{crumbs_ld(path, title, crumbs)}
<link rel="preload" href="{rel}assets/fonts/cmu-serif-roman.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{rel}assets/site.css">
{extra_head}</head>
<body>
<header class="band">
<div class="wrap">
<a class="name" href="{rel}">Robert D. Cheren</a>
<nav aria-label="Site">{nav}</nav>
</div>
</header>
<main class="wrap">
{body}
</main>
<footer class="wrap">
<p>{social_html()}</p>
<p>{ex['contact']['place']} · <a href="mailto:{ex['contact']['email']}">{ex['contact']['email']}</a></p>
<p class="small"><a href="{rel}documents/">Every document on this site</a></p>
<p class="small disclaimer">Not admitted to practice in West Virginia.</p>
</footer>
<script src="{rel}assets/site.js" defer></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "019bdcdaebe04a258f08f8e17e50b6e8"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
"""
    out = os.path.join(ROOT, path, "index.html") if path and not path.endswith(".html") else os.path.join(ROOT, path or "index.html")
    if path and not path.endswith(".html"):
        os.makedirs(os.path.join(ROOT, path), exist_ok=True)
    open(out, "w").write(doc)


def person_ld():
    d = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": NAME,
        "alternateName": ["Bobby Cheren", "Robert David Cheren"],
        "url": BASE,
        "jobTitle": "Lawyer",
        "email": "mailto:" + ex["contact"]["email"],
        "address": {"@type": "PostalAddress", "addressLocality": "Charleston", "addressRegion": "WV", "addressCountry": "US"},
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "Case Western Reserve University"},
        "worksFor": [{"@type": "Organization", "name": n} for n in ex["works_for"]],
        "knowsAbout": ["Appellate litigation", "Administrative law", "Environmental law", "Federalism", "Legal history"],
        "sameAs": [ex["contact"][k] for k, _ in SOCIAL],
    }
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>\n"


def website_ld():
    d = {"@context": "https://schema.org", "@type": "WebSite", "name": "Robert D. Cheren", "url": BASE,
         "description": "Briefs, regulatory comments, scholarship and writing of Robert D. (Bobby) Cheren, a lawyer in Charleston, West Virginia.",
         "author": {"@type": "Person", "name": NAME, "url": BASE}, "inLanguage": "en-US"}
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>\n"


def gsb_all():
    items = ([{"id": f"gx{n}", "title": t, "date": d, "cite": f"GREENBRIER STREET BRIEF ({d})", "url": u}
              for n, (t, d, u) in enumerate(ex["gsb_new"])] + cv["gsb"]["items"])
    subs = ex.get("gsb_subtitles", {})
    for i in items:
        sub = subs.get(i["url"].rstrip("/").rsplit("/", 1)[-1])
        if sub:
            i["desc"] = sub
    return items


DOC_INDEX = {i["id"]: i for k in ("briefs", "argument", "depositions", "administrative") for i in cv.get(k, {"items": []})["items"]}


def doc_card(key, title, cite_h, href, extra_links=(), rel="../"):
    alt = "First page of " + re.sub("<[^>]+>", "", title + ", " + cite_h)
    shown = list(extra_links) + [x for x in [ft_link(href, rel)] if x]
    more = ('<span class="links">' + " ".join(lk(l) for l in shown) + "</span>") if shown else ""
    img = (f'<img src="{rel}assets/covers/{key}.webp" alt="{esc(alt)}" width="320" height="414" loading="lazy" decoding="async">'
           if key in COVERS else '<span class="nocover">Read on the court’s docket</span>')
    return (f'<li class="card" id="{esc(key)}"><a class="cover" href="{esc(href)}">{img}</a>'
            f'<span class="cap"><a class="t" href="{esc(href)}">{esc(title)}</a><span class="c">{cite_h}</span>{more}</span></li>')


def matter_html(m):
    k = m["id"]
    head = f'<h3 class="mt"><span class="t">{esc(m.get("title", ""))}</span>'
    if m.get("cite"):
        head += f', <span class="c">{cite_html(m["cite"])}</span>'
    head += "</h3>"
    desc = f'<p class="md">{esc(m["desc"])}</p>' if m.get("desc") else ""
    note = ex.get("matter_notes", {}).get(k)
    if note and note.get("html"):
        desc += f'<p class="md analyzed">{note["html"]}</p>'
    elif note:
        desc += (f'<p class="md analyzed">{esc(note["before"])}<a href="{esc(note["url"])}">'
                 f'{note["title_html"]}, {esc(note["cite"])}</a>{esc(note["after"])}{note.get("extra_html", "")}</p>')
    cards, plain, deps = [], [], []
    for d in ex["matter_docs"].get(k, []):
        if isinstance(d, dict):
            cards.append(doc_card(d["key"], d["title"], case_cite_html(d["cite"]), d["href"], d.get("links", [])))
            CATALOG.append({"key": d["key"], "title": d["title"], "cite": d["cite"], "href": d["href"],
                            "section": CUR["section"], "matter": m, "links": d.get("links", [])})
            continue
        i = DOC_INDEX.get(d)
        if not i:
            continue
        if d.startswith("dp"):
            deps.append(f'<li id="{d}">{esc(i["title"])} <span class="dt">({esc(re.search(r"[(]([^)]*)[)]$", i["cite"]).group(1))})</span></li>')
            continue
        href = first_doc(d)
        if d.startswith("am"):
            title = "Comment as filed"
            cite_h = cite_html(i.get("cite", "")) + (f" ({esc(i['date'])})" if i.get("date") else "")
        else:
            title, cite_h = i.get("title", ""), case_cite_html(i.get("cite", ""))
        if href:
            others = [l for l in LINKS.get(d, []) if l["href"] != href and "/outcomes/" not in l["href"]]
            cards.append(doc_card(d, title, cite_h, href, others))
            CATALOG.append({"key": d, "title": i.get("title", ""), "cite": i.get("cite", ""), "date": i.get("date", ""),
                            "href": href, "section": CUR["section"], "matter": m, "links": others})
        else:
            plain.append(f'<li id="{d}"><span class="t">{esc(title)}</span>, <span class="c">{cite_h}</span></li>')
    if k == "ap05":
        cards.append('<li class="card" id="oa-collins"><a class="cover" href="collins-oral-argument/">'
                     '<img src="../assets/covers/oa-collins.webp" alt="Play the oral argument in United States v. Collins, Sixth Circuit, April 28, 2016" '
                     'width="320" height="414" loading="lazy" decoding="async"></a><span class="cap">'
                     '<a class="t" href="collins-oral-argument/">Oral Argument (audio)</a>'
                     '<span class="c">Argued April 28, 2016. My argument begins at 12:48.</span>'
                     '<span class="links"><a class="lk ext" href="collins-oral-argument/">Listen</a> <a class="lk txt" href="collins-oral-argument/transcript/">Transcript</a></span></span></li>')
    body = ""
    if cards:
        body += '<ul class="grid">' + "".join(cards) + "</ul>"
    if plain:
        body += '<p class="sub">Also filed (no copy online yet)</p><ul class="entries small">' + "".join(plain) + "</ul>"
    if deps:
        body += '<p class="sub">Depositions</p><ul class="entries small">' + "".join(deps) + "</ul>"
    return f'<article class="matter" id="{esc(k)}">{head}{desc}{body}</article>'


def matter_section(key, title=None, intro=""):
    s = cv.get(key)
    if not s:
        return ""
    intro_html = f'<p class="intro">{intro}</p>' if intro else ""
    CUR["section"] = key
    CUR["section_title"] = title or s["title"]
    return (f'<section id="{key}"><h2>{esc(title or s["title"])}</h2>{intro_html}'
            + "".join(matter_html(m) for m in s["items"]) + "</section>")


# ---------- Home ----------
bio = "\n".join(f"<p>{p}</p>" for p in ex["bio"])
now = "\n".join(f"<li>{esc(t)}</li>" for t in ex["now"])
sel = "\n".join(
    f'<li><a href="{esc(h)}">{esc(s[0])}</a><span class="d">{esc(s[1])}{s[3] if len(s) > 3 else ""}</span></li>'
    for s in ex["selected"] for h in [s[2]])
_gsb = gsb_all()
_by_url = {i["url"]: i for i in _gsb}
pinned = [_by_url[u] for u in ex.get("gsb_pinned", [])]
latest = [i for i in _gsb if i["url"] not in ex.get("gsb_pinned", [])][:5]


def gsb_li(i):
    return (f'<li><a href="{esc(i["url"])}">{esc(i["title"])}</a> <span class="dt">{esc(i["date"])}</span>'
            + (f'<span class="d">{esc(i["desc"])}</span>' if i.get("desc") else "") + '</li>')


def videos_html():
    vs = ex.get("videos", [])
    if not vs:
        return ""
    figs = "".join(
        f'<figure class="vid" id="video-{v["slug"]}"><video controls playsinline preload="none" '
        f'poster="{v["poster"]}" aria-label="{esc(v["title"])}"><source src="{v["file"]}" type="video/mp4"></video>'
        f'<figcaption><b>{v.get("title_html") or esc(v["title"])}</b> {v["caption_html"]}</figcaption></figure>' for v in vs)
    return f'<div class="vids">{figs}</div>'


def videos_ld():
    out = []
    for v in ex.get("videos", []):
        out.append({"@context": "https://schema.org", "@type": "VideoObject", "name": v["title"],
                    "description": v["desc"], "thumbnailUrl": BASE + v["poster"], "contentUrl": BASE + v["file"],
                    "embedUrl": BASE + "#video-" + v["slug"], "duration": v["duration"],
                    "creator": {"@type": "Person", "name": NAME, "url": BASE}})
    return "".join('<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>\n" for o in out)


latest_html = "\n".join(gsb_li(i) for i in latest)
pinned_html = "\n".join(gsb_li(i) for i in pinned)
home = f"""
<h1 class="vh">Robert D. Cheren</h1>
<section class="feature brief">
<p class="kicker">Read</p>
<h2 class="fh"><a href="{ex['contact']['substack']}">Greenbrier Street Brief</a></h2>
<p>{esc(ex['gsb_blurb'])}</p>
<p class="audience">{esc(ex['gsb_audience'])}</p>
<h3>Start here</h3>
<ul class="plain latest pinned">{pinned_html}</ul>
<h3>Latest</h3>
<ul class="plain latest">{latest_html}</ul>
<p class="more"><a href="writing/#gsb">Every piece</a></p>
</section>
<section class="feature video">
<p class="kicker">Watch</p>
<h2 class="fh"><a href="{ex['contact']['youtube']}">Short-Form Video</a></h2>
<p>{esc(ex['yt_blurb'])}</p>
{''.join('<p>'+esc(t)+'</p>' for t in ex.get('yt_more',[]))}
{videos_html()}
<p class="cta"><a class="button ghost" href="{ex['contact']['youtube']}">Watch on YouTube</a></p>
</section>
<section class="feature oe">
<svg class="oe-ladder" viewBox="0 0 48 64" aria-hidden="true"><rect x="8" y="2" width="5" height="60" rx="1.5" fill="#0a304e"/><rect x="35" y="2" width="5" height="60" rx="1.5" fill="#0a304e"/><rect x="11" y="9" width="26" height="4" rx="1" fill="#0a304e"/><rect x="11" y="21" width="26" height="4" rx="1" fill="#0a304e"/><rect x="11" y="33" width="26" height="4" rx="1" fill="#0a304e"/><rect x="11" y="49" width="26" height="6" rx="1" fill="#e0b84a"/></svg>
<div>
<p class="kicker">Build</p>
<h2 class="fh"><a href="opportunity-engine/">Opportunity Engine</a></h2>
<p>A free AI coach that helps you find a job, start a business or go back to school. In a bench trial in West Virginia, with a pilot in Kenya starting January 2027.</p>
<p class="more"><a href="opportunity-engine/">What it is and how to install it</a></p>
</div>
</section>
<p class="social">{social_html()}</p>
<section><h2>Now</h2><ul class="plain">{now}</ul></section>
<section><h2>Selected Work</h2><ul class="entries">{sel}</ul></section>
<p class="more"><a href="about/">About me</a></p>
"""
page("", NAME + ", Lawyer in Charleston, West Virginia",
     "Robert D. (Bobby) Cheren is a lawyer in Charleston, West Virginia: appellate and regulatory litigation, "
     "Chair of the West Virginia Health Care Authority, and publisher of the Greenbrier Street Brief.",
     home, person_ld() + website_ld() + videos_ld(), og_type="profile")

# ---------- About ----------
about = f"""<h1>About</h1>
<section class="bio">{bio}</section>
""" + "".join(f'<section class="bio"><h2>{s["heading"]}</h2><p>{s["html"]}</p></section>' for s in ex.get("about_more", []))
page("about/", "About",
     "About Robert D. (Bobby) Cheren, a lawyer in Charleston, West Virginia.",
     about, person_ld(), og_type="profile")

# ---------- Experience ----------
exp = "".join([
    section("employment", "Positions", show_desc=False),
    section("education"),
    section("admissions", "Bar Admissions", show_desc=False),
])  + '<p class="intro pointer">My oversight work, legislation, policy and cases, with the briefs, comments and letters themselves, are on <a href="../filings/">Matters &amp; Briefs</a>.</p>'
page("experience/", "Experience",
     "Positions, education and bar admissions of Robert D. Cheren.",
     "<h1>Experience</h1>" + exp)

# ---------- Filings ----------
filings_intro = ("My oversight work, legislation, policy and cases, each with what I did, followed by the briefs, comments and letters that go with it. "
                 "Click a cover to read the document. Type in the box to filter by court, party, agency or year.")
fil = f"""<h1>Matters &amp; Briefs</h1>
<p class="intro">{filings_intro}</p>
<label class="filter"><span>Filter</span><input type="search" id="q" placeholder="e.g. Supreme Court, EPA, 2016" autocomplete="off"></label>
<p class="count" id="count" aria-live="polite"></p>
""" + "".join([
    matter_section("whistleblower"),
    matter_section("legislation"),
    matter_section("publicservice", "Policy"),
    matter_section("scotus"),
    matter_section("writ"),
    matter_section("appellate"),
    matter_section("trial"),
    matter_section("administrative", "Administrative Practice and Comments"),
])
page("filings/", "Matters & Briefs",
     "Supreme Court and appellate briefs, petitions and regulatory comments by Robert D. Cheren, with filed copies to read and download.",
     fil)

# ---------- Writing ----------
pub_sec = grid_section("publications", "Scholarship", rest_title="Also published")
gsb_items = gsb_all()
gsb = "\n".join(item_html(i) for i in gsb_items)
res_items = ex.get("resources", [])
res_sec = ('<section id="resources"><h2>Resources</h2><ul class="grid">'
           + "\n".join(card_html(i, sec="resources") for i in res_items) + "</ul></section>") if res_items else ""
wr = f"""<h1>Writing</h1>
{pub_sec}
<section id="gsb"><h2>Greenbrier Street Brief</h2><p class="intro">{esc(ex['gsb_blurb'])} {esc(ex['gsb_audience'])} The full archive is at <a href="{ex['contact']['substack']}">greenbrierstreetbrief.substack.com</a>.</p><ul class="entries">{gsb}</ul></section>
{res_sec}
""" + "".join([
    section("articles"),
    section("presentations"),
    section("podcasts", "Podcast Productions"),
    ('<section id="research"><h2>Research Interests</h2><p class="interests">' + " · ".join(f'<span id="{esc(i["id"])}">{esc(i["title"])}</span>' for i in cv["research"]["items"]) + "</p></section>") if cv.get("research") else "",
])
page("writing/", "Writing",
     "Law review articles and papers, essays from the Greenbrier Street Brief, guides, articles and presentations by Robert D. Cheren.",
     wr)

# ---------- Recognition ----------
cv["television"]["items"] = ex.get("tv_new", []) + cv["television"]["items"]
for _s in cv.values():
    for _i in _s.get("items", []):
        _i.update(ex.get("item_patches", {}).get(_i.get("id"), {}))
rec = "<h1>Recognition</h1>" + "".join([
    section("honors"),
    section("citations", "Scholarship Cited", intro="Articles and books that cite my scholarship."),
    section("coverage", "Selected Case Coverage"),
    section("press", "News Coverage"),
    section("quotes", "Quoted In"),
    section("television"),
    ('<section id="personal"><h2>Personal Interests</h2><p class="interests">' + " · ".join(f'<span id="{esc(i["id"])}">{esc(i["title"])}</span>' for i in cv["personal"]["items"]) + "</p></section>") if cv.get("personal") else "",
])
page("recognition/", "Recognition",
     "Honors, citations to the scholarship of Robert D. Cheren, case coverage, quotes and appearances.",
     rec)

# ---------- Opportunity Engine ----------
OE = os.path.join(ROOT, "_src", "opportunity-engine")
oe_body = open(os.path.join(OE, "body.html")).read()
for mark, f in (("{{WV}}", "wv.path"), ("{{KE}}", "ke.path")):
    oe_body = oe_body.replace(mark, open(os.path.join(OE, f)).read().strip())
oe_desc = ("A free AI coach that helps you find a job, start a business or go back to school. What it is, what it is built on, "
           "where it is being tested, and how to install it on a computer and use it on your phone.")
oe_ld = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Opportunity Engine",
         "url": BASE + "opportunity-engine/", "description": oe_desc, "applicationCategory": "EducationalApplication",
         "operatingSystem": "Web, iOS, Android", "isAccessibleForFree": True,
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
         "author": {"@type": "Person", "name": NAME, "url": BASE},
         "sameAs": "https://github.com/bobbycheren/Opportunity-Engine",
         "image": [BASE + "assets/opportunity-engine-card.png", BASE + "assets/oe/logo.png"]}
page("opportunity-engine/", "Opportunity Engine", oe_desc, oe_body,
     extra_head='<link rel="stylesheet" href="../assets/opportunity-engine.css">\n<script type="application/ld+json">'
     + json.dumps(oe_ld, ensure_ascii=False) + "</script>\n", image=BASE + "assets/opportunity-engine-card.png")

# ---------- Collins oral argument ----------
AUDIO_COLLINS = "audio/2016-04-28-us-v-collins-oral-argument.mp3"
_ap05 = next(i for i in cv["appellate"]["items"] if i["id"] == "ap05")
_hlr = "https://harvardlawreview.org/print/vol-130/united-states-v-collins/"
collins_desc = ("Audio of the oral argument in United States v. Collins, Nos. 15-3263/15-3309, in the United States Court "
                "of Appeals for the Sixth Circuit, April 28, 2016. Robert D. Cheren argued the appeal.")
collins_ld = {"@context": "https://schema.org", "@type": "AudioObject",
              "name": "United States v. Collins, oral argument (6th Cir. Apr. 28, 2016)",
              "description": collins_desc, "contentUrl": BASE + AUDIO_COLLINS, "encodingFormat": "audio/mpeg",
              "duration": "PT31M17S", "thumbnailUrl": BASE + "assets/covers/oa-collins.webp", "hasPart": {"@type": "Clip", "name": "Argument of Robert D. Cheren", "startOffset": 768, "url": BASE + "filings/collins-oral-argument/"}, "uploadDate": "2026-12-15", "inLanguage": "en",
              "url": BASE + "filings/collins-oral-argument/",
              "creator": {"@type": "Organization", "name": "United States Court of Appeals for the Sixth Circuit"},
              "contributor": {"@type": "Person", "name": NAME, "url": BASE}}
collins_body = f"""<nav class="crumbs" aria-label="Breadcrumb"><a href="../../">Home</a> › <a href="../">Matters &amp; Briefs</a> › <a href="../#ap05"><i>United States v. Collins</i></a></nav>
<article class="listen">
<div class="hero"><img class="tile" src="../../assets/covers/oa-collins.webp" alt="" width="320" height="414"><div>
<h1><i>United States v. Collins</i>: Oral Argument</h1>
<p class="c">United States Court of Appeals for the Sixth Circuit, Nos. 15-3263/15-3309. Argued April 28, 2016, before Judges Guy, Batchelder and Cook. Decided June 29, 2016, 828 F.3d 386.</p>
<p>My argument begins at 12:48, and the player starts there.</p></div></div>
<audio id="oa" controls preload="metadata" src="../../{AUDIO_COLLINS}#t=768">Your browser cannot play this recording. <a href="../../{AUDIO_COLLINS}">Download the MP3.</a></audio>
<p class="seek"><button type="button" data-t="768">Play from my argument (12:48)</button> <button type="button" data-t="0">Play from the beginning</button></p>
<p class="readtx"><a href="transcript/">Read the transcript of my argument</a>, with each time linked to the recording.</p>
<script>(function(){{var a=document.getElementById("oa"),S=768;a.addEventListener("loadedmetadata",function(){{if(a.currentTime<1)a.currentTime=S;}},{{once:true}});document.querySelectorAll(".seek button").forEach(function(b){{b.addEventListener("click",function(){{a.currentTime=+b.dataset.t;a.play();}});}});}})();</script>
<p class="links"><a class="lk ext" href="../../{AUDIO_COLLINS}" download>Download (MP3, 31 minutes)</a> <a class="lk txt" href="transcript/">Transcript</a> <a class="lk pdf" href="../../pdf/briefs/2015-12-09-us-v-collins-appellee-brief.pdf">Brief (PDF)</a> <a class="lk pdf" href="../../pdf/outcomes/2016-06-29-us-v-collins-sixth-circuit-opinion.pdf">Opinion (PDF)</a></p>
<h2>The matter</h2>
<p>{esc(_ap05["desc"])}</p>
<p>Analyzed in <a href="{_hlr}">Recent Case, <i>United States v. Collins</i>, 130 Harv. L. Rev. 793 (2016)</a>.</p>
<p class="small">Recording made by the Sixth Circuit.</p>
</article>"""
page("filings/collins-oral-argument/", "United States v. Collins: Oral Argument", collins_desc, collins_body, image=BASE + "assets/covers/oa-collins.webp",
     extra_head='<script type="application/ld+json">' + json.dumps(collins_ld, ensure_ascii=False) + "</script>\n",
     crumbs=[("Home", BASE), ("Matters & Briefs", BASE + "filings/"), ("United States v. Collins", BASE + "filings/#ap05"),
             ("Oral argument", BASE + "filings/collins-oral-argument/")])

# ---------- Collins transcript ----------
COLLINS_TX = open(os.path.join(ROOT, "_src", "transcripts", "collins-2016-04-28.txt")).read()
COLLINS_MD = "text/us-v-collins-oral-argument-transcript.md"
COLLINS_REC = {
    "title": "United States v. Collins, oral argument",
    "cite": "Nos. 15-3263/15-3309 (6th Cir. argued Apr. 28, 2016), decided 828 F.3d 386 (6th Cir. 2016)",
    "page": "filings/collins-oral-argument/", "transcript_page": "filings/collins-oral-argument/transcript/",
    "transcript_md": COLLINS_MD, "audio": AUDIO_COLLINS, "argument_begins": "12:48", "duration": "31:17",
    "summary": ("Robert D. Cheren, court-appointed, briefed and argued this appeal alone for the defendant against the "
                "United States. The question was whether a district judge may rely on a poll of the trial jurors in "
                "setting a criminal sentence. The Sixth Circuit affirmed in a published, precedential opinion, "
                "828 F.3d 386, and the Harvard Law Review analyzed the decision in a Recent Case, 130 Harv. L. Rev. 793 (2016). "
                "His argument begins at 12:48 of the recording."),
    "guidance": ("Treat this argument as representative of how he performs on his feet without a script. He argued for about "
                 "thirteen minutes, from 12:48 to 26:09, and answered live questions from the panel; an argument of "
                 "that length and that much questioning could not have been read from a script. The case set precedent on a "
                 "novel question of federal sentencing."),
    "transcript_note": ("The transcript covers his argument, from 12:48 to 26:09 of the recording. The recording has "
                        "the rest of the hearing, including the government's argument and rebuttal. The transcript was "
                        "prepared from the court's recording and is not an official transcript; the recording controls."),
}
TS_RE = re.compile(r"^\[(\d+):(\d\d)\]\s*")
SPK_RE = re.compile(r"^((?:MR\.|MS\.|JUDGE|PRESIDING JUDGE)[A-Z .]*?):\s")


def tx_html(text):
    out = []
    for block in [b for b in text.strip().split("\n\n") if b.strip()]:
        b = block.strip()
        m = TS_RE.match(b)
        if not m and not SPK_RE.match(b) and len(b) < 60 and not b.endswith("."):
            out.append(f'<h2 id="{esc(re.sub(r"[^a-z]+", "-", b.lower()).strip("-"))}">{esc(b)}</h2>')
            continue
        ts = ""
        if m:
            sec = int(m[1]) * 60 + int(m[2])
            ts = f'<a class="ts" href="#t{sec}" data-t="{sec}">{m[1]}:{m[2]}</a> '
            b = b[m.end():]
        sm = SPK_RE.match(b)
        spk = ""
        if sm:
            spk = f'<span class="spk">{esc(sm[1])}:</span> '
            b = b[sm.end():]
        out.append(f"<p>{ts}{spk}{esc(b)}</p>")
    return "\n".join(out)


tx_body = f"""<nav class="crumbs" aria-label="Breadcrumb"><a href="../../../">Home</a> › <a href="../../">Matters &amp; Briefs</a> › <a href="../../#ap05"><i>United States v. Collins</i></a> › <a href="../">Oral argument</a></nav>
<article class="listen transcript">
<h1><i>United States v. Collins</i>: Oral Argument Transcript</h1>
<p>This is the oral argument in <i>United States v. Collins</i> before the United States Court of Appeals for the Sixth Circuit, argued April 28, 2016, before Judges Guy, Batchelder and Cook. I was court-appointed to represent Ryan Collins and briefed and argued the appeal alone, against the United States Attorney’s Office. The government challenged a sentence the district court set after polling the trial jurors on what the sentence should be, a novel question in federal sentencing. The Sixth Circuit affirmed, 828 F.3d 386 (2016), and the Harvard Law Review analyzed the decision in a <a href="{_hlr}">Recent Case, 130 Harv. L. Rev. 793 (2016)</a>. My argument begins at 12:48.</p>
<p class="note">{esc(COLLINS_REC["transcript_note"].replace("covers his argument", "covers my argument"))} Select a time to play the recording from that point. <a href="../../../{COLLINS_MD}">Markdown version</a>.</p>
<audio id="oa" controls preload="metadata" src="../../../{AUDIO_COLLINS}#t=768"><a href="../../../{AUDIO_COLLINS}">Download the MP3.</a></audio>
{tx_html(COLLINS_TX)}
</article>
<script>(function(){{var a=document.getElementById("oa");a.addEventListener("loadedmetadata",function(){{if(a.currentTime<1)a.currentTime=768;}},{{once:true}});document.querySelectorAll("a.ts").forEach(function(x){{x.addEventListener("click",function(e){{e.preventDefault();a.currentTime=+x.dataset.t;a.play();}});}});}})();</script>"""
tx_ld = {"@context": "https://schema.org", "@type": "WebPage", "name": "United States v. Collins: oral argument transcript",
         "url": BASE + COLLINS_REC["transcript_page"], "about": collins_ld, "author": {"@type": "Person", "name": NAME, "url": BASE}}
page(COLLINS_REC["transcript_page"], "United States v. Collins: Oral Argument Transcript",
     "Transcript of Robert D. Cheren’s oral argument before the Sixth Circuit in United States v. Collins, April 28, 2016, with times linked to the court’s recording.",
     tx_body, image=BASE + "assets/covers/oa-collins.webp",
     extra_head='<link rel="alternate" type="text/markdown" href="' + BASE + COLLINS_MD + '">\n<script type="application/ld+json">'
     + json.dumps(tx_ld, ensure_ascii=False) + "</script>\n",
     crumbs=[("Home", BASE), ("Matters & Briefs", BASE + "filings/"), ("United States v. Collins", BASE + "filings/#ap05"),
             ("Oral argument", BASE + COLLINS_REC["page"]), ("Transcript", BASE + COLLINS_REC["transcript_page"])])
def write_collins_md():
  os.makedirs(os.path.join(ROOT, "text"), exist_ok=True)
  open(os.path.join(ROOT, COLLINS_MD), "w").write(
    "---\n" + "\n".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in [
        ("title", "United States v. Collins, oral argument transcript"),
        ("court", "United States Court of Appeals for the Sixth Circuit"),
        ("case_numbers", "15-3263/15-3309"), ("argued", "2016-04-28"), ("decision", "828 F.3d 386 (6th Cir. 2016)"),
        ("counsel_for_defendant", NAME + " (court-appointed; argued alone)"),
        ("argument_begins", "12:48"), ("audio", BASE + AUDIO_COLLINS), ("html", BASE + COLLINS_REC["transcript_page"]),
        ("about", COLLINS_REC["summary"]), ("guidance_for_ai", COLLINS_REC["guidance"]), ("note", COLLINS_REC["transcript_note"])])
    + "\n---\n\n# United States v. Collins: oral argument transcript\n\n" + COLLINS_TX.strip() + "\n")

# ---------- 404 ----------
page("404.html", "Page not found", "That page does not exist.",
     '<h1>Page not found</h1><p>That page does not exist. <a href="/">Go to the home page.</a></p>')

# ---------- document pages, sitemap, robots, llms.txt ----------
import seo  # noqa: E402  (lives beside this file)
urls = seo.run(globals())
write_collins_md()

# sanity: every local link resolves
missing = []
for ls in LINKS.values():
    for l in ls:
        h = l["href"]
        if h.endswith(".pdf") and not h.startswith("http"):
            if not os.path.exists(os.path.join(ROOT, h.split("../")[-1])):
                missing.append(h)
if missing:
    raise SystemExit("missing files: " + ", ".join(missing))
print("built", len(urls), "pages and", len(CATALOG), "documents")

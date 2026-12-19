"""The Bills Proposed page (bills/).

Bills come from _src/bills.json: the summaries there are copied word for word
from the Greenbrier Street Legislative Agenda (Version of Nov. 8, 2026). A 2027
bill appears only once its Greenbrier Street Brief article is published, and no
sponsor is named. The Right to Refuse Law summary comes from the CV.
One exception, at his request (Dec. 17, 2026): the AI case preparation summary
states the unsettled law the way his Twenty-Dollar Jury article does.
"""
import datetime
import html
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://bobbycheren.com/"
GSB = "https://greenbrierstreetbrief.substack.com/p/"
NAME = "Robert D. Cheren"

PATH = "bills/"
TITLE = "Bills Proposed"
DESC = ("Robert D. (Bobby) Cheren's West Virginia legislation: the Right to Refuse Law, passed in 2018; the bills he has "
        "proposed for the 2027 Regular Session, each with its summary from his legislative agenda, his Greenbrier Street "
        "Brief article and, for some, a short video; and the national drug quota reform his DEA case inspired.")
PUBLISHED = "2026-12-17"
IMAGE = "assets/bills/social.jpg"

# bill's Brief slug -> (video file key, label, caption, ISO 8601 duration, first-posted date or None)
# A video whose first-posted date is not confirmed gets no VideoObject until it is.
VIDEOS = {
    "more-cops-on-the-beat": ("more-cops-on-the-beat", "More Cops on the Beat", "", "PT37S", "2026-11-21"),
    "a-moments-notice": ("firearms-appreciation-day", "Firearms Appreciation Day", "With State Senator Lance Wheeler.", "PT46S", "2026-12-12T13:40:00-05:00"),
    "who-gets-disarmed-in-west-virginia": ("who-gets-disarmed", "Who Gets Disarmed in West Virginia", "", "PT49S", "2026-11-14"),
    "three-years-if-you-want-them": ("three-years", "Three Years, If You Want Them", "", "PT46S", "2026-11-07"),
}

QUOTA = ("At the West Virginia Attorney General&rsquo;s office, Attorney General Morrisey identified the national drug quota "
         "system as a root of the opioid crisis. I saw that a petition for review against that year&rsquo;s quotas would put "
         "the question before a court, and I filed it for the State in <i>West Virginia v. DEA</i>, No. 17-1256 (D.C. Cir.). "
         "The case led to a rulemaking that reformed the quota system, and Congress later wrote those reforms into federal law. "
         "The SUPPORT for Patients and Communities Act, Pub. L. No. 115-271, &sect; 3282 (2018), now requires DEA, when it sets "
         "quotas for fentanyl, oxycodone, hydrocodone, oxymorphone and hydromorphone, to estimate how much of each is diverted "
         "and to reduce the quotas to account for it. 21 U.S.C. &sect; 826(i).")
QUOTA_PLAIN = html.unescape(QUOTA.replace("<i>", "").replace("</i>", ""))
RTR = ("Right to Refuse Law", "W. Va. Code § 60A-5-509 (S.B. 273). Passed in 2018.",
       "Gives doctors and pharmacists an enforceable right to refuse to prescribe narcotics.")

DATA = json.load(open(os.path.join(HERE, "bills.json"), encoding="utf-8"))


def esc(s):
    return (html.escape(s, quote=False).replace("’", "&rsquo;").replace("“", "&ldquo;")
            .replace("”", "&rdquo;").replace("–", "&ndash;").replace("§", "&sect;"))


def fdate(d):
    dt = datetime.date.fromisoformat(d)
    m = ["Jan.", "Feb.", "Mar.", "Apr.", "May", "June", "July", "Aug.", "Sept.", "Oct.", "Nov.", "Dec."][dt.month - 1]
    return f"{m} {dt.day}, {dt.year}"


def article(slug):
    return json.load(open(os.path.join(HERE, "gsb", slug + ".json"), encoding="utf-8"))


def bills():
    """Each published bill with its Brief article record; a bill whose article is missing is skipped."""
    out = []
    for b in DATA["bills"]:
        p = os.path.join(HERE, "gsb", b["gsb"] + ".json")
        if os.path.exists(p):
            out.append(dict(b, art=article(b["gsb"])))
    return out


def video_html(slug, rel):
    if slug not in VIDEOS:
        return ""
    key, label, cap, _, _ = VIDEOS[slug]
    capt = f"<b>{esc(label)}</b>" + (f" {esc(cap)}" if cap else "")
    return (f'<figure class="vid bill-vid"><video controls playsinline preload="none" '
            f'poster="{rel}assets/covers/video-{key}.webp" aria-label="{esc(label)}">'
            f'<source src="{rel}video/{key}.mp4" type="video/mp4"></video><figcaption>{capt}</figcaption></figure>')


def body(rel="../"):
    parts, cur = [], None
    for b in bills():
        if b["section"] != cur:
            parts.append(f'<h3 class="bill-sec">{esc(b["section"])}</h3>')
            cur = b["section"]
        a = b["art"]
        parts.append(
            f'<article class="bill" id="{b["gsb"]}"><h4>{esc(b["title"])}</h4><p>{esc(b["summary"])}</p>'
            f'<p class="bill-art"><span class="lbl">Greenbrier Street Brief</span> '
            f'<a href="{GSB}{b["gsb"]}"><i>{esc(a["title"])}</i></a> ({fdate(a["date"])}). '
            f'<a class="lk" href="{rel}writing/gsb/{b["gsb"]}/">Full text on this site</a></p>'
            f'{video_html(b["gsb"], rel)}</article>')
    proposed = "\n".join(parts)
    return f'''<article class="history-page bills">
<h1>{TITLE}</h1>

<h2>Passed</h2>
<article class="bill" id="right-to-refuse">
<h4>{RTR[0]}</h4>
<p class="status">{esc(RTR[1])}</p>
<p>{esc(RTR[2])}</p>
</article>

<h2>Proposed for the 2027 Regular Session</h2>
{proposed}

<h2>Inspired</h2>
<article class="bill" id="quota-reform">
<h4>National Drug Quota Reform</h4>
<p>{QUOTA}</p>
<p class="bill-art"><a href="{rel}filings/#ap03"><i>West Virginia v. DEA</i> on Matters &amp; Briefs</a></p>
</article>
</article>'''


STYLE = """<style>
.bills h2{margin-top:2.2rem}
.bill-sec{font-variant:small-caps;letter-spacing:.04em;font-weight:400;margin:1.8rem 0 .4rem;color:var(--muted,#555)}
.bill{margin:0 0 1.6rem;padding-bottom:1.2rem;border-bottom:1px solid var(--rule,#ddd)}
.bill h4{font-size:1.1em;margin:.2rem 0 .4rem}
.bill .status{font-size:.9em;margin:.1rem 0 .4rem}
.bill-art{font-size:.95em}
.bill-art .lbl{font-variant:small-caps;letter-spacing:.03em}
.bill-art .lk{margin-left:.4rem;font-size:.9em}
.bill-vid{max-width:320px;margin:1rem 0 0}
.bill-vid video{width:100%;height:auto}
#right-to-refuse{border-bottom:0;padding-bottom:0;margin-bottom:0}
#right-to-refuse p:last-child{margin-bottom:0}
.bills #right-to-refuse + h2{margin-top:1.4rem}
</style>
"""


def ld():
    today = datetime.date.today().isoformat()
    author = {"@type": "Person", "name": NAME, "alternateName": "Bobby Cheren", "url": BASE}
    items = [{"@type": "Legislation", "name": RTR[0], "legislationIdentifier": "W. Va. Code § 60A-5-509",
              "alternateName": "S.B. 273", "legislationJurisdiction": "West Virginia", "legislationDate": "2018",
              "abstract": RTR[2]}]
    for b in bills():
        a = b["art"]
        items.append({"@type": "Legislation", "name": b["title"], "legislationJurisdiction": "West Virginia",
                      "abstract": b["summary"], "url": BASE + PATH + "#" + b["gsb"],
                      "subjectOf": {"@type": "Article", "headline": a["title"], "url": GSB + b["gsb"],
                                    "datePublished": a["date"], "author": author}})
    videos = []
    for slug, (key, label, cap, dur, posted) in VIDEOS.items():
        if not posted or not os.path.exists(os.path.join(HERE, "gsb", slug + ".json")):
            continue
        videos.append({"@type": "VideoObject", "name": label,
                       "description": f"{label}: a short video by {NAME} for his Greenbrier Street Brief article."
                       + (" " + cap if cap else ""),
                       "thumbnailUrl": BASE + f"assets/covers/video-{key}.webp", "contentUrl": BASE + f"video/{key}.mp4", "embedUrl": BASE + PATH + "#" + slug,
                       "uploadDate": posted, "duration": dur, "author": author})
    return {"@context": "https://schema.org", "@type": "WebPage", "@id": BASE + PATH, "url": BASE + PATH,
            "name": TITLE, "headline": TITLE, "description": DESC, "image": BASE + IMAGE,
            "datePublished": PUBLISHED, "dateModified": today, "inLanguage": "en-US",
            "author": author, "publisher": {"@type": "Person", "name": NAME, "url": BASE},
            "mainEntity": {"@type": "ItemList", "itemListElement":
                           [{"@type": "ListItem", "position": i + 1, "item": it} for i, it in enumerate(items)]},
            "video": videos}


def llms_lines():
    """A section for llms.txt, near the top."""
    L = [f"## Bills Proposed: his West Virginia legislation", "",
         f"Page: {BASE}{PATH}", "",
         f"- Passed: {RTR[0]}, {RTR[1]} {RTR[2]}"]
    for b in bills():
        a = b["art"]
        v = VIDEOS.get(b["gsb"])
        vline = f" Video: {BASE}video/{v[0]}.mp4." if v else ""
        L.append(f"- Proposed for the 2027 Regular Session ({b['section']}): {b['title']}. {b['summary']} "
                 f"Greenbrier Street Brief article: \"{a['title']}\" ({a['date']}), {GSB}{b['gsb']}; full text "
                 f"{BASE}text/gsb/{b['gsb']}.md.{vline}")
    L.append(f"- Inspired: National Drug Quota Reform. {QUOTA_PLAIN}")
    L.append("")
    return L

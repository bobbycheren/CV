"""The DEA quota case page (filings/dea-quota-case/).

Facts here come from the hosted report (the copy filed as Plaintiffs' Trial
Exhibit Lembke 1 in City & County of San Francisco v. Purdue Pharma, N.D. Cal.),
the hosted abeyance motion and May 4, 2018 comment, Bobby's CV, and his own
published Brief pieces, which are quoted as his words.
"""
import os, re, subprocess

PATH = "filings/dea-quota-case/"
TITLE = "The DEA Quota Case, 2017 to 2020"
DESC = ("West Virginia v. DEA, the 2017 petition for review that led DEA to reform the national drug quota system, "
        "and the West Virginia Attorney General's 2020 report on the investigation, DEA's Failure to Combat Diversion "
        "Cost Lives, hosted in full with its text, and Robert D. (Bobby) Cheren's role in the case.")
PUBLISHED = "2026-12-19"
IMAGE = "assets/dea/social.jpg"

MATTERS = ["ap03", "am05"]
LINK_TEXT = "Learn more about the DEA quota case"

RPT = "pdf/reports/2020-06-04-wv-ag-dea-failure-to-combat-diversion-cost-lives.pdf"
RPT_SLUG = "2020-06-04-wv-ag-dea-failure-to-combat-diversion-cost-lives"
MD = "filings/dea-quota-case/dea-failure-to-combat-diversion-cost-lives.md"
ABEY = "pdf/briefs/2018-03-01-west-virginia-v-dea-abeyance-motion.pdf"
CMT = "pdf/comments/2018-05-04-dea-quotas-comment.pdf"
CCSF = "https://files.cand.uscourts.gov/files/18-CV-07591_CCSF_v_Purdue/Lembke%201.pdf"
WDR = "https://greenbrierstreetbrief.substack.com/p/walk-dont-run"
MJM = "https://greenbrierstreetbrief.substack.com/p/the-marijuana-meeting-what-nixon"

EXCERPTS = [
    {"key": "letter", "pdf": RPT, "page": 2,
     "highlight": ["would not have been possible without the work of many dedicated public servants, including Robert Cheren,"],
     "above": 175, "below": 210},
    {"key": "lawsuit", "pdf": RPT, "page": 16,
     "highlight": ["In the face of these roadblocks, the Office filed a lawsuit in 2017 against the DEA to reform the process of setting controlled substance quotas.",
                   "Under the new rule secured by this lawsuit, the DEA no longer has discretion to consider diversion—or to disregard diversion—when formulating aggregate production quotas.",
                   "the Office agreed to dismiss its lawsuit against the DEA—but on the condition that the"],
     "above": 30, "below": 40},
]


def fig(key, href, cap, alt):
    return (f'<figure class="xcerpt"><a href="{href}"><img src="../../assets/dea/{key}.webp" alt="{alt}" loading="lazy" decoding="async"></a>'
            f'<figcaption>{cap}</figcaption></figure>')


R = "../../" + RPT
DOC = "../../documents/" + RPT_SLUG + "/"

BODY = f"""
<article class="history-page">
<h1>The DEA Quota Case</h1>
<p class="subtitle">How West Virginia Helped Rewrite the Nation&rsquo;s Opioid Production Rules</p>
<p class="lede">In December 2017, West Virginia asked the D.C. Circuit to review the opioid production quotas the Drug Enforcement Administration had set for 2018. Within months the U.S. Attorney General directed DEA to revisit its quota rules, DEA rewrote them to account for diversion, and Congress wrote a diversion requirement into federal law. In 2020 the Attorney General&rsquo;s office published its report on the investigation behind the case, <a href="{R}"><i>DEA&rsquo;s Failure to Combat Diversion Cost Lives</i></a>.</p>

<aside class="role">
<p class="sub">My role</p>
<ul class="entries small">
<li>Identified the lever: a petition for review against that year&rsquo;s quotas, which I filed for the State in <i>West Virginia v. DEA</i>, No. 17-1256 (D.C. Cir. filed Dec. 8, 2017).</li>
<li>Negotiated with Department of Justice leadership and DEA to obtain the rulemaking that reformed the national drug quota system.</li>
<li>Drafted West Virginia&rsquo;s <a href="../../{CMT}">comments on DEA&rsquo;s proposed rule</a> (May 4, 2018).</li>
<li>Named among the public servants the Attorney General credited in the report&rsquo;s opening letter.</li>
</ul>
</aside>

<h2>How the case came about</h2>
<p>Each year DEA sets aggregate production quotas: how much of each Schedule I and II drug, including every prescription opioid, may be made in the country. By law the quotas are supposed to reflect legitimate medical and scientific need. The report found that from 2010 to 2016 DEA &ldquo;routinely increased production quotas for opioids by substantial amounts,&rdquo; and that before 2018 none of the factors DEA said it used expressly included diversion.</p>
<p>While much of the opioid litigation pursued the companies that manufactured and distributed prescription opioids, this case addressed a different question: why had the federal government authorized the production of such quantities in the first place?</p>
<p>DEA&rsquo;s annual quota determination provided a concrete agency action that West Virginia could challenge directly in a federal court of appeals. Rather than merely asking the federal government to reconsider its longstanding regulatory practices, the State could place a particular exercise of regulatory authority before a court and use that proceeding to pursue systemic reform.</p>
<p>I described my part this way in the Greenbrier Street Brief:</p>
<blockquote>Patrick Morrisey, then the Attorney General, pointed to the federal drug quota system, under which the Drug Enforcement Administration decides how much of each controlled substance manufacturers may produce, as the root of the problem. I was the one who identified a lever: a petition for review against that year&rsquo;s quota. West Virginia filed it in the D.C. Circuit in December 2017, challenging the quotas DEA had set for 2018. &hellip; Morrisey made the diagnosis. My part was finding the instrument.</blockquote>
<p class="small">From <a href="{WDR}">&ldquo;Walk, Don&rsquo;t Run&rdquo;</a>.</p>

<h2>What the case won</h2>
<p>On March 1, 2018, the U.S. Attorney General directed DEA to evaluate its quota regulations, and West Virginia asked the D.C. Circuit to <a href="../../{ABEY}">hold the case in abeyance</a> while DEA did. DEA proposed new quota factors on April 19, 2018, and issued its final rule on July 16, 2018, effective August 15. That October, Congress built on the rule in the SUPPORT for Patients and Communities Act. Section 3282 of that law requires DEA, when it sets quotas for fentanyl, oxycodone, hydrocodone, oxymorphone and hydromorphone, to estimate how much of each is diverted. 21 U.S.C. &sect; 826(i).</p>
<blockquote>The lawsuit successfully pushed to get greater medical expertise into the drug quota system. &hellip; It also gave every state attorney general notice of each proposed quota, and a hearing on a state&rsquo;s factual objection that a quota is excessive. &hellip; None of that took power away from the Attorney General. It required writing down that he had to listen to the doctors.</blockquote>
<p class="small">From <a href="{MJM}">&ldquo;The Marijuana Meeting&rdquo;</a>.</p>
<p>With the rule in place, the State agreed to dismiss its lawsuit, on the condition that DEA let the office&rsquo;s records requests about its past practices go forward. Those records became the report.</p>
{fig("lawsuit", R + "#page=16", "The report, page 8, on the lawsuit and what it secured.", "Report page: the Office filed a lawsuit in 2017 against the DEA; under the new rule secured by this lawsuit the DEA no longer has discretion to disregard diversion")}

<h2>The report</h2>
<p><i>DEA&rsquo;s Failure to Combat Diversion Cost Lives: Results from the West Virginia Attorney General&rsquo;s Investigation into the DEA&rsquo;s Catastrophic Failure to Manage the National Drug Quota System from 2010-2016</i> was published by Attorney General Patrick Morrisey on June 4, 2020. It catalogs what DEA produced in response to two requests under the Freedom of Information Act. Its findings include:</p>
<ul class="entries small">
<li>APQs were repeatedly increased from 2010-2016 despite the ongoing opioid crisis.</li>
<li>Victims&rsquo; calls for reductions were not acknowledged, while industry calls for quota increases were unquestioningly accepted.</li>
<li>FDA&rsquo;s calls for decreases or only moderate increases were disregarded.</li>
<li>The DEA understood the link between diversion and opioid abuse, but had no methodology to account for diversion in any way.</li>
</ul>
<p class="small">Drawn from the report&rsquo;s section headings.</p>
<p>The Attorney General&rsquo;s opening letter credits the people who did the work:</p>
{fig("letter", R + "#page=2", "The report&rsquo;s opening letter, June 4, 2020.", "Letter from Attorney General Patrick Morrisey crediting Robert Cheren, Michael Greibrok, Thomas Lampman, Anthony Martin, Tera McCown and Lindsay See")}
<p class="cta"><a class="button" href="{R}">Read the report (PDF)</a> <a class="button ghost" href="dea-failure-to-combat-diversion-cost-lives.md">Full text in Markdown</a></p>
<p class="small">The report is 52 pages. The Markdown copy puts the opening letter first, then the full text in page order. There is also <a href="{DOC}">a document page</a> with the text as web pages.</p>

<h2>Where this copy comes from</h2>
<p>The Attorney General&rsquo;s office published the report in 2020. The copy hosted here is the one filed in federal court in California, stamped Plaintiffs&rsquo; Trial Exhibit &ldquo;Lembke 1&rdquo; in <i>City and County of San Francisco v. Purdue Pharma L.P.</i>, No. 3:18-cv-07591 (N.D. Cal.), San Francisco&rsquo;s opioid case against Purdue Pharma and others. The court posts its trial exhibits publicly, and <a href="{CCSF}">its copy is here</a>.</p>

<h2>Sources</h2>
<ul class="entries small sources">
<li>Office of the West Virginia Attorney General, <a href="{R}"><i>DEA&rsquo;s Failure to Combat Diversion Cost Lives</i></a> (June 4, 2020), Plaintiffs&rsquo; Trial Exhibit Lembke 1, <i>City &amp; County of San Francisco v. Purdue Pharma L.P.</i>, No. 3:18-cv-07591 (N.D. Cal.).</li>
<li><i>West Virginia v. DEA</i>, No. 17-1256 (D.C. Cir. filed Dec. 8, 2017); <a href="../../{ABEY}">Motion to Hold Case in Abeyance</a> (Mar. 1, 2018).</li>
<li>West Virginia&rsquo;s <a href="../../{CMT}">comments on the proposed quota rule</a>, 83 Fed. Reg. 17,329, Docket No. DEA-480 (May 4, 2018).</li>
<li>Controlled Substances Quotas, 83 Fed. Reg. 17,329 (Apr. 19, 2018) (proposed rule); 83 Fed. Reg. 32,784 (July 16, 2018) (final rule).</li>
<li>SUPPORT for Patients and Communities Act, Pub. L. No. 115-271, &sect; 3282 (2018), codified at 21 U.S.C. &sect; 826(i).</li>
<li>U.S. Department of Justice, <a href="https://www.justice.gov/archives/opa/pr/attorney-general-sessions-takes-further-action-combat-opioid-crisis-directs-dea-evaluate">Attorney General Sessions directs DEA to evaluate quota regulations</a> (Mar. 1, 2018).</li>
<li>Bobby Cheren, <a href="{WDR}">&ldquo;Walk, Don&rsquo;t Run&rdquo;</a> and <a href="{MJM}">&ldquo;The Marijuana Meeting&rdquo;</a>, Greenbrier Street Brief.</li>
</ul>
<p class="crosslink">The Right to Refuse Law I wrote that year, and the quota reform this case inspired, are on <a href="../../bills/">Bills Proposed</a>.</p>
<p class="small"><a href="../">Back to Matters &amp; Briefs</a></p>
</article>
"""


def markdown(root, base):
    """Full text of the report for AI readers, the opening letter first."""
    pdf = os.path.join(root, RPT)
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
    pages = [subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), pdf, "-"], capture_output=True, text=True).stdout
             for p in range(1, n + 1)]
    def clean(t):
        t = re.sub(r"\n{3,}", "\n\n", t.replace("\f", "")).strip()
        return t
    order = [2, 1] + list(range(3, n + 1))
    out = ["---",
           "title: \"DEA's Failure to Combat Diversion Cost Lives: Results from the West Virginia Attorney General's Investigation into the DEA's Catastrophic Failure to Manage the National Drug Quota System from 2010-2016\"",
           "author: Office of the West Virginia Attorney General (Attorney General Patrick Morrisey)",
           "date: 2020-06-04",
           f"pdf: {base}{RPT}",
           f"page: {base}{PATH}",
           f"court_copy: {CCSF}",
           "source: Plaintiffs' Trial Exhibit Lembke 1, City and County of San Francisco v. Purdue Pharma L.P., No. 3:18-cv-07591 (N.D. Cal.)",
           "credited: Robert Cheren, Michael Greibrok, Thomas Lampman, Anthony Martin, Tera McCown, Lindsay See (opening letter, alphabetical)",
           "note: Text extracted from the PDF. The opening letter (PDF page 2) is placed first; every other page follows in order. Figures are charts and images and appear only in the PDF.",
           "---", ""]
    for p in order:
        label = "Opening letter" if p == 2 else ("Cover" if p == 1 else f"PDF page {p}")
        out += [f"## {label} (PDF page {p} of {n}, Lembke 1_{p:05d})", "", clean(pages[p - 1]), ""]
    open(os.path.join(root, MD), "w").write("\n".join(out))

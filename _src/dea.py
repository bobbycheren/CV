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
CFR = "pdf/regulations/2025-04-01-21-cfr-part-1303-quotas.pdf"
USC = "pdf/statutes/2021-21-usc-826-production-quotas.pdf"
RULE = "pdf/regulations/2018-07-16-dea-controlled-substances-quotas-final-rule.pdf"
OIG = "pdf/reports/2019-09-doj-oig-review-dea-opioid-diversion.pdf"
MEMO = "pdf/memos/2018-03-01-attorney-general-memo-aggregate-production-quota.pdf"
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
    # 21 C.F.R. Part 1303 (2025 edition). Two-column pages: each excerpt stacks column pieces in
    # reading order. Highlights fall only on text the July 16, 2018 final rule (83 Fed. Reg. 32,784) added.
    {"key": "cfr-1303-11b", "pdf": CFR, "page": 4, "dpi": 200,
     "highlight": ["(5) The extent of any diversion of the controlled substance in the class;",
                   "(6) Relevant information obtained from the Department of Health and Human Services, including from the Food and Drug Administration, the Centers for Disease Control and Pre- vention, and the Centers for Medicare and Medicaid Services, and relevant in- formation obtained from the states;"],
     "pieces": [(128, 155, 306, 411)]},
    {"key": "cfr-1303-11c", "pdf": CFR, "page": 4, "dpi": 200,
     "highlight": ["and trans- mitted to each state attorney general.",
                   "except that the Administrator shall hold a hearing if he determines it is necessary to resolve an issue of ma- terial fact raised by a state objecting to the proposed quantity for the class as excessive for legitimate United States’ needs.",
                   "and transmitted to each state attorney general.",
                   "83 FR 32789, July 16, 2018;"],
     "pieces": [(128, 555, 306, 709), (308, 174, 486, 488), (308, 650, 486, 696)]},
    {"key": "cfr-1303-13", "pdf": CFR, "page": 5, "dpi": 200,
     "highlight": ["and changes in the extent of any diversion in the class;",
                   "basic class and transmitted to each state attorney general.",
                   "except that the Administrator shall hold a hearing if he determines it is necessary to resolve an issue of mate- rial fact raised by a state objecting to the proposed adjusted quota as exces- sive for legitimate United States’ needs.",
                   "#2 and transmitted to each state attorney general.",
                   "83 FR 32790, July 16, 2018"],
     "pieces": [(128, 191, 306, 379), (308, 210, 486, 472), (308, 640, 486, 710)]},
    {"key": "cfr-1303-22d", "pdf": CFR, "page": 9, "dpi": 200,
     "highlight": ["(d) The Administrator may require additional information from an appli- cant which, in the Administrator’s judgment, may be helpful in detecting or preventing diversion, including cus- tomer identities and amounts of the controlled substance sold to each cus- tomer.",
                   "83 FR 32790, July 16, 2018;"],
     "pieces": [(308, 370, 486, 513)]},
    {"key": "cfr-1303-23", "pdf": CFR, "page": 10, "dpi": 200,
     "highlight": ["the ex- tent of any diversion of the controlled substance,",
                   "any risk of di- version of the controlled substance,",
                   "83 FR 32790, July 16, 2018;"],
     "pieces": [(128, 174, 306, 288), (128, 422, 306, 572), (128, 674, 306, 710)]},
    {"key": "cfr-1303-32", "pdf": CFR, "page": 12, "dpi": 200,
     "highlight": ["and shall, if determined by the Administrator to be necessary under § 1303.11(c) or 1303.13(c) based on objection by a state,",
                   "83 FR 32790, July 16, 2018]"],
     "pieces": [(128, 429, 306, 539), (308, 174, 486, 216)]},
    # 21 U.S.C. 826 (2021 edition): subsection (i)(1), added by SUPPORT Act § 3282(a)(4).
    {"key": "usc-826i", "pdf": USC, "page": 2, "dpi": 200,
     "highlight": ["the Attorney General shall estimate the amount of diversion of the covered con- trolled substance that occurs in the United States.",
                   "(i) shall consider information the Attorney General, in consultation with the Secretary of Health and Human Services, determines reli- able on rates of overdose deaths and abuse and overall public health impact related to the covered controlled substance in the United States;",
                   "(C) After estimating the amount of diversion of a covered controlled substance, the Attorney General shall make appropriate quota reduc- tions, as determined by the Attorney General, from the quota the Attorney General would have otherwise established had such diversion not been considered.",
                   "Pub. L. 115–271, title III, § 3282(a), Oct. 24, 2018, 132 Stat. 3954.)",
                   "Subsec. (i). Pub. L. 115–271, § 3282(a)(4), added subsec. (i)."],
     "pieces": [(86, 384, 306, 671), (306, 484, 525, 691)]},
    # The final rule, 83 Fed. Reg. at 32,788: the one place DEA names West Virginia's comments.
    {"key": "rule-west-virginia", "pdf": RULE, "page": 5, "dpi": 200,
     "highlight": ["Two states commented on this issue and both applauded the DEA for taking action. West Virginia stated that obtaining additional information would be helpful because some of the legitimate demand may be double counted by way of multiple applicants relying on the same amounts of legitimate demand from the same customers. West Virginia’s view was that the additional information will allow the DEA to prevent excess quota levels."],
     "pieces": [(40, 30, 214, 48), (40, 237.5, 214, 495)]},
    # DOJ OIG Report 19-05, page 43 (PDF page 48), with its footnote 118.
    {"key": "oig-support-act", "pdf": OIG, "page": 48, "dpi": 160,
     "highlight": ["For example, the SUPPORT Act codifies the new quota regulation regarding the factors that the DEA Administrator can consider when determining the Aggregate Production Quota (APQ)."],
     "pieces": [(66, 66, 546, 222), (66, 506, 546, 637)]},
    # The Attorney General's March 1, 2018 memorandum (scanned; text layer added by OCR).
    {"key": "memo-directive", "pdf": MEMO, "page": 1, "dpi": 130,
     "highlight": ["Accordingly, I direct the DEA to evaluate and to consider whether or not to amend its regulations governing the aggregate production quota where appropriate as expeditiously as practicable, including through a potential interim final rule."],
     "pieces": [(40, 40, 560, 258), (40, 578, 560, 690)]},
    {"key": "memo-urgency", "pdf": MEMO, "page": 2, "dpi": 130,
     "highlight": ["Time is of the essence. Given the urgency of this crisis, with an estimated 175 Americans dying per day, we need DEA to act quickly to determine if changes are needed in the quotas."],
     "pieces": [(40, 62, 560, 138)]},
]


def slug(path):
    return os.path.splitext(os.path.basename(path))[0]


def fig(key, href, cap, alt, cls=""):
    return (f'<figure class="xcerpt{(" " + cls) if cls else ""}"><a href="{href}"><img src="../../assets/dea/{key}.webp" alt="{alt}" loading="lazy" decoding="async"></a>'
            f'<figcaption>{cap}</figcaption></figure>')


R = "../../" + RPT
DOC = "../../documents/" + RPT_SLUG + "/"

BODY = f"""
<article class="history-page">
<h1>The DEA Quota Case</h1>
<p class="subtitle">How West Virginia Helped Rewrite the Nation&rsquo;s Opioid Production Rules</p>
<p class="lede">In December 2017, West Virginia asked the D.C. Circuit to review the opioid production quotas the Drug Enforcement Administration had set for 2018. Within months the U.S. Attorney General directed DEA to revisit its quota rules, DEA rewrote them to account for diversion, and Congress wrote a diversion requirement into federal law. In 2020 the Attorney General&rsquo;s office published its report on the investigation behind the case, <a href="{R}"><i>DEA&rsquo;s Failure to Combat Diversion Cost Lives</i></a>.</p>

<section class="timeline" aria-label="Timeline">
<h2>Timeline</h2>
<ol>
<li><span class="when">December 8, 2017</span><span class="what"><a href="../#ap03">West Virginia files its petition for review.</a></span><span class="more">Challenges DEA&rsquo;s 2018 controlled substance quotas in the D.C. Circuit.</span></li>
<li><span class="when">March 1, 2018</span><span class="what"><a href="../../{MEMO}">U.S. Attorney General intervenes.</a></span><span class="more">Sessions directs DEA to reconsider its quota regulations. West Virginia <a href="../../{ABEY}">seeks abeyance</a>.</span></li>
<li><span class="when">April 19, 2018</span><span class="what"><a href="https://www.federalregister.gov/documents/2018/04/19/2018-08111/controlled-substances-quotas">DEA publishes its proposed rule.</a></span></li>
<li><span class="when">May 4, 2018</span><span class="what"><a href="../../{CMT}">West Virginia submits comments drafted by Cheren.</a></span></li>
<li><span class="when">July 16, 2018</span><span class="what"><a href="../../{RULE}">DEA publishes its final rule.</a></span><span class="more">Effective August 15.</span></li>
<li><span class="when">October 24, 2018</span><span class="what"><a href="../../{USC}">Congress enacts statutory opioid quota reforms.</a></span></li>
<li><span class="when">October 1, 2019</span><span class="what"><a href="../../{OIG}">DOJ Inspector General releases independent findings.</a></span></li>
<li><span class="when">June 4, 2020</span><span class="what"><a href="{R}">West Virginia publishes its investigative report.</a></span></li>
</ol>
</section>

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
<p>On March 1, 2018, the U.S. Attorney General <a href="../../{MEMO}">directed DEA</a> to evaluate its quota regulations, and West Virginia asked the D.C. Circuit to <a href="../../{ABEY}">hold the case in abeyance</a> while DEA did. DEA proposed new quota factors on April 19, 2018, and issued its final rule on July 16, 2018, effective August 15. That October, Congress built on the rule in the SUPPORT for Patients and Communities Act. Section 3282 of that law requires DEA, when it sets quotas for fentanyl, oxycodone, hydrocodone, oxymorphone and hydromorphone, to estimate how much of each is diverted. 21 U.S.C. &sect; 826(i).</p>
{fig("memo-directive", "../../" + MEMO, "Memorandum from the Attorney General to the Acting Administrator of DEA, <i>Aggregate Production Quota</i> (Mar. 1, 2018), page 1.", "Attorney General memorandum of March 1, 2018: I direct the DEA to evaluate and to consider whether or not to amend its regulations governing the aggregate production quota")}
{fig("memo-urgency", "../../" + MEMO + "#page=2", "The same memorandum, page 2.", "Memorandum page 2: Time is of the essence; we need DEA to act quickly to determine if changes are needed in the quotas")}
<p class="cta"><a class="button ghost" href="../../{MEMO}">The memorandum (PDF)</a> <a class="button ghost" href="../../text/{slug(MEMO)}.md">Markdown</a></p>
<blockquote>The lawsuit successfully pushed to get greater medical expertise into the drug quota system. &hellip; It also gave every state attorney general notice of each proposed quota, and a hearing on a state&rsquo;s factual objection that a quota is excessive. &hellip; None of that took power away from the Attorney General. It required writing down that he had to listen to the doctors.</blockquote>
<p class="small">From <a href="{MJM}">&ldquo;The Marijuana Meeting&rdquo;</a>.</p>
<p>With the rule in place, the State agreed to dismiss its lawsuit, on the condition that DEA let the office&rsquo;s records requests about its past practices go forward. Those records became the report.</p>
{fig("lawsuit", R + "#page=16", "The report, page 8, on the lawsuit and what it secured.", "Report page: the Office filed a lawsuit in 2017 against the DEA; under the new rule secured by this lawsuit the DEA no longer has discretion to disregard diversion")}

<h2>What the rule changed</h2>
<p>DEA&rsquo;s <a href="../../{RULE}">final rule</a>, published July 16, 2018, adopted its April proposal &ldquo;as proposed without changes.&rdquo; West Virginia&rsquo;s <a href="../../{CMT}">comments</a> had urged DEA to finalize each of the main reforms: the diversion factors, the information from federal health agencies and the States, notice to every state attorney general, a hearing on a State&rsquo;s objection that a quota is excessive, and the authority to ask quota applicants about their customers. The text the rule added to DEA&rsquo;s quota regulations, 21 C.F.R. Part 1303, is highlighted in <a href="#regulation-and-statute">page images at the end of this page</a>.</p>
<p>The rule&rsquo;s discussion of the 1,561 comments it received names West Virginia&rsquo;s once, on the customer information DEA may now require:</p>
{fig("rule-west-virginia", "../../" + RULE + "#page=5", "<i>Controlled Substances Quotas</i>, 83 Fed. Reg. 32,784, 32,788 (July 16, 2018).", "Federal Register page 32788: West Virginia stated that obtaining additional information would be helpful because legitimate demand may be double counted", "narrow")}
<p class="cta"><a class="button ghost" href="../../{RULE}">Final rule (PDF)</a> <a class="button ghost" href="../../text/{slug(RULE)}.md">Markdown</a></p>

<h2>What Congress wrote into law</h2>
<p>That October, Section 3282 of the SUPPORT for Patients and Communities Act added subsection (i) to 21 U.S.C. &sect; 826. For fentanyl, oxycodone, hydrocodone, oxymorphone and hydromorphone, DEA must now estimate how much is diverted, consider what the Department of Health and Human Services finds reliable on overdose deaths and abuse, and reduce the quota to account for it. The highlighted statute is <a href="#regulation-and-statute">at the end of this page</a>.</p>
<p>The Justice Department&rsquo;s Inspector General drew the connection to the rule in a review of DEA&rsquo;s efforts against opioid diversion released October 1, 2019:</p>
<blockquote>For example, the SUPPORT Act codifies the new quota regulation regarding the factors that the DEA Administrator can consider when determining the Aggregate Production Quota (APQ).</blockquote>
{fig("oig-support-act", "../../" + OIG + "#page=48", "U.S. Department of Justice, Office of the Inspector General, <i>Review of the Drug Enforcement Administration&rsquo;s Regulatory and Enforcement Efforts to Control the Diversion of Opioids</i>, Report 19-05 (Sept. 2019, revised; released Oct. 1, 2019), page 43 and note 118.", "Inspector General report page 43: the SUPPORT Act codifies the new quota regulation regarding the factors the DEA Administrator can consider")}
<p class="cta"><a class="button ghost" href="../../{OIG}">Inspector General report (PDF)</a> <a class="button ghost" href="../../text/{slug(OIG)}.md">Markdown</a></p>

<h2>Contemporary coverage</h2>
<ul class="entries small">
<li>West Virginia MetroNews, <a href="https://wvmetronews.com/2018/03/01/morrisey-announces-lawsuit-against-dea-asks-motion-to-be-put-on-hold/">&ldquo;Morrisey announces lawsuit against DEA, asks motion to be put on hold&rdquo;</a> (Mar. 1, 2018).</li>
<li>Associated Press, <a href="https://wvpublic.org/story/wvpb-news/morrisey-says-directive-follows-his-suit-against-the-dea/">&ldquo;Morrisey Says Directive Follows his Suit Against the DEA&rdquo;</a> (Mar. 2, 2018), as published by West Virginia Public Broadcasting.</li>
<li>The Washington Post, <a href="https://www.bangordailynews.com/2018/04/18/news/sessions-proposes-plan-to-limit-amount-of-opioids-manufacturers-can-produce/">&ldquo;Sessions proposes plan to limit amount of opioids manufacturers can produce&rdquo;</a> (Apr. 18, 2018), as republished by the Bangor Daily News.</li>
</ul>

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

<h2 id="regulation-and-statute">The regulation and the statute</h2>
<p>The text the July 16, 2018 rule added to 21 C.F.R. Part 1303, highlighted in the current edition of the Code of Federal Regulations. Tap an image to open the full PDF.</p>
{fig("cfr-1303-11b", "../../" + CFR + "#page=4", "&sect; 1303.11(b)(5) and (6): diversion, and information from federal health agencies and the States, among the factors for setting each year&rsquo;s aggregate production quota.", "21 CFR 1303.11(b), with factors (5), the extent of any diversion, and (6), information from HHS, FDA, CDC, CMS and the states, highlighted", "narrow")}
{fig("cfr-1303-11c", "../../" + CFR + "#page=4", "&sect; 1303.11(c): notice to every state attorney general, and a hearing on a State&rsquo;s objection. The source note shows the 2018 rule, 83 FR 32789.", "21 CFR 1303.11(c), with transmission to each state attorney general and the hearing on a state's objection highlighted", "narrow")}
{fig("cfr-1303-13", "../../" + CFR + "#page=5", "&sect; 1303.13: the same changes for mid-year adjustments to a quota.", "21 CFR 1303.13(b)(1) and (c), with changes in the extent of diversion, transmission to state attorneys general and the hearing on a state's objection highlighted", "narrow")}
{fig("cfr-1303-22d", "../../" + CFR + "#page=9", "&sect; 1303.22(d): customer information from manufacturers applying for quota. The rule added the same sentence to the procurement quota rules, now &sect; 1303.15(b).", "21 CFR 1303.22(d), allowing DEA to require customer identities and amounts sold to each customer, highlighted", "narrow")}
{fig("cfr-1303-23", "../../" + CFR + "#page=10", "&sect; 1303.23: diversion as a factor in each manufacturer&rsquo;s individual quota.", "21 CFR 1303.23, with the extent of any diversion and any risk of diversion highlighted", "narrow")}
{fig("cfr-1303-32", "../../" + CFR + "#page=12", "&sect; 1303.32(a): the hearing on a State&rsquo;s objection, in the rules on hearings.", "21 CFR 1303.32(a), with the hearing required on objection by a state highlighted", "narrow")}
<p class="small">Two later additions to Part 1303 are not highlighted: &sect; 1303.05, which carries out the diversion requirement Congress added in the SUPPORT Act, and &sect; 1303.11(d). Both date from 2023, 88 Fed. Reg. 60,139.</p>
<p>Subsection (i) of 21 U.S.C. &sect; 826, added by the SUPPORT Act:</p>
{fig("usc-826i", "../../" + USC + "#page=2", "21 U.S.C. &sect; 826(i)(1) (2021 edition). The credits and the amendment note show that subsection (i) came from Pub. L. 115-271, &sect; 3282(a)(4).", "21 U.S.C. 826(i)(1), with the duty to estimate diversion, the consultation with HHS and the quota reductions highlighted, and the amendment note crediting Pub. L. 115-271", "narrow")}
<p class="cta"><a class="button ghost" href="../../{CFR}">21 C.F.R. Part 1303 (PDF)</a> <a class="button ghost" href="../../text/{slug(CFR)}.md">Markdown</a> <a class="button ghost" href="../../{USC}">21 U.S.C. &sect; 826 (PDF)</a> <a class="button ghost" href="../../text/{slug(USC)}.md">Markdown</a></p>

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

"""The Colstrip coal case page (filings/colstrip-case/).

Facts come from the public record on the Montana DEQ site: the May 22, 2019
Board of Environmental Review meeting transcript and hearing transcript (page
and line numbers cited inline), and DEQ's September 2020 rescission order with
the settlement agreement attached; from POWER magazine (Jan. 30, 2019),
Yellowstone Public Radio (Dec. 5, 2019) and the Daily Montanan (May 10, 2021);
from Bobby's CV (his role and depositions); and from his own published Brief
piece "Unstack the Deck," quoted as his words. He worked the whole case.
"""

PATH = "filings/colstrip-case/"
TITLE = "The Colstrip Coal Case, 2019 to 2020"
DESC = ("A history of Westmoreland's challenge to Talen Montana's 2019 plan to bring out-of-state coal to the Colstrip "
        "power plant, before the Montana Board of Environmental Review and in state court, which ended in 2020 with the "
        "State rescinding the plan, and Robert D. (Bobby) Cheren's role from the first filing to the settlement.")
PUBLISHED = "2026-12-19"
IMAGE = "assets/colstrip/social.jpg"

MATTERS = ["tr01", "tr02"]
LINK_TEXT = "Learn more about the Colstrip coal case"
EXCERPTS = []

HT = "https://deq.mt.gov/Files/DEQAdmin/BER/Documents/Transcripts/2019/052219colstrip.PDF"
MT = "https://deq.mt.gov/Files/DEQAdmin/BER/Documents/Transcripts/2019/052219ber.PDF"
RO = "https://deq.mt.gov/files/Public/EA/Documents/mfs/Colstrip/2020-09-09_TalenRescissionOrder.pdf"
POWER = "https://www.powermag.com/colstrip-power-plant-threatened-by-westmoreland-bankruptcy/"
NWE = "https://prnewswire.com/news-releases/northwestern-energy-has-new-coal-supply-agreement-for-colstrip-300970234.html"
SCOTUS = "https://www.supremecourt.gov/DocketPDF/24/24A179/322661/20240816152128107_Appendix%20H%20Westmoreland%20-%20Appendix%20For%20SCOTUS%20Stay%20Application%20-%20MATS%20Rule.pdf"
YPR = "https://www.ypradio.org/environment-science/2019-12-05/rosebud-mine-renews-colstrip-contract-on-units-3-and-4"
DM = "https://dailymontanan.com/2021/05/10/rosebud-mine-owner-union-ask-for-veto-on-colstrip-fuel-source-bill/"
UTD = "https://greenbrierstreetbrief.substack.com/p/unstack-the-deck"

BODY = f"""
<article class="history-page">
<h1>The Colstrip Coal Case</h1>
<p class="subtitle">Defending a Montana coal mine through environmental and administrative law, 2019&ndash;2020</p>
<p class="lede">Units 3 and 4 of the Colstrip power plant in Montana were built to burn coal from the Rosebud Mine, across the road. In 2019 the plant&rsquo;s operator, Talen Montana, got the State&rsquo;s permission to bring in coal from Wyoming instead. For Westmoreland, which owned the mine, I challenged that permission under the same state law that had authorized the plant&rsquo;s construction. In September 2020 the State rescinded it and restored the plant&rsquo;s certificate to what it had been.</p>

<aside class="role">
<p class="sub">My role</p>
<ul class="entries small">
<li>Helped lead Westmoreland&rsquo;s challenge at BakerHostetler, from the first filings in 2019 through the settlement in 2020.</li>
<li>Challenged the certificate amendment in a contested case before the Montana Board of Environmental Review, and challenged the Department of Environmental Quality&rsquo;s compliance with the Montana Environmental Policy Act in state court in Rosebud County.</li>
<li>Argued Westmoreland&rsquo;s emergency motion before the Board&rsquo;s hearing examiner (May 22, 2019).</li>
<li>Deposed Eric Petritz of Talen Montana, David E.B. Strohm II of Trinity Consultants, Dr. Lisa Kirk of Enviromin and David Klemp, chief of DEQ&rsquo;s Air Quality Bureau (August 2020).</li>
</ul>
</aside>

<h2>A plant built beside its mine</h2>
<p>Colstrip sits about 100 miles east of Billings. Its four units together could generate 2,094 megawatts, and they burned coal from the Rosebud Mine, a 25,000-acre operation next to the plant that supplied nearly all of it. Units 3 and 4 operate under a certificate of environmental compatibility and public need first issued in 1976 under Montana&rsquo;s Major Facility Siting Act.</p>
<p>Our case rested on that certificate. In my words at the May 2019 hearing, the Act &ldquo;forbids amending away the environmental protection that&rsquo;s required by a certificate,&rdquo; and &ldquo;there is a legal requirement under the Major Facility Siting Act to minimize environmental impact by only burning the mine mouth coal.&rdquo; Findings the State made in 1979 had addressed the difference between a plant beside its mine and one that has its coal hauled in. (Hearing Tr. 10&ndash;11, 17&ndash;18.)</p>

<h2>What the mine meant</h2>
<p>The Rosebud Mine is a 25,000-acre surface mine complex, and Units 3 and 4 are its customer. After Units 1 and 2 shut down at the end of 2019, the mine&rsquo;s sales to Units 3 and 4 have typically run &ldquo;around 6.5 &ndash; 7.0 million tons per year,&rdquo; roughly the seven million tons a year Talen proposed to bring in from Wyoming. In a June 2024 declaration that Westmoreland later filed with its stay papers in the Supreme Court, the company&rsquo;s general counsel said that closing the mine would mean &ldquo;the loss of 337 jobs at the mine,&rdquo; about 28 more indirect jobs, and &ldquo;lost payroll of over $32,377,587.19 annually, not including benefits.&rdquo;</p>
<p class="small">Sources: <a href="{NWE}">NorthWestern Energy, Dec. 5, 2019</a> (acreage); <a href="{SCOTUS}">Declaration of Jeremy D. Cottrell, June 26, 2024</a>, Supreme Court No. 24A179 (tons, jobs and payroll, as of 2024).</p>

<h2>Bankruptcy, and a new coal plan</h2>
<p>Westmoreland Coal Company filed for Chapter 11 bankruptcy on October 9, 2018. Its plan would have ended the contracts that supplied Colstrip, and the plant&rsquo;s co-owners told the bankruptcy court that the Rosebud Mine was the plant&rsquo;s only practical source of coal. Talen objected to the plan in January 2019.</p>
<p>That spring Talen went to the State. On March 13, 2019, DEQ approved changes to Talen&rsquo;s air permit that allowed a new facility to unload coal from mines other than Rosebud. On May 3 and May 10, 2019, DEQ approved matching amendments to the plant&rsquo;s certificate. At the hearing that followed, I described what Talen wanted to do: &ldquo;substitute seven million tons a year of Montana coal from across the street in Colstrip with coal from 300 miles away in Wyoming.&rdquo; (Hearing Tr. 11.)</p>

<h2>The case</h2>
<p>Westmoreland fought on two fronts. Before the Board of Environmental Review, we filed a 27-page notice of contested case challenging the certificate amendments, Case No. 2019-04 MFSA. In the Sixteenth Judicial District Court in Rosebud County, Westmoreland sued DEQ for failing to comply with the Montana Environmental Policy Act when it approved them, No. DV-2019-32.</p>
<p>I wrote about the case later, in the Greenbrier Street Brief:</p>
<blockquote>For Westmoreland, which owned the mine across the road from the Colstrip power plant in Montana, I used the state law that had authorized the plant&rsquo;s construction to challenge Talen Energy&rsquo;s attempt to switch the plant to coal from Wyoming. We were fighting for Montana jobs.</blockquote>
<p class="small">From <a href="{UTD}">&ldquo;Unstack the Deck&rdquo;</a> (Oct. 31, 2026).</p>

<h2>May 22, 2019</h2>
<p>The Board took up the case at a meeting in Helena on May 22, 2019, five days after receiving it. It voted unanimously to assign the whole case to its hearing examiner, Sarah Clerget, and Talen said it would intervene. I asked how soon the Board could hear our emergency motion, because &ldquo;this is a situation where we might have to seek relief from a Court in an expedited fashion.&rdquo; (Meeting Tr. 7&ndash;11.)</p>
<p>The hearing examiner heard the motion that afternoon. A Board rule, ARM 17.20.1803, gave Westmoreland 15 days to submit all of its evidence and testimony, in a complex case that would turn on expert testimony. We asked for relief from that deadline. Ed Hayes of DEQ argued that the rule applied by its plain terms. I argued that the rule was meant for small, technical amendments, that it could not override the statute&rsquo;s promise of a contested case, and that the deadline was a claim-processing rule rather than a limit on the Board&rsquo;s jurisdiction. (Hearing Tr. 12&ndash;22, 29&ndash;30, 38&ndash;50.)</p>
<blockquote>We want regular order. We want the opportunity to develop and present our evidence on all of the environmental impacts that haven&rsquo;t been considered here.</blockquote>
<p class="small">Hearing Tr. 14.</p>
<p>I reminded the hearing examiner who had the most at stake: &ldquo;these workers have the stakes of whether they&rsquo;re going to keep their jobs.&rdquo; (Hearing Tr. 53.) At the close, the hearing examiner said her inclination was that the rule conflicted with the statute and that the statute would control, and she took the motion under advisement. (Hearing Tr. 55&ndash;64.)</p>

<h2>The settlement</h2>
<p>The case went on for more than a year. In December 2019, while it was pending, the Rosebud Mine signed a new six-year coal contract with five of the co-owners of Units 3 and 4; Talen did not sign it. In August 2020, I deposed four witnesses: Eric Petritz, Talen Montana&rsquo;s senior technical services manager; David E.B. Strohm II, a managing consultant at Trinity Consultants; Dr. Lisa Kirk, principal geochemist and president of Enviromin; and David Klemp, chief of DEQ&rsquo;s Air Quality Bureau.</p>
<p>Westmoreland, Talen and DEQ signed a settlement on August 31, 2020. DEQ&rsquo;s order, effective September 8, 2020, rescinded the 2019 certificate amendments and removed the out-of-state coal provisions from the air permit. In its words, &ldquo;Talen&rsquo;s Certificate issued under the MFSA is hereby RESTORED to the status quo ante.&rdquo; The order noted that Talen had used only Rosebud coal and had not begun building the unloading facility. Under the settlement, Units 3 and 4 would not burn coal that had not been authorized before the amendment, and Westmoreland dismissed both cases.</p>
<blockquote>When we learned we had stopped the switch, saved the mine, saved the jobs in that town and won for our clients, using an environmental law to do it, it was one of the indescribable feelings of my career.</blockquote>
<p class="small">From <a href="{UTD}">&ldquo;Unstack the Deck&rdquo;</a> (Oct. 31, 2026).</p>

<h2>Sources</h2>
<ul class="entries small sources">
<li><a href="{MT}">Transcript of Proceedings, Board of Environmental Review meeting</a> (Helena, May 22, 2019).</li>
<li><a href="{HT}">Transcript of Proceedings, In the Matter of the Major Facility Siting Act Certificate for Colstrip Units 3 and 4</a>, Board of Environmental Review (May 22, 2019).</li>
<li><a href="{RO}">Montana Department of Environmental Quality, Order rescinding the 2019 MFSA amendments, with Settlement Agreement</a>, BER Case No. 2019-04 MFSA; Cause No. DV-2019-32 (effective Sept. 8, 2020).</li>
<li>Aaron Larson, <a href="{POWER}">&ldquo;Colstrip Power Plant Threatened by Westmoreland Bankruptcy,&rdquo;</a> POWER (Jan. 30, 2019).</li>
<li><a href="{NWE}">&ldquo;NorthWestern Energy Has New Coal Supply Agreement for Colstrip,&rdquo;</a> press release (Dec. 5, 2019).</li>
<li><a href="{YPR}">&ldquo;Rosebud Mine Renews Colstrip Contract on Units 3 and 4,&rdquo;</a> Yellowstone Public Radio (Dec. 5, 2019).</li>
<li>Arren Kimbel-Sannit, <a href="{DM}">&ldquo;Rosebud mine owner, union ask for veto on Colstrip fuel source bill,&rdquo;</a> Daily Montanan (May 10, 2021).</li>
<li><a href="{SCOTUS}">Declaration of Jeremy D. Cottrell</a> (June 26, 2024), first filed with Westmoreland&rsquo;s stay motion in <i>Westmoreland Mining Holdings LLC v. EPA</i>, No. 24-1194 (D.C. Cir.), and reproduced as Appendix H to the stay application in Supreme Court No. 24A179.</li>
<li>Robert D. Cheren, <a href="{UTD}">&ldquo;Unstack the Deck,&rdquo;</a> Greenbrier Street Brief (Oct. 31, 2026).</li>
</ul>
<p class="crosslink">My other litigation histories are <a href="../oxford-mining-case/">The Oxford Mining Case</a>, <a href="../section-321-jobs-case/">The Section 321 Jobs Case</a> and <a href="../clean-power-plan/">The Clean Power Plan Litigation</a>.</p>
<p class="small"><a href="../">Back to Matters &amp; Briefs</a></p>
</article>
"""

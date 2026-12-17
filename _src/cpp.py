"""The Clean Power Plan litigation history page (filings/clean-power-plan/).

Every date, docket number, count and name here was checked against a filing
the site hosts, the Supreme Court's docket or opinion, or a source named in the
Sources list. Excerpt pictures are rendered by excerpts.py from PDFs the site
already hosts; highlights land only on words in each PDF's own text layer.
"""

PATH = "filings/clean-power-plan/"
TITLE = "The Clean Power Plan Litigation, 2014 to 2022"
DESC = ("A history of the litigation over EPA's Clean Power Plan, from the 2014 petition for an extraordinary writ "
        "through West Virginia v. EPA (2022), with page images of the key briefs and orders and Robert D. (Bobby) "
        "Cheren's role at each stage.")

# Entries on Matters and Briefs that get the "Learn more" link.
PUBLISHED = "2026-12-16"
IMAGE = "assets/cpp/social.jpg"

MATTERS = ["sc1", "sc2", "ap02", "ap04", "ap11"]
LINK_TEXT = "Learn more about the Clean Power Plan litigation"

EXCERPTS = [
    {"key": "writ-cover", "pdf": "pdf/briefs/2014-06-18-in-re-murray-energy-extraordinary-writ.pdf", "page": 1,
     "highlight": ["PETITION FOR EXTRAORDINARY WRIT", "Robert D. Cheren"], "crop": "full"},
    {"key": "writ-prohibition", "pdf": "pdf/briefs/2014-06-18-in-re-murray-energy-extraordinary-writ.pdf", "page": 12,
     "highlight": ["The Clean Air Act expressly prohibits EPA from", "mandating state-by-state standards for existing sources that are already subject", "to national standards:"], "above": 40, "below": 90},
    {"key": "kavanaugh-opinion", "pdf": "pdf/briefs/2015-07-24-in-re-murray-energy-rehearing-petition.pdf", "page": 28,
     "highlight": ["Petitioners are champing at", "the bit to challenge EPA’s anticipated rule restricting carbon", "dioxide emissions from existing power plants.", "We do not have authority to", "review proposed agency rules."],
     "above": 110, "below": 40},
    {"key": "rehearing-cover", "pdf": "pdf/briefs/2015-07-24-in-re-murray-energy-rehearing-petition.pdf", "page": 1,
     "highlight": ["Laurence H. Tribe", "Robert D. Cheren"], "crop": "full"},
    {"key": "stay-application-cover", "pdf": "pdf/briefs/2016-01-murray-energy-v-epa-stay-application.pdf", "page": 1,
     "highlight": ["L AURENCE H. T RIBE", "Counsel of Record", "R OBERT D. C HEREN"], "crop": "full"},
    {"key": "stay-nken", "pdf": "pdf/briefs/2016-01-murray-energy-v-epa-stay-application.pdf", "page": 19,
     "highlight": ["Nken v. Mukasey, 555 U.S. 1042 (2008) (granting application to stay agency action"], "above": 70, "below": 50},
    {"key": "stay-order", "pdf": "pdf/outcomes/2016-02-09-supreme-court-stay-order.pdf", "page": 1,
     "highlight": ["is granted.", "is stayed pending", "Justice Ginsburg, Justice Breyer, Justice Sotomayor, and",
                   "Justice Kagan would deny the application."], "above": 120, "below": 30},
    {"key": "cert-cover", "pdf": "pdf/briefs/2021-04-29-west-virginia-v-epa-cert-petition.pdf", "page": 1,
     "highlight": ["R OBERT D. C HEREN", "PETITION FOR A WRIT OF CERTIORARI"], "crop": "full"},
]


def fig(key, href, cap, alt):
    return (f'<figure class="xcerpt"><a href="{href}"><img src="../../assets/cpp/{key}.webp" alt="{alt}" loading="lazy" decoding="async"></a>'
            f'<figcaption>{cap}</figcaption></figure>')


B = "../../pdf/briefs/"
O = "../../pdf/outcomes/"

BODY = f"""
<article class="history-page">
<h1>The Clean Power Plan Litigation</h1>
<p class="lede">The fight over EPA&rsquo;s Clean Power Plan ran for eight years, through three rounds in the D.C. Circuit and two trips to the Supreme Court. It began with a petition that asked a court to stop a rule before it existed, and it ended with <i>West Virginia v. EPA</i>, 597 U.S. 697 (2022). I worked on it from the first filing in 2014 through the petition for certiorari in 2021.</p>

<aside class="role">
<p class="sub">My role</p>
<ul class="entries small">
<li>Signed Murray Energy&rsquo;s petition for an extraordinary writ (2014), the first brief I signed as a lawyer in any court, and its briefs through the petition for rehearing (2015).</li>
<li>Signed the coal industry&rsquo;s application to the Supreme Court for a stay of the final rule (2016).</li>
<li>Represented a coal company in the D.C. Circuit challenge to the final rule, heard en banc (2016), and in the later litigation over its repeal (2019 to 2021).</li>
<li>Signed West Virginia&rsquo;s petition for certiorari and reply in <i>West Virginia v. EPA</i> (2021). I worked on the case at the certiorari stage and stopped working on it before the merits stage.</li>
</ul>
</aside>

<h2>I. The early round, 2014 to 2015</h2>
<p>On June 18, 2014, EPA published its proposal to regulate carbon dioxide emissions from existing power plants under Section 111(d) of the Clean Air Act. 79 Fed. Reg. 34,830. The same day, Murray Energy Corporation asked the D.C. Circuit for a writ of prohibition, No. 14-1112. Our argument was that the Act forbids EPA from using Section 111(d) for a source category it already regulates under Section 112, and EPA had regulated coal power plants under Section 112 two years earlier. That petition was the first brief I ever signed as a lawyer, in any court.</p>
{fig("writ-cover", B + "2014-06-18-in-re-murray-energy-extraordinary-writ.pdf", "Petition for Extraordinary Writ, <i>In re Murray Energy Corp.</i>, No. 14-1112 (D.C. Cir. June 18, 2014).", "Cover of Murray Energy's petition for extraordinary writ, with the title and the name Robert D. Cheren highlighted")}
{fig("writ-prohibition", B + "2014-06-18-in-re-murray-energy-extraordinary-writ.pdf", "The core of the petition: the Clean Air Act&rsquo;s bar on regulating the same plants twice.", "Page of the writ petition with the sentence beginning 'The Clean Air Act expressly prohibits EPA from' highlighted")}
<p>A week later, on June 25, 2014, nine States filed an amicus brief supporting the petition: West Virginia, Alabama, Alaska, Kentucky, Nebraska, Ohio, Oklahoma, South Carolina, and Wyoming. West Virginia&rsquo;s Attorney General, Patrick Morrisey, led it. That brief is how I first got to know him. He is now Governor of West Virginia, and I later worked for him in two separate stints.</p>
<p>The States soon joined the case directly. By the time of our final opening brief in March 2015, twelve States had intervened on Murray Energy&rsquo;s side. Murray Energy had also filed a petition for review, No. 14-1151, and the court heard both alongside a separate challenge by West Virginia and other States to an earlier EPA settlement agreement, No. 14-1146.</p>
<h3>Laurence Tribe joins</h3>
<p>Peabody Energy intervened on Murray Energy&rsquo;s side, and from the start its counsel included Laurence H. Tribe of Harvard Law School, who had taught Barack Obama. On March 17, 2015, Professor Tribe told the House Energy and Commerce Committee that &ldquo;[b]urning the Constitution of the United States &hellip; cannot be a part of our national energy policy.&rdquo;</p>
<p>The court heard argument on April 16, 2015. Geoffrey K. Barnes argued for Murray Energy, Professor Tribe for Peabody, and Elbert Lin, West Virginia&rsquo;s Solicitor General, for the States. Professor Tribe told the court that EPA &ldquo;is premising its actions on a view of the law that is not going to change,&rdquo; and that &ldquo;[o]ne needn&rsquo;t wait to see whether the guillotine is going to drop.&rdquo;</p>
<p>On June 9, 2015, the court denied all three petitions. Judge Kavanaugh wrote for himself and Judge Griffith that a proposed rule is not final agency action, so the court had no power to review it yet. Judge Henderson concurred in the judgment and would have found jurisdiction to issue the writ, though she too would have denied it.</p>
{fig("kavanaugh-opinion", B + "2015-07-24-in-re-murray-energy-rehearing-petition.pdf#page=28", "<i>In re Murray Energy Corp.</i>, 788 F.3d 330 (D.C. Cir. 2015) (Kavanaugh, J.), as reproduced in the petition for rehearing.", "Opening of Judge Kavanaugh's opinion, with 'Petitioners are champing at the bit' and 'We do not have authority to review proposed agency rules' highlighted")}
<p>Murray Energy and Peabody then filed a joint petition for rehearing in July 2015.</p>
{fig("rehearing-cover", B + "2015-07-24-in-re-murray-energy-rehearing-petition.pdf", "Joint Petition for Rehearing or Rehearing En Banc (D.C. Cir. July 24, 2015).", "Cover of the joint petition for rehearing, with Laurence H. Tribe and Robert D. Cheren highlighted")}

<h2>II. The final rule and the stay, 2015 to 2017</h2>
<p>EPA finalized the Clean Power Plan on October 23, 2015. 80 Fed. Reg. 64,662. The challenges were consolidated under <i>West Virginia v. EPA</i>, No. 15-1363, with Murray Energy&rsquo;s petition at No. 15-1366. Twenty-five States, along with state agencies from Arizona and North Carolina, were among the petitioners, together with utilities, coal companies, unions, and business groups.</p>
<p>In late January 2016, five groups of challengers asked the Supreme Court to stay the rule while the D.C. Circuit heard the case:</p>
<ul class="entries small">
<li>No. 15A773, West Virginia and other States.</li>
<li>No. 15A776, Basin Electric Power Cooperative and others.</li>
<li>No. 15A778, Murray Energy, Peabody Energy, and others in the coal industry.</li>
<li>No. 15A787, the Chamber of Commerce and others.</li>
<li>No. 15A793, North Dakota.</li>
</ul>
<p>Professor Tribe was counsel of record on the coal industry&rsquo;s application.</p>
{fig("stay-application-cover", B + "2016-01-murray-energy-v-epa-stay-application.pdf", "Coal Industry Application for Immediate Stay, <i>Murray Energy Corp. v. EPA</i>, No. 15A778 (U.S. Jan. 2016).", "Cover of the coal industry stay application, with Laurence H. Tribe as counsel of record and Robert D. Cheren highlighted")}
<p>Early in the application, in its statement of jurisdiction, we cited a precedent for the Court staying an agency action: <i>Nken v. Mukasey</i>, 555 U.S. 1042 (2008), where the Court had stayed an immigration removal order while a petition for review was pending. Finding it took some digging. I had a junior associate go through the Supreme Court&rsquo;s Journal for every stay the Court had granted, then read the case names for any party that looked like an agency or a unit of government. It took a long time, and he found just one. When he did, he said, &ldquo;You&rsquo;re not going to believe this.&rdquo; The case was Verrilli&rsquo;s. Donald B. Verrilli, Jr., then at Jenner &amp; Block, was counsel for Mr. Nken on that stay application. By 2016 he was Solicitor General, defending the Clean Power Plan.</p>
{fig("stay-nken", B + "2016-01-murray-energy-v-epa-stay-application.pdf#page=19", "Coal Industry Application for Immediate Stay, at 11 (citing <i>Nken v. Mukasey</i>, 555 U.S. 1042 (2008)).", "Page of the stay application with the Nken v. Mukasey citation highlighted")}
<p>So the Solicitor General&rsquo;s opposition could not say that the Court had never stayed an agency action. It said something narrower: &ldquo;Applicants identify no case in which this Court has granted a stay of a generally-applicable regulation.&rdquo; And it called the request &ldquo;extraordinary and unprecedented,&rdquo; a phrase I kept on my law firm biography for years.</p>
{fig("sg-opposition-cover", "../../assets/cpp/sg-opposition-cover.webp", "Memorandum for the Federal Respondents in Opposition, Nos. 15A773, 15A776, 15A778, 15A787 &amp; 15A793 (U.S. Feb. 2016).", "Cover of the Solicitor General&rsquo;s opposition to the five stay applications, with Donald B. Verrilli, Jr., Solicitor General, Counsel of Record highlighted")}
{fig("sg-opposition-unprecedented", "../../assets/cpp/sg-opposition-unprecedented.webp", "Memorandum for the Federal Respondents in Opposition, at 3.", "Page 3 of the Solicitor General&rsquo;s opposition, with &ldquo;extraordinary and unprecedented&rdquo; and &ldquo;Applicants identify no case in which this Court has granted a stay of a generally-applicable regulation&rdquo; highlighted")}
{fig("sg-opposition-signature", "../../assets/cpp/sg-opposition-signature.webp", "Memorandum for the Federal Respondents in Opposition, at 73.", "The conclusion and signature block of the Solicitor General&rsquo;s opposition, with Donald B. Verrilli, Jr., Solicitor General highlighted, dated February 2016")}
<p>On February 9, 2016, the Court granted all five applications in separate orders, with four Justices noting in each that they would deny it. West Virginia&rsquo;s later petition for certiorari called it &ldquo;the unprecedented step of staying EPA&rsquo;s rule&rdquo; before the court of appeals had ruled.</p>
{fig("stay-order", O + "2016-02-09-supreme-court-stay-order.pdf", "Order Granting Stay, <i>Murray Energy Corp. v. EPA</i>, No. 15A778 (U.S. Feb. 9, 2016).", "The Supreme Court's February 9, 2016 order, with the grant of the stay and the four dissenting Justices highlighted")}
<figure class="xcerpt"><a href="../../assets/cpp/stay-order-plaque.webp"><img src="../../assets/cpp/stay-order-plaque.webp" alt="A plaque on a brick wall reproducing the Supreme Court Journal entry for February 9, 2016, granting the stays in Nos. 15A773, 15A776, 15A778, 15A787 and 15A793" loading="lazy" decoding="async"></a><figcaption>The stay order, framed on my wall.</figcaption></figure>
<p>I learned the news before most people did. The Court called our office before the order was public, or right as it came out. Wendlene Lavey came into my office out of breath and said she thought the Court had granted the stay, because the Supreme Court had just called her. Then she ran down the hall. I tried to stay calm, since nothing was certain yet. I decided to walk to the galley, a few steps from my office in Key Tower, and make a coffee in our single-serve coffee maker. Making that coffee is one of the most vivid memories of my life. Then I walked down the hall after her, and there I learned that one of the most incredible moments of my professional life had indeed happened.</p>
<p>One more story from those weeks. A document later released under the Freedom of Information Act showed that, after the stay, a high-level EPA official emailed Administrator Gina McCarthy a YouTube link. When I found that email, I was curious, so I copied the link into my browser and went to it. It turned out to be Tom Petty&rsquo;s &ldquo;I Won&rsquo;t Back Down.&rdquo;</p>
<p>The D.C. Circuit did not wait for a three-judge panel to decide the case first, which is its near-universal practice. It took the case en banc on its own motion. In other words, it was going to take a final merits decision from the Supreme Court to truly end this matter. The full court heard argument on September 27, 2016, for about seven hours. Professor Tribe argued again for Peabody. After the change in administration in January 2017, the court held the case in abeyance while EPA reconsidered the rule, and it later dismissed the challenges without deciding them.</p>

<h2>III. Repeal, a new rule, and <i>West Virginia v. EPA</i>, 2019 to 2022</h2>
<p>On July 8, 2019, EPA repealed the Clean Power Plan and replaced it with the Affordable Clean Energy rule. 84 Fed. Reg. 32,520. A new group of States and others challenged both actions, and many of the original challengers intervened to defend the repeal. I represented a coal company in that litigation. On January 19, 2021, after about nine hours of remote argument, a divided panel of the D.C. Circuit vacated the repeal. <i>American Lung Ass&rsquo;n v. EPA</i>, 985 F.3d 914.</p>
<p>On April 22, 2021, President Biden announced a new national target for cutting greenhouse gas emissions under the Paris Agreement. The next day, at a news conference, Attorney General Morrisey gave a detailed speech on climate policy, which I wrote, and said West Virginia would ask the Supreme Court to take up the Clean Power Plan litigation again.</p>
<p>West Virginia, joined by seventeen other States and the Governor of Mississippi, petitioned for certiorari six days later, on April 29, 2021. I was on that petition as a Special Assistant to the Attorney General.</p>
{fig("cert-cover", B + "2021-04-29-west-virginia-v-epa-cert-petition.pdf", "Petition for a Writ of Certiorari, <i>West Virginia v. EPA</i>, No. 20-1530 (U.S. Apr. 29, 2021).", "Cover of West Virginia's petition for certiorari, with Robert D. Cheren highlighted")}
<p>Four petitions reached the Court:</p>
<ul class="entries small">
<li>No. 20-1530, West Virginia and seventeen other States, with the Governor of Mississippi.</li>
<li>No. 20-1531, the North American Coal Corporation, with Jacob M. Roth of Jones Day as counsel of record.</li>
<li>No. 20-1778, Westmoreland Mining Holdings LLC.</li>
<li>No. 20-1780, North Dakota.</li>
</ul>
<p>Not everyone who had defended the repeal below asked the Court to step in. EPA itself, under the new administration, opposed review, as did power companies, environmental groups, and a coalition of States and cities. That is why the call from Jones Day mattered. The Court would hear only from those who asked, and when Jones Day told me they would join in seeking certiorari, I told them I could hear &ldquo;Help Arrives,&rdquo; from the score of <i>Avengers: Infinity War</i>, in my head. In the movie, that music plays in Edinburgh at night. Wanda and Vision are pinned down by two of Thanos&rsquo;s henchmen, Proxima Midnight and Corvus Glaive, and they are losing. A train rushes past, and when it clears, Steve Rogers steps out of the shadows. Nobody has seen Captain America since <i>Captain America: Civil War</i>. Now he is a fugitive, with a beard for the first time, and he has come with Natasha Romanoff and Sam Wilson to save them.</p>
<p>The Court granted the petitions on October 29, 2021, and consolidated them, limiting Westmoreland&rsquo;s petition to the second question. There was a twist in that order. The first version limited Westmoreland&rsquo;s petition to the wrong question, the one about Section 111(d) and Section 112. For a moment we thought the Court was taking up the argument we had been making since the writ petition in 2014. The Court soon issued a corrected order list, limiting the grant to the second question, whether Section 111(d) clearly authorizes EPA to decide whether and how to restructure the nation&rsquo;s energy system. By then I had stopped working on the case, and I did not work on the merits briefs. Lindsay S. See, West Virginia&rsquo;s Solicitor General, argued for the States on February 28, 2022, and Jacob M. Roth argued for the private petitioners.</p>
<p>On June 30, 2022, the Court reversed, 6 to 3. Chief Justice Roberts wrote for the Court that Section 111(d) did not give EPA the authority to set emissions caps based on the generation-shifting approach of the Clean Power Plan. Justice Gorsuch, joined by Justice Alito, concurred, and Justice Kagan, joined by Justices Breyer and Sotomayor, dissented. <i>West Virginia v. EPA</i>, 597 U.S. 697 (2022).</p>

<h2>The three arguments</h2>
<ul class="entries small">
<li><i>In re Murray Energy Corp.</i>, D.C. Circuit, April 16, 2015. Geoffrey K. Barnes for Murray Energy; Laurence H. Tribe for Peabody Energy; Elbert Lin for the States.</li>
<li><i>West Virginia v. EPA</i>, D.C. Circuit en banc, September 27, 2016. Among others, Laurence H. Tribe for Peabody Energy.</li>
<li><i>West Virginia v. EPA</i>, Supreme Court, February 28, 2022. Lindsay S. See and Jacob M. Roth for petitioners; Solicitor General Elizabeth B. Prelogar and Beth S. Brinkmann for respondents.</li>
</ul>

<h2>Sources</h2>
<ul class="entries small sources">
<li><a href="{B}2014-06-18-in-re-murray-energy-extraordinary-writ.pdf">Petition for Extraordinary Writ</a>, No. 14-1112 (D.C. Cir. June 18, 2014).</li>
<li>Brief of the States of West Virginia et al. as Amici Curiae in Support of the Petitioner, No. 14-1112 (D.C. Cir. June 25, 2014).</li>
<li><a href="{B}2015-03-09-in-re-murray-energy-opening.pdf">Final Opening Brief of Petitioner</a>, Nos. 14-1112 &amp; 14-1151 (D.C. Cir. Mar. 9, 2015).</li>
<li><a href="{B}2015-07-24-in-re-murray-energy-rehearing-petition.pdf">Joint Petition for Rehearing</a> (D.C. Cir. July 24, 2015), reproducing <i>In re Murray Energy Corp.</i>, 788 F.3d 330 (D.C. Cir. 2015).</li>
<li>Testimony of Laurence H. Tribe, House Committee on Energy and Commerce (Mar. 17, 2015), as reported by the <i>Washington Times</i>.</li>
<li>&ldquo;Skeptical judges question attack on EPA&rsquo;s proposed rule,&rdquo; <i>E&amp;E News</i> (Apr. 16, 2015).</li>
<li>&ldquo;DC Circuit considers EPA&rsquo;s authority to impose clean power plan on states,&rdquo; <i>ABA Journal</i> (Sept. 28, 2016).</li>
<li><a href="{B}2016-01-murray-energy-v-epa-stay-application.pdf">Coal Industry Application for Immediate Stay</a>, No. 15A778 (U.S. Jan. 2016).</li>
<li>Memorandum for the Federal Respondents in Opposition, Nos. 15A773, 15A776, 15A778, 15A787 &amp; 15A793 (U.S. Feb. 2016) (Verrilli, S.G.).</li>
<li>Supreme Court dockets, Nos. 15A773, 15A776, 15A778, 15A787 &amp; 15A793 (stays granted Feb. 9, 2016).</li>
<li>&ldquo;W.Va. Attorney General Morrisey Teases Litigation Over Biden&rsquo;s Carbon Reduction Plan,&rdquo; <i>West Virginia Public Broadcasting</i> (Apr. 23, 2021).</li>
<li><i>Washington Times</i> (Apr. 23, 2021) (Morrisey plans to petition the Supreme Court).</li>
<li>Corrected Order List, 595 U.S. (Oct. 29, 2021) (No. 20-1778 granted limited to Question 2).</li>
<li>Jonathan H. Adler, &ldquo;Supreme Court Agrees to Hear Case Challenging EPA Authority to Regulate Greenhouse Gases (Updated),&rdquo; <i>The Volokh Conspiracy</i> (Oct. 29, 2021).</li>
<li>Supreme Court docket, No. 08A413, <i>Nken v. Mukasey</i> (stay granted Nov. 25, 2008).</li>
<li><a href="{O}2016-02-09-supreme-court-stay-order.pdf">Order Granting Stay</a>, No. 15A778 (U.S. Feb. 9, 2016).</li>
<li><a href="{B}2016-02-19-west-virginia-v-epa-opening-core-legal-issues.pdf">Opening Brief of Petitioners on Core Legal Issues</a>, No. 15-1363 (D.C. Cir. Feb. 19, 2016).</li>
<li><a href="{B}2021-04-29-west-virginia-v-epa-cert-petition.pdf">Petition for a Writ of Certiorari</a>, No. 20-1530 (U.S. Apr. 29, 2021).</li>
<li><a href="{B}2021-08-24-west-virginia-v-epa-cert-reply.pdf">Reply Brief for Petitioners</a>, No. 20-1530 (U.S. Aug. 24, 2021).</li>
<li>Supreme Court docket, No. 20-1530; <i>West Virginia v. EPA</i>, 597 U.S. 697 (2022).</li>
</ul>
<p class="crosslink">My other litigation history from those years is <a href="../section-321-jobs-case/">The Section 321 Jobs Case</a>, the suit to make EPA count the jobs its rules cost.</p>
<p class="small"><a href="../">Back to Matters &amp; Briefs</a></p>
</article>
"""

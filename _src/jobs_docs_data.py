"""Summaries for the Section 321(a) Case Documents page (jobs_docs.py).

One entry per document in the corrected joint appendix, Murray Energy Corp. v.
Administrator of EPA, Nos. 16-2432(L), 17-1093 & 17-1170 (4th Cir.), filed
February 23, 2017. Keys are district-court ECF numbers ("docket" for the docket
sheet). Every fact here was read from the document itself, through its text
layer or OCR; where the appendix's own table of contents was wrong (a date, a
name, a title), the document controls.
"""

CATS = [
    ("rulings", "The court&rsquo;s rulings",
     "Judge Bailey&rsquo;s orders, from the first motion to dismiss to the final order, and the Fourth Circuit&rsquo;s two mandamus judgments."),
    ("emails", "Inside EPA",
     "Internal EPA emails produced in discovery and filed as exhibits."),
    ("congress", "What EPA told Congress",
     "Letters, hearing records and a FOIA response in which EPA explained, from 2009 to 2015, why it was not doing Section 321(a) evaluations."),
    ("edews", "When EPA counted: the Early Warning System",
     "Records of the Economic Dislocation Early Warning System, the quarterly program EPA ran from 1971 into the 1980s."),
    ("history", "How Congress wrote the duty",
     "Hearings, floor debate and committee reports from 1971 to 1978."),
    ("experts", "Expert reports and declarations",
     "The plaintiffs&rsquo; four experts: Anne Smith, Jeffrey Holmstead, Timothy Considine and John Deskins."),
    ("discovery", "Discovery and depositions",
     "Discovery requests and responses, EPA&rsquo;s witnesses, the plaintiffs&rsquo; witnesses, and the depositions of the experts."),
    ("filings", "Pleadings, motions and the record",
     "The complaint, the parties&rsquo; motions and responses, the intervention attempt, the notices of appeal and the docket."),
    ("policy", "EPA&rsquo;s economics and the policy record",
     "EPA&rsquo;s economic-analysis guidance and rules, statements of the Administration&rsquo;s agenda, and the Supreme Court&rsquo;s stay of the Clean Power Plan."),
]

D = {}


def add(ecf, cat, title, summary, featured=False):
    D[ecf] = {"cat": cat, "title": title, "summary": summary.strip(), "featured": featured}


# ---------------------------------------------------------------- rulings
add("40", "rulings", "Order Denying EPA&rsquo;s Motion to Dismiss and Motion to Strike the Prayer for Injunctive Relief", """
EPA&rsquo;s first motion to dismiss argued that Section 321(a) imposes no nondiscretionary duty, so the citizen-suit provision gave the court no jurisdiction. Judge Bailey disagreed. Congress wrote &ldquo;shall,&rdquo; and the court read the command as mandatory. He also refused to strike the plaintiffs&rsquo; request for an injunction. Every later ruling in the case rests on this one.
""", True)
add("53", "rulings", "Order Denying EPA&rsquo;s Motion to Clarify the September 16, 2014 Order", """
EPA asked the court to clarify its order denying dismissal. The court declined.
""")
add("71", "rulings", "Memorandum Order Denying EPA&rsquo;s Motion to Dismiss for Lack of Standing and Motion to Stay Discovery", """
EPA&rsquo;s second motion to dismiss, filed December 23, 2014, challenged the companies&rsquo; Article III standing; Judge Bailey noted he was unclear why EPA had not raised standing with its first motion. He denied the motion and refused to stay discovery while it was pending.
""")
add("93", "rulings", "Order Granting the Plaintiffs&rsquo; Motion to Compel Discovery and Denying EPA&rsquo;s Protective Order", """
EPA moved for summary judgment before discovery closed. The court held that motion in abeyance, ordered EPA to answer the plaintiffs&rsquo; first set of discovery requests in full and to produce its witnesses for deposition, and denied EPA&rsquo;s motion for a protective order. This order opened the agency&rsquo;s files.
""", True)
add("100", "rulings", "Order Denying EPA&rsquo;s Motion to Reconsider or for Clarification", """
EPA asked the court to reconsider the discovery order. The court declined.
""")
add("114", "rulings", "Fourth Circuit Judgment Denying EPA&rsquo;s First Mandamus Petition, No. 15-1639", """
One sentence: &ldquo;the petition for writ of mandamus is denied.&rdquo; EPA had asked the Fourth Circuit to stop discovery. I helped write our response.
""")
add("164", "rulings", "Memorandum Order Denying EPA&rsquo;s Protective Order Against the Deposition of Administrator McCarthy", """
The order allowing the deposition of the sitting EPA Administrator. Judge Bailey walked through the <i>Morgan</i> doctrine, which bars deposing high officials absent extraordinary circumstances, and then set out what EPA had said about Section 321 over the years: Gina McCarthy&rsquo;s answers to Senators Vitter and Inhofe at her confirmation, EPA&rsquo;s FOIA response to the U.S. Chamber of Commerce, and EPA&rsquo;s concession in discovery that it did not treat Section 321(a) as a duty until the court said so. The &ldquo;fair reading of these statements, many of which were made by Administrator McCarthy,&rdquo; he wrote, &ldquo;is that the EPA has never made any evaluations of job losses under &sect; 321(a),&rdquo; while in court EPA claimed it had. That &ldquo;dichotomy in positions&rdquo; was the extraordinary circumstance. He stayed the deposition until December 4, 2015. The Fourth Circuit granted mandamus thirteen days later and the deposition never happened.
""", True)
add("167", "rulings", "Fourth Circuit Judgment Granting EPA&rsquo;s Second Mandamus Petition, No. 15-2390", """
The one-line judgment barring the McCarthy deposition. The court explained its reasons on December 8, 2015, in <i>In re McCarthy</i>, 636 F. App&rsquo;x 142.
""")
add("293", "rulings", "Memorandum Opinion and Order Granting Summary Judgment to Murray Energy", """
The 64-page opinion that decided the case in the district court. Judge Bailey first held again that the companies had standing: their economic injury was concrete, and as employers they fall within the zone of interests Section 321(a) protects. He then went through EPA&rsquo;s own record, including its regulatory impact analyses, its answers to Congress and the testimony of its experts, and found that the documents EPA offered &ldquo;do not evaluate loss and shifts in employment.&rdquo; Section 321(a), he held, requires EPA to track the employment effects of the Act and its rules and to evaluate the causes of specific job dislocations. He denied EPA&rsquo;s summary-judgment motion, granted judgment to the plaintiffs, and gave EPA fourteen days to submit a plan and schedule for compliance, both generally and for the coal industry.
""", True)
add("306", "rulings", "Order Following the December 15, 2016 Status Conference", """
A two-page minute order. It records who appeared (I was there with John Lazzaretti, Geoff Barnes and Jacob Manning), the court&rsquo;s concern with EPA&rsquo;s proposal to need two years before carrying out its Section 321(a) duties, and the prospective intervenors&rsquo; reasons for wanting in.
""")
add("314", "rulings", "Final Order", """
Judge Bailey&rsquo;s final order of January 11, 2017. He called EPA&rsquo;s two-year proposal &ldquo;wholly insufficient, unacceptable, and unnecessary,&rdquo; and found that &ldquo;[t]he record in this case demonstrates hostility on the part of the EPA to doing what is ordered by &sect; 321(a).&rdquo; He quoted EPA&rsquo;s Rule 30(b)(6) testimony that compliance &ldquo;would be irresponsible&rdquo; and relied on Professor Kolstad&rsquo;s deposition, which I took. He ordered EPA to evaluate the coal industry and the facilities and communities affected by its power-sector rules by July 1, 2017; to report within 60 days what it was doing to comply; and to adopt measures for continuing evaluations. Citing Section 321(d), he refused to stay or bar coal regulations until EPA complied: the court &ldquo;can force the EPA to follow its statutory mandate, but lacks the jurisdiction to provide any other relief.&rdquo; Reported at 232 F. Supp. 3d 895.
""", True)
add("315", "rulings", "Order Denying the Motion to Intervene as Moot and Closing the Case", """
Because the final order had already refused the relief the environmental groups feared, a stay or bar on coal regulations, the court denied their motion to intervene as moot and administratively closed the case, keeping jurisdiction to enforce the final order.
""")
add("321", "rulings", "Order Denying the Plaintiffs&rsquo; Fees Motion Without Prejudice", """
The fees motion was timely, but with EPA&rsquo;s appeal coming, the court denied it without prejudice to refiling after the appeal.
""")

# ---------------------------------------------------------------- emails
add("259-7", "emails", "Email from Christian Fellner to Robert Wayland (March 25, 2009)", """
Two months into the new Administration, an engineer in EPA&rsquo;s air office described how older coal plants were paid off and cheap to run, and how utilities planned to keep them going for fifteen more years. &ldquo;However,&rdquo; he wrote, &ldquo;the economics could switch dramatically once the utility MACT is done,&rdquo; and the way EPA structured its mercury and carbon rules &ldquo;will drive them&rdquo; to retrofit, replace or switch away from coal. The email is an early, candid statement that EPA knew its rules would decide the fate of existing coal units.
""", True)
add("259-10", "emails", "Email from Gina McCarthy to Rob Brenner re &ldquo;Carbon 2020 Exercise&rdquo; (October 18, 2009)", """
Brenner suggested that McCarthy, then head of the air office, push staff to &ldquo;push the envelope&rdquo; on 2020 emission cuts, including by showing the reductions that would come from &ldquo;power generators deciding to retire units rather than retrofit them&rdquo; to meet the coming air toxics and greenhouse gas rules. McCarthy answered: &ldquo;Rob - sounds great to me.&rdquo;
""", True)
add("297-12", "emails", "Email from Brendan Gilfillan re FirstEnergy&rsquo;s Coal Plant Retirements (January 26, 2012)", """
FirstEnergy told EPA it would retire six older coal plants in Ohio, Pennsylvania and Maryland by September 1, 2012, because of the Mercury and Air Toxics Standards and other rules, and offered to answer any questions. Within an hour the message reached Brendan Gilfillan on EPA&rsquo;s communications staff, who wrote to McCarthy and the air office&rsquo;s leadership: &ldquo;We need to be ready to push back very hard on this.&rdquo; The appendix table of contents misspells his name &ldquo;Griffilan.&rdquo;
""", True)
add("297-9", "emails", "Email Chain re the Ohio Coal Mine Closure (August 1, 2012)", """
OhioAmerican Energy, one of the plaintiffs, announced that federal rules were closing its mining operations near Brilliant, Ohio. Inside EPA&rsquo;s air office, staff called the release &ldquo;pretty outrageous&rdquo; and went looking for &ldquo;rebuttal to this outrageous press release,&rdquo; along with the standard statement EPA used whenever a company blamed a closure on its rules: &ldquo;EPA&rsquo;s standards do not require any facility to retire.&rdquo; No one in the chain proposed looking into whether the company was right.
""", True)
add("297-11", "emails", "Email from Gina McCarthy to &ldquo;Richard Windsor&rdquo; re the Brattle Report (October 17, 2012)", """
&ldquo;Richard Windsor&rdquo; was the alias email account of the Administrator, Lisa Jackson. Forwarding a Grist article about a Brattle Group study of coal-plant retirements, she wrote to McCarthy and others, including a White House official, that &ldquo;[w]e should all use the limited opportunities we do have to push back on this latest PR scam.&rdquo; McCarthy replied with a staff summary of the study.
""", True)
add("297-10", "emails", "Email from Michael Goo to the Acting Administrator re &ldquo;Study on Environment and Jobs&rdquo; (March 17, 2013)", """
On a Sunday morning, Acting Administrator Bob Perciasepe noted that Virginia&rsquo;s attorney general had given his &ldquo;Employment Prevention Agency&rdquo; talk at CPAC and asked his deputies: &ldquo;Are we in a position to mount any counter offensive on this myth?&rdquo; His policy chief answered that EPA already had &ldquo;lots of stuff&rdquo; and had just asked for more funding for its economists&rsquo; work in the area.
""", True)

# ---------------------------------------------------------------- congress
add("260-1", "congress", "EPA Letter to Senator James Inhofe on Section 321(a) (October 26, 2009)", """
Six senators asked for the results of EPA&rsquo;s &ldquo;continuing Section 321(a) evaluation&rdquo; of its greenhouse gas rules. The air office answered with the reading EPA would repeat for years: Section 321 was written for situations where employers claim a rule will cost jobs, &ldquo;possibly in order to stimulate union or other public opposition,&rdquo; and gives EPA a way to investigate those claims. &ldquo;In keeping with congressional intent,&rdquo; EPA had not read Section 321 to require employment investigations when it writes rules.
""")
add("260-2", "congress", "EPA Letter to Representative Greg Walden (January 12, 2010)", """
Asked for estimates of job losses from the endangerment finding, the vehicle rule and greenhouse gas permitting, McCarthy answered for the Administrator in a single response that began with the Supreme Court&rsquo;s 2007 decision in <i>Massachusetts v. EPA</i> and said EPA understood &ldquo;the need to protect and create jobs.&rdquo;
""")
add("260-3", "congress", "EPA Letter to Representative Joe Barton on the Ozone Standard (August 3, 2010)", """
Asked whether EPA had analyzed the employment effects of its proposed ozone standard on manufacturing and construction, EPA answered in one line: &ldquo;EPA did not analyze the potential employment impacts of the proposed standards.&rdquo;
""")
add("260-4", "congress", "Letter from Representative Darrell Issa to EPA (May 2, 2011)", """
The chairman of the House Oversight Committee told McCarthy that EPA had &ldquo;failed to perform the statutorily required job impact analyses&rdquo; under Section 321(a), and rejected EPA&rsquo;s reading that the section applies only when employers make allegations: &ldquo;this does not appear to be a proper interpretation of EPA&rsquo;s obligation.&rdquo;
""")
add("260-5", "congress", "EPA Letter to Representative Darrell Issa (June 22, 2011)", """
EPA&rsquo;s answer. Section 321 &ldquo;authorizes the EPA to investigate specific allegations,&rdquo; and EPA &ldquo;has not received any request under section 321&rdquo; about its greenhouse gas standards. In place of a Section 321(a) analysis, EPA pointed to its regulatory impact analyses.
""")
add("260-6", "congress", "EPA Letter to Senator David Vitter on the Cross-State Air Pollution Rule (March 6, 2012)", """
Senator Vitter asked for &ldquo;the results of your continuing Section 321(a) evaluation&rdquo; of the transport rule and the utility MACT. EPA answered that Section 321 &ldquo;does not require the EPA to provide any further employment impact analyses,&rdquo; and that investigations during rulemaking &ldquo;would have limited utility&rdquo; because Section 321(d) bars EPA from changing a rule on the basis of them.
""")
add("260-10", "congress", "U.S. Chamber of Commerce FOIA Request to EPA (September 14, 2012)", """
The Chamber asked EPA for every draft, interim and final report or evaluation prepared under Section 321.
""")
add("260-11", "congress", "EPA Response to the U.S. Chamber of Commerce FOIA Request (June 14, 2013)", """
Nine months later: &ldquo;After conducting searches, neither the Office of Air and Radiation nor the Office of Policy were able to find any documents pertaining to your request.&rdquo; Judge Bailey quoted this letter in the order allowing the McCarthy deposition.
""", True)
add("260-7", "congress", "Senate EPW Hearing on Gina McCarthy&rsquo;s Nomination, Questions for the Record (April 11, 2013)", """
Senators Vitter and Inhofe asked McCarthy whether EPA had ever investigated a plant closure. Her written answers: &ldquo;EPA has found no records indicating that any Administration since 1977 has interpreted section 321 to require job impacts analysis for rulemaking actions,&rdquo; and EPA could not find any records of requests for Section 321 investigations. Judge Bailey quoted these answers when he allowed her deposition.
""", True)
add("260-9", "congress", "House Energy and Commerce Hearing on EPA&rsquo;s FY2014 Budget, Questions for the Record (May 16, 2013)", """
Asked directly whether EPA had ever conducted a study or evaluation under Section 321(a), EPA wrote that it could not find any record of a request for one, and &ldquo;[a]s a result, the EPA has not conducted any studies or evaluations under Section 321(a).&rdquo; This is the admission quoted throughout the case.
""", True)
add("260-8", "congress", "House Science Committee Hearing on Transparency and Accountability Within EPA, Questions for the Record (November 14, 2013)", """
The committee pointed out that a regulatory impact analysis looks at one future rule, while Section 321(a) asks what the Act&rsquo;s requirements as a whole have done to jobs, and that &ldquo;EPA has never conducted a section 321(a) study.&rdquo; EPA again answered that it found no record of any Administration reading Section 321 to require one. The appendix table of contents describes this as a Senate hearing; it was the House Committee on Science, Space, and Technology.
""")
add("259-15", "congress", "House Energy and Commerce Hearing on EPA&rsquo;s FY2016 Budget, Transcript Excerpts (February 25, 2015)", """
Excerpts of Administrator McCarthy&rsquo;s testimony. Representative David McKinley of Wheeling asked whether any of EPA&rsquo;s mistakes had led to a job loss. McCarthy: &ldquo;I can&rsquo;t answer that question,&rdquo; adding that the data &ldquo;shows that job loss is not a consequence of environmental rules.&rdquo;
""", True)
add("256-1", "congress", "Energywire Article: &ldquo;McCarthy: Not &lsquo;one single bit of evidence&rsquo; climate rule hurt jobs&rdquo; (April 14, 2016)", """
E&amp;E News reported McCarthy&rsquo;s remarks to state environmental officials in Nashville: &ldquo;I can&rsquo;t find one single bit of evidence that we have destroyed an industry or significantly impacted jobs other than in a positive way.&rdquo; Our point was that EPA had not looked.
""")

# ---------------------------------------------------------------- edews
add("256-13", "edews", "41 Fed. Reg. 54214: Plant Closings Attributable to Environmental Regulations (December 13, 1976)", """
EPA&rsquo;s published request asking any firm that had closed or planned to close a plant because of pollution rules to contact the agency. It explains the Economic Dislocation Early Warning System: EPA sent what it learned to the Department of Labor &ldquo;so that adverse employment effects can be minimized.&rdquo;
""")
add("256-14", "edews", "42 Fed. Reg. 45945: Plant Closings Attributable to Environmental Regulations (September 13, 1977)", """
The same request for information, published again a month after Congress enacted Section 321.
""")
add("256-15", "edews", "43 Fed. Reg. 50244: Plant Closings Attributable to Environmental Regulations (October 27, 1978)", """
The 1978 request for information. EPA &ldquo;is attempting to identify all industrial closings that have resulted from Federal, State, or local pollution control regulations.&rdquo;
""")
add("257", "edews", "44 Fed. Reg. 45751: Plant Closings Attributable to Environmental Regulations (August 3, 1979)", """
The 1979 request for information.
""")
add("257-4", "edews", "EPA Quarterly Summary Report, Economic Dislocation Early Warning System (July to September 1975)", """
A page of an actual quarterly report: a table of threatened employment losses listing each plant by name and county, the jobs at risk, the enforcement action, the probability of closing and EPA&rsquo;s comments. The sheet is scanned sideways.
""")
add("256-12", "edews", "EPA Region V Brochure on the Economic Dislocation Early Warning System (undated)", """
A public brochure from EPA&rsquo;s Chicago office explaining what EDEWS was and how to report to it. It reports that from January 1, 1971 to September 30, 1978, closings or curtailments at 128 plants had dislocated about 23,737 workers. The brochure is undated; the date shown is the date it was filed.
""")
add("257-5", "edews", "EPA Letter to Labor Secretary Marshall with the 1980 Second-Quarter EDEWS Report (December 3, 1980)", """
Seven closures, 5,340 jobs, &ldquo;extremely high, accounting for more than 17 percent of job losses identified since the first EDEWS report.&rdquo; Most came from two U.S. Steel plants in Youngstown, Ohio. EPA&rsquo;s own financial analysis suggested they would have closed anyway, but because environmental requirements may have affected the timing, EPA listed them as actual closures &ldquo;to be conservative.&rdquo;
""", True)
add("257-6", "edews", "EPA Letter to Labor Secretary Donovan with the 1980 Third-Quarter EDEWS Report (April 30, 1981)", """
Four closures, 1,890 jobs. The letter restates the program&rsquo;s purpose: alerting Labor, the Small Business Administration and the Economic Development Administration to plants and workers who may need help.
""")
add("257-7", "edews", "EPA Letter to Labor Secretary Donovan with the 1981 First-Quarter EDEWS Report (July 20, 1981)", """
One curtailment: 70 jobs at Synthane Taylor Corporation in Pennsylvania.
""")
add("257-8", "edews", "EPA Letter to Labor Secretary Donovan with the 1981 Second-Quarter EDEWS Report (October 13, 1981)", """
Two threatened closures involving 119 jobs, at a Virginia food processor and a Maine metal finisher, with EPA&rsquo;s plant-by-plant assessment of each and notice to federal and state assistance agencies. The table of contents gives December 4, 1981, a library stamp; the letter is dated October 13.
""")
add("257-9", "edews", "EPA Letter to Labor Secretary Donovan with the 1981 Third-Quarter EDEWS Report (January 25, 1982)", """
No new closures or curtailments that quarter. The table of contents gives April 16, 1982, a library stamp; the letter is dated January 25.
""")
add("257-10", "edews", "EPA Letter to Labor Secretary Donovan with the 1982 Second-Quarter EDEWS Report (November 22, 1982)", """
American Brick&rsquo;s Chicago plant did not reopen because it had not met its consent decree, affecting 135 jobs. The cumulative summary: since 1971 EPA had identified 154 plant closures involving 32,749 jobs partly related to environmental requirements.
""")
add("257-11", "edews", "EPA Letter to Labor Secretary Donovan with the 1982 Third-Quarter EDEWS Report (January 14, 1983)", """
Two threatened closings: the sinter plant at U.S. Steel&rsquo;s Fairless Works in Pennsylvania (185 jobs) and Shenango&rsquo;s iron and coke plant in Pittsburgh (200 jobs).
""")
add("257-12", "edews", "EPA Letter to Labor Secretary Donovan with the 1982 Fourth-Quarter EDEWS Report (undated)", """
National Steel closed a sinter plant in Weirton, West Virginia, rather than spend the $16.5 million needed for pollution abatement, laying off 150 workers. The letter is undated; the date shown is the date it was filed.
""")
add("257-13", "edews", "48 Fed. Reg. 20796: EDEWS Information Collection Submitted to OMB (May 9, 1983)", """
EPA&rsquo;s notice that it would collect quarterly information on actual and threatened closings to &ldquo;evaluate the effects of these requirements on potential loss/shifts of employment,&rdquo; the words of Section 321(a). The table of contents dates this 1973; volume 48 is 1983, and the page is dated May 9.
""")
add("257-14", "edews", "48 Fed. Reg. 47059: OMB Clearance of the EDEWS Information Collection (October 17, 1983)", """
The notice that OMB cleared the EDEWS collection on July 6, 1983 (OMB No. 2010-0007).
""")
add("259", "edews", "OMB Information Collection Record for EDEWS", """
The government&rsquo;s own record of the EDEWS information collection. Its abstract says the quarterly reports from state and local officials were &ldquo;required by the Clean Air Act to conduct continuing evaluations of the effects of environmental requirements on employment.&rdquo; The approval expired July 31, 1986. In this case EPA could not say when or why the program ended.
""", True)
add("263-2", "edews", "EPA Request to GSA for Authority to Dispose of Records (July 31, 1975)", """
A records schedule for EPA&rsquo;s Office of Planning and Evaluation. It lists the &ldquo;Economic Dislocation (Early Warning) Report,&rdquo; a quarterly report giving Labor advance warning of &ldquo;actual and potential job losses resulting from environmental regulations,&rdquo; with plant names, jobs lost and the cost of compliance.
""")
add("259-2", "edews", "EPA Science Advisory Board, &ldquo;Economics in EPA&rdquo; (July 22, 1980)", """
The Science Advisory Board&rsquo;s review of economic analysis at EPA, including the early warning system and the quarterly reports to the Secretary of Labor, which it treated as a regular part of the agency&rsquo;s economic work.
""")

# ---------------------------------------------------------------- history
add("256-5", "history", "Senate Hearings, &ldquo;Economic Dislocation Resulting from Environmental Controls&rdquo; (May 17, 18 and June 28, 1971)", """
Senator Jennings Randolph of West Virginia chaired the Public Works Committee, and Senator Muskie&rsquo;s air and water subcommittee held these hearings. Ralph Nader opened the testimony with lawyers who had been fighting pollution from Union Carbide&rsquo;s plants in West Virginia. Nader proposed that EPA be required to investigate plant closings blamed on pollution rules, the proposal Congress later wrote into five statutes.
""", True)
add("256-6", "history", "Congressional Record, House: the Ford Amendment (March 29, 1972)", """
Representative William D. Ford offered the amendment that became the Clean Water Act&rsquo;s employment-effects provision, the model for Section 321: the Administrator &ldquo;shall conduct continuing evaluations of potential loss or shifts of employment.&rdquo;
""")
add("256-7", "history", "H.R. Rep. No. 92-1465: Conference Report on the Federal Water Pollution Control Act Amendments of 1972", """
The conference report on the Clean Water Act, which kept the employment-effects provision.
""")
add("256-9", "history", "H.R. Rep. No. 94-1742: Conference Report on the Clean Air Act Amendments of 1976 (excerpts)", """
The 1976 conference report on Clean Air Act amendments that died at the end of that Congress. The 1977 amendments picked up where it left off.
""")
add("256-8", "history", "H.R. Rep. No. 95-294: Clean Air Act Amendments of 1977 (excerpts)", """
The House committee report on the 1977 amendments. Its section on &ldquo;employment effects&rdquo; describes the long dispute over whether the Act or other factors caused plant shutdowns, including charges of &ldquo;environmental blackmail,&rdquo; and explains the provision that became Section 321.
""")
add("256-10", "history", "H.R. Rep. No. 95-564: Conference Report on the Clean Air Act Amendments of 1977 (excerpts)", """
The conference report on the bill that enacted Section 321.
""")
add("257-1", "history", "Senate Appropriations Hearings on FY1978 Supplemental Appropriations, H.R. 9375 (1977, excerpts)", """
EPA&rsquo;s written answers to the Senate Appropriations Committee, including a description of how the Economic Dislocation Early Warning System worked through EPA&rsquo;s regional offices.
""")
add("257-2", "history", "House Small Business Subcommittee Hearings on the Small Business Impact Bill, H.R. 7739 and H.R. 10632 (May 23, June 13, July 18 and September 27, 1978, excerpts)", """
EPA testified that the early warning system had been working since 1971 to identify &ldquo;at the earliest possible time plants which may be forced to close,&rdquo; and that it erred on the side of counting a plant as a casualty.
""")
add("257-3", "history", "House Small Business Subcommittee Hearings on SBA Assistance to Meet Pollution Standards (May 20 to July 18, 1975, excerpts)", """
Hearings on loans to help small businesses meet pollution rules, with EPA&rsquo;s report to Congress on the economic effects of its programs, including plant closings to date.
""")

# ---------------------------------------------------------------- experts
add("256-11", "experts", "Expert Report of Anne E. Smith (April 25, 2016)", """
Dr. Smith, an economist at NERA, worked in EPA&rsquo;s Office of Policy Planning and Evaluation from 1977 to 1979, the years Section 321(a) was enacted. She described the system EPA ran then, said her job there amounted to meeting the Section 321(a) requirement, laid out the elements of a working system, and concluded that the regulatory impact analyses EPA relied on did not meet them.
""", True)
add("260", "experts", "Expert Report of Jeffrey R. Holmstead (April 25, 2016)", """
Holmstead ran EPA&rsquo;s air office from 2001 to 2005. He addressed the history of Section 321(a), the series of rules aimed at coal-fired power plants, and the value of evaluations from EPA itself. An evaluation by EPA finding that workers had lost their jobs because of its rules, he wrote, would be credible as an &ldquo;admission against interest&rdquo; and &ldquo;a powerful tool in regulatory advocacy and congressional oversight.&rdquo;
""", True)
add("261", "experts", "Expert Report of Timothy J. Considine (April 25, 2016)", """
Professor Considine of the University of Wyoming analyzed the losses and shifts of employment in the coal industry from environmental regulation.
""")
add("256-2", "experts", "Expert Report of John Deskins (April 25, 2016)", """
Professor Deskins, director of West Virginia University&rsquo;s Bureau of Business &amp; Economic Research, concluded that the decline in coal production since 2008 cannot be explained by exports or cheap natural gas alone, and that EPA&rsquo;s rules are also an important cause. He also addressed what coal job losses do to the surrounding community and how information helps policymaking.
""")
add("285-1", "experts", "Declaration of Anne E. Smith (September 13, 2016)", """
Dr. Smith&rsquo;s declaration adopting her report, with the materials she relied on attached. In the appendix it runs across Volumes V and VI; here it is one file.
""")
add("285-2", "experts", "Declaration of Timothy J. Considine (September 13, 2016)", """
Professor Considine&rsquo;s declaration adopting his report, with attachments.
""")
add("285-3", "experts", "Declaration of John Deskins (September 13, 2016)", """
Professor Deskins&rsquo;s declaration adopting his report, with attachments, including his deposition. In the appendix it runs across Volumes VI and VII; here it is one file.
""")
add("285-4", "experts", "Declaration of Jeffrey R. Holmstead (September 14, 2016)", """
Holmstead&rsquo;s declaration adopting his report, with attachments.
""")

# ---------------------------------------------------------------- discovery
add("61-1", "discovery", "Plaintiffs&rsquo; First Set of Discovery Requests to EPA (December 2, 2014)", """
Our interrogatories, document requests and requests for admission. The court later ordered EPA to answer them in full.
""")
add("61-3", "discovery", "United States&rsquo; Initial Disclosures (undated)", """
EPA&rsquo;s list of witnesses and documents. Undated; the date shown is the date it was filed.
""")
add("148-5", "discovery", "Declaration of BethAnne Walinskas, DOJ Litigation Support (October 16, 2015)", """
A Justice Department declaration on the size of the document review behind EPA&rsquo;s production.
""")
add("148-6", "discovery", "Declaration of Sara Hertz Wu, EPA Region 7 (October 16, 2015)", """
An EPA lawyer&rsquo;s declaration on the review effort: about $1 million in contract attorneys and some 90 contract reviewers working through documents for privilege.
""")
add("259-3", "discovery", "United States&rsquo; Response to Plaintiffs&rsquo; Second Set of Discovery Requests (October 19, 2015)", """
EPA&rsquo;s answers include the concession Judge Bailey quoted: EPA &ldquo;did not interpret Section 321(a) as imposing a non-discretionary duty until this Court so held on September 16, 2014,&rdquo; and none of the documents it relied on &ldquo;were prepared explicitly for that purpose or labeled as Section 321(a) evaluations.&rdquo;
""", True)
add("260-12", "discovery", "Plaintiffs&rsquo; Answers to the United States&rsquo; First Set of Discovery Requests (excerpts, undated)", """
The companies&rsquo; answers, including why they were harmed by EPA&rsquo;s failure to produce the information Section 321(a) requires. Undated; the date shown is the date it was filed.
""")
add("259-1", "discovery", "Deposition of Ann Ferris, EPA (November 4, 2015, excerpts filed at summary judgment)", """
I took this deposition. Dr. Ferris, an economist at EPA&rsquo;s National Center for Environmental Economics, testified that the Bureau of Labor Statistics&rsquo; mass layoff program had lost its funding, which as a labor economist she found disappointing, and that, as she understood it, the early warning system rested on an analysis of the financial information of the firms that claimed threatened closures.
""", True)
add("297-7", "discovery", "Deposition of Ann Ferris, EPA (November 4, 2015, excerpts filed with the compliance-plan response)", """
More of the same deposition. Shown an old report of plant closings, Dr. Ferris said she knew of no current EPA program producing similar data, and that &ldquo;if this data were available again, the methodology that was used previously could be reasonably applied.&rdquo; She also agreed it was &ldquo;potentially significant&rdquo; that EPA&rsquo;s 2010 economic guidelines dropped the financial-analysis method earlier editions had described. The table of contents dates this deposition 2016; it was 2015.
""", True)
add("256-3", "discovery", "EPA Rule 30(b)(6) Deposition, James DeMocker (August 10, 2016, excerpts)", """
EPA&rsquo;s designated witness, questioned by John Lazzaretti. Asked whether EPA had investigated whether any plant had closed, or any layoff occurred, because of the utility MACT, the transport rule or the power-plant carbon standards, he answered again and again: &ldquo;Not that I&rsquo;m aware of,&rdquo; and &ldquo;No, not to my knowledge.&rdquo; Asked to name one facility EPA had investigated to see whether it closed because of the power-plant carbon standards, he answered: &ldquo;No.&rdquo;
""", True)
add("263", "discovery", "Deposition of Charles D. Kolstad (June 8, 2016, excerpts)", """
I took this deposition of EPA&rsquo;s expert economist, which Judge Bailey cited in both the summary-judgment opinion and the final order. The <a href="../../../documents/2016-06-08-murray-energy-v-mccarthy-kolstad-deposition/">full transcript</a>, with my account of it, is on the case page.
""", True)
add("262-6", "discovery", "Deposition of Robert E. Murray (March 31, 2016, excerpts)", """
EPA questioned Murray Energy&rsquo;s founder about the company&rsquo;s business decisions, including its deal for Foresight Energy.
""")
add("260-14", "discovery", "Video Deposition of Ryan Murray (April 7, 2016, excerpts)", """
EPA&rsquo;s questioning of Ryan Murray on the company&rsquo;s purchase of Consolidation Coal&rsquo;s mines in 2013, when the coal market was already depressed.
""")
add("262-5", "discovery", "Deposition of Michael Carey (March 29, 2016, excerpts)", """
EPA questioned Murray Energy&rsquo;s vice president of government affairs about the companies&rsquo; disclosures and what a Section 321(a) evaluation would show.
""")
add("262-4", "discovery", "Deposition of Paul B. Piccolini (March 30, 2016, excerpts)", """
EPA questioned a Murray Energy executive about his understanding of Section 321. The table of contents spells his name &ldquo;Piccoline&rdquo; and dates the deposition May 30; it was March 30.
""")
add("285-5", "discovery", "Deposition of Anne E. Smith (June 3, 2016, excerpts)", """
EPA&rsquo;s questioning of Dr. Smith.
""")
add("285-6", "discovery", "Deposition of Timothy Considine (May 26, 2016, excerpts)", """
EPA&rsquo;s questioning of Professor Considine.
""")
add("285-7", "discovery", "Deposition of John Deskins (May 25, 2016, excerpts)", """
EPA&rsquo;s questioning of Professor Deskins, taken in the federal courthouse in Wheeling.
""")
add("285-8", "discovery", "Deposition of Jeffrey R. Holmstead (July 7, 2016, excerpts)", """
EPA&rsquo;s questioning of Holmstead.
""")

# ---------------------------------------------------------------- filings
add("256-4", "filings", "Murray Energy&rsquo;s 60-Day Notice of Intent to File a Clean Air Act Citizen Suit (January 21, 2014)", """
The notice letter to Administrator McCarthy that started the case: EPA had failed to carry out its nondiscretionary duty under Section 321. EPA never answered.
""")
add("31", "filings", "Murray Energy&rsquo;s Amended Complaint (May 23, 2014)", """
The operative complaint of Murray Energy and eleven affiliates, seeking a declaration that EPA was violating Section 321(a) and an order compelling it to act.
""")
add("54", "filings", "Report of the Parties&rsquo; Rule 26(f) Planning Meeting (October 31, 2014)", """
The parties&rsquo; joint report on discovery and scheduling, including EPA&rsquo;s early push to decide the case on summary judgment before discovery.
""")
add("54-1", "filings", "Stipulated Protective Order Regarding Confidential Documents (October 31, 2014)", """
The parties&rsquo; agreed order for handling confidential documents.
""")
add("166", "filings", "Amended Stipulated Protective Order Regarding Confidential Documents (November 20, 2015)", """
The amended version of the protective order.
""")
add("85", "filings", "Plaintiffs&rsquo; Response in Opposition to EPA&rsquo;s Motion for Summary Judgment (May 4, 2015)", """
Our answer to EPA&rsquo;s first motion for summary judgment, filed before discovery closed. We argued that genuine issues of fact remained and that EPA had never identified any Section 321(a) evaluations that a court could review or Congress could read. The court held EPA&rsquo;s motion in abeyance and ordered discovery.
""")
add("224", "filings", "Plaintiffs&rsquo; Memorandum Supporting the Motion for In Camera Review and to Compel (May 31, 2016, redacted)", """
EPA withheld or redacted more than 64,000 documents as deliberative. This motion asked the court to review some of them and compel production, pointing to what EPA had told the Fourth Circuit to stop the McCarthy deposition, including that it was &ldquo;utterly inconceivable&rdquo; her testimony could be relevant. Much of the public version is redacted.
""")
add("224-1", "filings", "Exhibits to the In Camera Review Motion, Including the McCabe Privilege Declaration (May 31, 2016, redacted)", """
The public exhibits: Janet McCabe&rsquo;s declaration asserting the deliberative process privilege, excerpts of EPA&rsquo;s privilege log, a fully redacted August 10, 2010 McCarthy email titled &ldquo;Jobs Analysis,&rdquo; EPA&rsquo;s second mandamus petition, and correspondence between counsel. Many exhibits were filed under seal and appear only as cover sheets.
""")
add("296", "filings", "EPA&rsquo;s Response to the October 17, 2016 Order Requiring a Section 321(a) Compliance Plan (October 31, 2016)", """
Ordered to submit a plan and schedule in fourteen days, EPA proposed to ask its Science Advisory Board for advice on methodology, a process that would take about two years before EPA could begin. Judge Bailey later called this response &ldquo;wholly insufficient.&rdquo;
""", True)
add("297", "filings", "Plaintiffs&rsquo; Response to EPA&rsquo;s Proposed Compliance Plan and Schedule (November 14, 2016, redacted)", """
&ldquo;This Court ordered EPA to provide a plan and schedule for compliance with &sect; 321(a) of the Clean Air Act within two weeks. Instead, EPA proposes to spend the next two years thinking about economics in general.&rdquo; We asked for a specific injunction. The exhibits to this filing include the internal EPA emails in the &ldquo;Inside EPA&rdquo; section above.
""")
add("300", "filings", "Motion of Mon Valley Clean Air Coalition et al. to Intervene in Support of EPA (December 14, 2016)", """
Three West Virginia environmental groups moved to intervene after judgment.
""")
add("300-1", "filings", "Memorandum Supporting the Motion to Intervene (December 14, 2016)", """
The groups argued they had an interest in defending coal-plant regulations and in &ldquo;preventing the use of Section 321(a) to interfere with existing or future regulations.&rdquo;
""")
add("300-2", "filings", "Declaration of Paul Corbit Brown Supporting Intervention (December 13, 2016)", """
A Fayette County photographer who lives near Kayford Mountain described the effects of mountaintop removal mining on his community.
""")
add("311", "filings", "Defendant-Intervenors&rsquo; Answer to the Amended Complaint (January 4, 2017)", """
The environmental groups&rsquo; answer, filed while their motion to intervene was pending.
""")
add("303", "filings", "EPA&rsquo;s Notice of Appeal of the Summary Judgment Order (December 16, 2016)", """
EPA appealed the October 17 opinion (No. 16-2432).
""")
add("316", "filings", "Defendant-Intervenors&rsquo; Notice of Appeal (January 20, 2017)", """
The groups appealed the denial of intervention (No. 17-1093).
""")
add("319", "filings", "Plaintiffs&rsquo; Motion for Attorney Fees Under Clean Air Act Section 304(d) (January 25, 2017)", """
The companies&rsquo; motion for costs and fees as prevailing parties.
""")
add("322", "filings", "EPA&rsquo;s Notice of Appeal of the Final Order (February 3, 2017)", """
Filed in the name of the new Acting Administrator, Catherine McCabe (No. 17-1170).
""")
add("docket", "filings", "District Court Docket Sheet, No. 5:14-cv-00039 (as of February 17, 2017)", """
The full docket of the case in the Northern District of West Virginia, from the March 24, 2014 complaint to the appeals.
""")
add("312", "filings", "Status Conference Transcript (December 15, 2016)", """
The remedy hearing in Wheeling, where I argued for the first time before a federal trial judge. The case page tells the story and shows the pages.
""", True)

# ---------------------------------------------------------------- policy
add("259-4", "policy", "President-elect Obama&rsquo;s Remarks Announcing His Energy and Environment Team (December 15, 2008)", """
The President-elect introduced Lisa Jackson and the rest of his team, promising they were ready to &ldquo;help transform our economy.&rdquo;
""")
add("259-5", "policy", "EPA News Release: Administrator Jackson&rsquo;s Memo to All EPA Employees (January 12, 2010)", """
Jackson&rsquo;s seven priorities for the agency, beginning with &ldquo;Taking Action on Climate Change&rdquo; and greenhouse gas rules for power plants.
""")
add("259-6", "policy", "75 Fed. Reg. 45210: The Proposed Transport Rule (August 2, 2010, excerpts)", """
EPA&rsquo;s proposal of the rule later finalized as the Cross-State Air Pollution Rule, one of the power-sector rules at issue.
""")
add("261-9", "policy", "EPA Guidelines for Preparing Economic Analyses (September 2000, excerpts)", """
The 2000 edition of EPA&rsquo;s guidance to its economists, with sections on impacts on employment and on profitability and plant closures.
""")
add("262", "policy", "EPA Guidelines for Preparing Economic Analyses (December 17, 2010, excerpts)", """
The 2010 edition. Dr. Ferris agreed it no longer described the financial analysis of plant closures that earlier editions had.
""")
add("205-59", "policy", "EPA Regulatory Impact Analysis for the Brick and Structural Clay Products NESHAP (July 2015, excerpts)", """
The employment chapter of a 2015 regulatory impact analysis, the kind of document EPA said satisfied Section 321(a). It estimates labor hours and the number of employees who may need to retrain or relocate. The appendix table of contents calls this the 2010 Portland cement analysis; the document is the 2015 brick and clay analysis.
""")
add("297-8", "policy", "Supreme Court Order Staying the Clean Power Plan, No. 15A778 (February 9, 2016)", """
The order in <i>Murray Energy Corp. v. EPA</i> staying the Clean Power Plan pending review, filed here as an exhibit. I worked on the stay application; the <a href="../../clean-power-plan/">Clean Power Plan page</a> tells that story.
""")

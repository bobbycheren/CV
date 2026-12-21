"""The Section 321 jobs litigation page (filings/section-321-jobs-case/).

Every date, count, name and quotation here was checked against a filing the
site hosts: the plaintiffs' Fourth Circuit brief, the two mandamus responses,
the Kolstad deposition, the remedy hearing transcript, and the Fourth Circuit
appendix documents on the Section 321(a) Case Documents page. Excerpt pictures are
rendered by excerpts.py from those PDFs; highlights land only on words in each
PDF's own text layer or, for scanned appendix pages ("ocr": True), on words
Tesseract reads from the page image.
"""

PATH = "filings/section-321-jobs-case/"
TITLE = "The Section 321 Jobs Case, 2014 to 2018"
DESC = ("A history of Murray Energy v. McCarthy, the Clean Air Act citizen suit that asked a federal court to make EPA "
        "count the jobs its rules cost under Section 321(a), with page images of the briefs, the Kolstad deposition and "
        "the remedy hearing, and Robert D. (Bobby) Cheren's role at each stage.")

PUBLISHED = "2026-12-16"
IMAGE = "assets/jobs/social.jpg"

MATTERS = ["tr11", "ap08", "wr1", "wr2"]
LINK_TEXT = "Learn more about the Section 321 jobs case"

BR = "pdf/briefs/2017-04-11-murray-energy-v-epa-fourth-circuit-appellee-brief.pdf"
DEP = "pdf/depositions/2016-06-08-murray-energy-v-mccarthy-kolstad-deposition.pdf"
HR = "pdf/hearings/2016-12-15-murray-energy-v-mccarthy-remedy-hearing.pdf"
M = 100  # transcript line numbers sit left of this x position
# Fourth Circuit appendix documents, by district-court ECF number (see jobs_docs.py).
import json as _json, os as _os
A = {x["key"]: x["pdf"] for x in _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "jobs_docs.json")))}

EXCERPTS = [
    {"key": "brief-cover", "pdf": BR, "page": 1, "highlight": ["Robert D. Cheren"], "crop": "full"},
    {"key": "nader", "pdf": BR, "page": 14,
     "highlight": ["require EPA “to investigate every plant closing or threat of plant closing” that"], "above": 120, "below": 60},
    {"key": "edews", "pdf": BR, "page": 16,
     "highlight": ["When 140 workers at a Kentucky coal company lost their jobs, for",
                   "a layoff of 280 workers at a plant in Virginia",
                   "a layoff of 300 workers at a chemical"], "above": 40, "below": 60},
    {"key": "no-studies", "pdf": BR, "page": 18,
     "highlight": ["“when and why the program", "ended.” App.951.",
                   "it “has not conducted any studies or evaluations under Section 321(a).”"], "above": 40, "below": 40},
    {"key": "transform", "pdf": BR, "page": 19,
     "highlight": ["“strategy” designed to “transform how we produce and use energy throughout", "the economy.”"],
     "above": 50, "below": 30},
    {"key": "push-back", "pdf": BR, "page": 20,
     "highlight": ["“retire six older coal-fired", "power plants located in Ohio, Pennsylvania, and Maryland",
                   "EPA directed its communications staff to prepare “to push", "back very hard”",
                   "talking points to use as a “rebuttal to this outrageous press release.”"], "above": 30, "below": 20},
    {"key": "pr-scam", "pdf": BR, "page": 21,
     "highlight": ["used an alias account to direct her deputies to “push back on” what she",
                   "characterized as a “PR scam”", "effort to “mount” a “counter offensive”",
                   "against the purported “myth”"], "above": 50, "below": 40},
    {"key": "not-investigating", "pdf": BR, "page": 25,
     "highlight": ["“is not investigating power plant and mine closures and", "worker dislocations resulting from”",
                   "“on an ongoing basis.”"], "above": 40, "below": 30},
    {"key": "irresponsible", "pdf": BR, "page": 27,
     "highlight": ["“thinks it is bad to make worker dislocations known to the",
                   "public and bad policy for regulators to look at worker dislocations in making",
                   "321(a) would be irresponsible.”"], "above": 40, "below": 30},
    {"key": "powerful-tool", "pdf": BR, "page": 32,
     "highlight": ["such a “powerful tool” for", "“[t]his is probably why EPA has refused” to comply."],
     "above": 40, "below": 8},
    {"key": "kolstad-workers-158", "pdf": DEP, "page": 156, "margin": M,
     "highlight": ["What about to the", "individual workers, do you think they would appreciate", "the opportunity to know as early as possible there is"],
     "above": 110, "below": 20},
    {"key": "kolstad-workers-159", "pdf": DEP, "page": 157, "margin": M,
     "highlight": ['a threat to the power plant to whom they are captive', "and that their particular power plant doesn't have an", 'alternative customer and, therefore, if the EPA', 'regulation causes that power plant to close they are', 'going to lose their jobs, their house values are going', 'to go to zero, and then maybe they want to go to', 'Washington, D.C., and talk to their member of Congress', 'and pick up a sign and do something about it rather', 'than just whistle past the graveyard?', 'Is that one of', 'the pluses of knowing?', "That's probably a plus of knowing, at", "least from the miner's point of view.", "But the", "negative, if you're an employee, job security -- well,", "we've all run into cases where the employees' morale", 'really goes down when there is hints of closing or', "their job is not so secure.", "So that's a minus.", 'there are pluses and minuses, as I said.'], "above": 30, "below": 30},
    {"key": "kolstad-d-or-f", "pdf": DEP, "page": 173, "margin": M,
     "highlight": ["I didn't give them an F, I gave them a D,", "I thought.",
                   "You gave them an F, but we'll get to that."], "above": 60, "below": 40},
    {"key": "kolstad-f", "pdf": DEP, "page": 176, "margin": M,
     "highlight": ["\"If I were grading this, I would give it", "an F.\"",
                   "\"Furthermore, I would want to encourage", "the student to work harder on the next assignment.\"",
                   "It's pretty tongue in cheek?"], "above": 30, "below": 20},
    {"key": "kolstad-purpose-200", "pdf": DEP, "page": 177, "margin": M,
     "highlight": ["Based on your review, can you recall what you believed the purpose of the study was?",
                   "That is not obvious from my review.",
                   "\"Fisher International was asked to quantify the likely impact of potential new air pollution control regulations on employment in US pulp and paper mills by estimating how many mills would be in jeopardy of closing if they had to comply with the relevant new air regulations.\""],
     "above": 40, "below": 40},
    {"key": "kolstad-purpose-201", "pdf": DEP, "page": 178, "margin": M,
     "highlight": ["At risk of closing.", "Does it mean projected to close?",
                   "if you read the study and you said I'm going to evaluate this as if it's projected closures, I could see a big red F.",
                   "But if you read this as estimating", "how many mills would be in jeopardy of closing, I'm not really understanding the grade that you gave this paper.",
                   "whether you were looking at this as projected closings or at-risk plant identification?"],
     "above": 30, "below": 30},
    {"key": "kolstad-student", "pdf": DEP, "page": 179, "margin": M,
     "highlight": ["coming to my office after they got an F, trying to", "parse why in the world I would give them an F.",
                   "Is it possible you missed that word \"by\"?"], "above": 40, "below": 40},
    {"key": "kolstad-incomplete", "pdf": DEP, "page": 185, "margin": M,
     "highlight": ["didn't know that NRDC would pay you $2,000 to comment",
                   "gave it an incomplete, which wasn't one of the grade", "options that I was given."],
     "above": 50, "below": 20},
    {"key": "kolstad-bad-grades", "pdf": DEP, "page": 188, "margin": M,
     "highlight": ["I've gotten a few bad", "grades in my day.", "I doubt that.", "Usually I would have gotten them if I",
                   "didn't do what I was told to do."], "above": 30, "below": 50},
    {"key": "kolstad-embarrassing", "pdf": DEP, "page": 195, "margin": M,
     "highlight": ["Did you know that NRDC", "issued a press release and said that you gave the",
                   "Fisher study an embarrassing grade?"], "above": 30, "below": 30},
    {"key": "kolstad-cited-recall", "pdf": DEP, "page": 83, "margin": M,
     "highlight": ["I don't recall seeing anything about", "investigating threatened plant closures in the",
                   "DeMocker exhibits."], "above": 60, "below": 30},
    {"key": "kolstad-cited-fte-62", "pdf": DEP, "page": 60, "margin": M,
     "highlight": ["So if I want to know how many people are", "going to be involuntarily terminated, would FTE",
                   "numbers like those you found in EPA's documents answer", "that question?"], "above": 70, "below": 20},
    {"key": "kolstad-cited-fte-63", "pdf": DEP, "page": 61, "margin": M,
     "highlight": ["No, they would not answer that question.", "They don't answer the question how many",
                   "people are going to involuntarily terminate as a", "result of EPA actions?", "That's correct."],
     "above": 20, "below": 30},
    {"key": "kolstad-cited-sab", "pdf": DEP, "page": 225, "margin": M,
     "highlight": ["although I think that, strictly speaking, this is an", "important document, and probably things like that",
                   "should be cleared with the SAB."], "above": 40, "below": 40},
    {"key": "kolstad-cited-public-interest", "pdf": DEP, "page": 260, "margin": M,
     "highlight": ["would say that I really don't think that serves the", "public interest.", "It will take manpower,",
                   "and to very questionable ends."], "above": 70, "below": 20},
    {"key": "kolstad-cited-study", "pdf": DEP, "page": 261, "margin": M,
     "highlight": ["I think the judge could ask for a study", "of which mines were impacted by closed power plants."],
     "above": 90, "below": 60},
    {"key": "kolstad-cited-purpose", "pdf": DEP, "page": 262, "margin": M,
     "highlight": ["could order a report.", "It's beyond my expertise. I don't really see a purpose."],
     "above": 60, "below": 30},
    {"key": "kolstad-cited-public-record", "pdf": DEP, "page": 124, "margin": M,
     "highlight": ["You could -- we certainly know which", "plants have closed, that's public record.",
                   "you could go back and you could get a", "better idea of the reasons for the closure",
                   "It may be that they filed documents", "with the PUC in their jurisdiction"], "above": 40, "below": 40},
    {"key": "hearing-reports", "pdf": HR, "page": 25, "margin": M,
     "highlight": ["But if Your Honor would like a copy of", "Dr. McGartland's report or Dr. Kolstad's, I am happy to provide them."], "above": 180, "below": 60},
    {"key": "hearing-cheren", "pdf": HR, "page": 27, "margin": M,
     "highlight": ["I'll let my colleague, Mr. Cheren,", "address those.", "I'll be brief, Your Honor.",
                   "And I would emphasize the Court should rely on", "Kolstad, because their expert in his deposition said they can",
                   "do this."], "crop": "full"},
    {"key": "hearing-finance", "pdf": HR, "page": 28, "margin": M,
     "highlight": ["this is Finance 101, it's not rocket science.", "I would just note that we disagree",
                   "entirely with everything Mr. Cheren just said.", "That's pretty much been the fact",
                   "throughout this case."], "above": 170, "below": 30},
    # Appendix documents. Scanned pages are read with OCR ("ocr": True).
 {"key":"ferris-268","pdf":A["259-1"],"page":3,"margin":110,"highlight":["Do you know what happened to the mass","layoffs statistics program?","they were no longer being","funded and could not continue to collect the","Was that disappointing as a labor economist?","Yes. Personally as a","labor economist, more data availability is","generally better.","Would reinstating the economic dislocation","early warning system pick up some of that slack?"],"above":40,"below":30},
 {"key":"ferris-270","pdf":A["259-1"],"page":5,"margin":110,"highlight":["there was an underlying analysis done of the","financial information from the firms that","claimed threatened plant closures or job","loss,"],"above":200,"below":60},
 {"key":"ferris-105","pdf":A["297-7"],"page":7,"ocr":True,"margin":110,"highlight":["To your knowledge, does EPA have the","capacity to identify plant closings that it causes?"],"above":60,"below":140},
 {"key":"ferris-106","pdf":A["297-7"],"page":8,"ocr":True,"margin":110,"highlight":["would be unable to identify plant closings today that","My personal opinion","would be that if this data were available","again, the methodology that was used","previously could be reasonably","applied."],"above":40,"below":40},
 {"key":"ferris-229","pdf":A["297-7"],"page":12,"ocr":True,"margin":110,"highlight":["Is that significant?","potentially significant in the sense","that it was previously identified as a","methodology and isn't identified as a","methodology in the 2010 document."],"above":50,"below":30},
 {"key":"mccarthy-order-137","pdf":A["164"],"page":18,"ocr":True,"highlight":["The fair reading of these statements, many of which were made by Administrator","McCarthy, is that the EPA has never made any evaluations of job losses under § 321(a).","This is directly contrary to the position of the EPA in this case."],"above":40,"below":200},
 {"key":"mccarthy-order-138","pdf":A["164"],"page":19,"ocr":True,"highlight":["the dichotomy in positions constitutes","extraordinary circumstances,","McCarthy may not be taken prior to December 4, 2015."],"above":30,"below":6},
 {"key":"gilfillan-email","pdf":A["297-12"],"page":2,"ocr":True,"highlight":["We need to be ready to push back very","hard on this.","will retire six older coal-fired power plants located in Ohio,","The decision to close the plants is based on the U S. Environmental"],"above":90,"below":30},
 {"key":"windsor-email","pdf":A["297-11"],"page":2,"ocr":True,"highlight":["should all use the limited opportunities we do have to push back on this latest","PR scam."],"above":90,"below":15},
 {"key":"perciasepe-email-1","pdf":A["297-10"],"page":2,"ocr":True,"highlight":["note that the AG of VA was at CPAC this weekend doing his Employment Prvention Agency"],"above":40,"below":50},
 {"key":"perciasepe-email-2","pdf":A["297-10"],"page":3,"ocr":True,"highlight":["Are we ina position to mount any counter offensive on this myth?"],"above":20,"below":60},
 {"key":"weirton-1982","pdf":A["257-12"],"page":2,"ocr":True,"highlight":["National Steel Corporation closed a","sinter plant division in Weirton, West Virginia, rather than meet","the $16.5 million necessary for pollution abatement, thereby","laying otf 150 employees."],"above":200,"below":40},
 {"key":"mckinley-hearing","pdf":A["259-15"],"page":3,"margin":125,"highlight":["Do you think any of those mistakes have","led to a job loss?","I can’t answer that question.","--shows that job loss is not a","consequence of environmental rules."],"above":110,"below":20},
 {"key":"barton-letter","pdf":A["260-3"],"page":4,"ocr":True,"highlight":["EPA did not analyze the potential employment impacts of the proposed standards."],"pieces":[(60,606,560,662,3),(60,74,560,100)]},
]


def fig(key, href, cap, alt):
    return (f'<figure class="xcerpt"><a href="{href}"><img src="../../assets/jobs/{key}.webp" alt="{alt}" loading="lazy" decoding="async"></a>'
            f'<figcaption>{cap}</figcaption></figure>')


B = "../../" + BR
D = "../../" + DEP
H = "../../" + HR
P = "../../pdf/briefs/"
DT = "../../documents/2016-06-08-murray-energy-v-mccarthy-kolstad-deposition/"

BODY = f"""
<article class="history-page">
<h1>The Section 321 Jobs Case</h1>
<p class="lede">Section 321(a) of the Clean Air Act tells EPA to keep track of the jobs its rules cost. For three years, Murray Energy and its affiliates asked a federal court to make the agency do it. Judge John Preston Bailey ordered EPA to comply, and the Fourth Circuit vacated his order for lack of jurisdiction. The case was ultimately unsuccessful. Along the way it exposed a good deal of what went on inside EPA during what we called the &ldquo;war on coal.&rdquo;</p>
<p class="crosslink">Every document in the Fourth Circuit record, 113 in all, with a summary of each, the PDF and its full text: <a href="documents/">Section 321(a) Case Documents</a>.</p>

<aside class="role">
<p class="sub">My role</p>
<ul class="entries small">
<li>Defended, in the Fourth Circuit, the district court&rsquo;s order requiring EPA to produce more than 130,000 documents and to sit for depositions of key agency personnel (<i>In re McCarthy I</i>, 2015).</li>
<li>Defended the order allowing the deposition of the EPA Administrator (<i>In re McCarthy II</i>, 2015).</li>
<li>Took the depositions of the former director of EPA&rsquo;s Air Economics Group, an EPA economist, EPA&rsquo;s expert witness on economics, and the director of EPA&rsquo;s National Center for Environmental Economics (2015 and 2016).</li>
<li>Argued at the remedy hearing before Judge Bailey (December 15, 2016), my first time arguing before a federal trial judge.</li>
<li>Signed the plaintiffs&rsquo; brief defending Judge Bailey&rsquo;s order in the Fourth Circuit (2017).</li>
</ul>
</aside>

<h2>A promise to count the jobs</h2>
<p>At the start of modern environmental law, Congress took up a practical question: how would anyone know when a layoff or a plant shutdown was caused by a federal pollution rule? Ralph Nader proposed an answer. He asked Congress to require EPA &ldquo;to investigate every plant closing or threat of plant closing&rdquo; that the agency had reason to believe its rules, or a State&rsquo;s plan, had caused. Over the next decade Congress wrote his proposal into five statutes: the Clean Water Act, the Toxic Substances Control Act, the Solid Waste Disposal Act, the Clean Air Act and the Superfund law.</p>
{fig("nader", B + "#page=14", "Plaintiffs&rsquo; Fourth Circuit brief, page 3, on the Nader proposal.", "A page of the plaintiffs' brief with the Nader proposal highlighted")}
<p>The Clean Air Act&rsquo;s version is Section 321(a), 42 U.S.C. &sect; 7621(a):</p>
<blockquote>The Administrator shall conduct continuing evaluations of potential loss or shifts of employment which may result from the administration or enforcement of the provision of this chapter and applicable implementation plans, including where appropriate, investigating threatened plant closures or reductions in employment allegedly resulting from such administration or enforcement.</blockquote>
<p>As the Congressional Record put it &ldquo;[i]n simplest terms,&rdquo; EPA was to &ldquo;constantly monitor the economic effect on industry of pollution control rules.&rdquo; 118 Cong. Rec. 10,767 (1972). The House Report on the 1977 amendments described the duty as looking both ways, investigating threatened closures before they happened and evaluating actual closures after. H.R. Rep. No. 95-294, at 316&ndash;17 (1977).</p>
<p>EPA did the work for years. Its Economic Dislocation Early Warning System tracked threatened and actual layoffs and published the results every quarter. The reports were specific. When 140 workers at a Kentucky coal company lost their jobs, EPA found the local economy could not easily absorb the layoffs, because the company was the largest employer in the area. A layoff of 280 workers at a Virginia plant would hit a community already suffering from high unemployment. A layoff of 300 at a Texas chemical company mattered less, because some of the workers had chosen to retire early.</p>
{fig("edews", B + "#page=16", "Brief, page 5: three of EPA&rsquo;s own plant-by-plant evaluations.", "A page of the plaintiffs' brief describing EPA layoff evaluations in Kentucky, Virginia and Texas")}
<p>The evaluations did what Congress meant them to do. After EPA&rsquo;s reports confirmed that environmental requirements had hastened the closing of U.S. Steel&rsquo;s Ohio and McDonald Works in Youngstown, where 4,400 people lost their jobs, Congress passed the Steel Industry Compliance Extension Act of 1981 to give other steel plants more time.</p>
<p>The reports reached West Virginia too. In EPA&rsquo;s report for the last quarter of 1982, National Steel closed a sinter plant in Weirton rather than spend $16.5 million on pollution controls, and 150 people lost their jobs.</p>
{fig("weirton-1982", "../../" + A["257-12"] + "#page=2", "EPA&rsquo;s letter to the Secretary of Labor with its 1982 fourth-quarter report (App. 865).", "EPA letter reporting that National Steel closed a sinter plant in Weirton, West Virginia, laying off 150 employees")}

<h2>EPA stops counting</h2>
<p>At some point in the 1980s the program ended. EPA could not say &ldquo;when and why.&rdquo; Starting in 2009, members of Congress asked the agency again and again to do the evaluations. EPA admitted that it &ldquo;has not conducted any studies or evaluations under Section 321(a),&rdquo; and said that doing them would have &ldquo;limited utility.&rdquo; When the U.S. Chamber of Commerce asked under the Freedom of Information Act for every Section 321 report, EPA said it could not find any.</p>
{fig("no-studies", B + "#page=18", "Brief, page 7: the program ended, and EPA did not know when or why.", "A page of the plaintiffs' brief with EPA's admission that it has not conducted any Section 321(a) evaluations highlighted")}
<p>Sometimes the answer took one line. In 2010, Representative Joe Barton asked whether EPA had analyzed what its proposed ozone standard would do to jobs in manufacturing and construction.</p>
{fig("barton-letter", "../../" + A["260-3"] + "#page=3", "EPA&rsquo;s letter to Representative Barton, August 3, 2010 (App. 1058&ndash;59).", "EPA letter: EPA did not analyze the potential employment impacts of the proposed standards")}
<p>By 2015 the Administrator was answering herself. At a budget hearing, Representative David McKinley of Wheeling asked Gina McCarthy whether any of EPA&rsquo;s mistakes had led to a job loss.</p>
{fig("mckinley-hearing", "../../" + A["259-15"] + "#page=3", "House Energy and Commerce subcommittees, hearing on EPA&rsquo;s fiscal 2016 budget, February 25, 2015 (App. 1007).", "Hearing transcript: I can't answer that question; the data shows that job loss is not a consequence of environmental rules")}

<h2>The case</h2>
<p>Murray Energy and its affiliates sent EPA a notice of intent to sue on January 21, 2014. EPA never answered, and the companies filed a Clean Air Act citizen suit in the Northern District of West Virginia. The claim was simple: Section 321(a) imposes a nondiscretionary duty, and EPA was not performing it. It took nearly three years to get an order.</p>
<p>EPA lost its motions to dismiss. It then made an unusual offer. EPA identified a set of documents, 53 at first and 64 by the end, and asked the court to decide whether they satisfied Section 321(a). If they did not, EPA said, summary judgment should be entered against it. We never filed our own motion for summary judgment. We filed only an opposition to EPA&rsquo;s. On October 17, 2016, Judge Bailey took EPA up on its offer, found that &ldquo;[t]he documents cited do not evaluate loss and shifts in employment,&rdquo; and granted summary judgment to the plaintiffs.</p>
{fig("not-investigating", B + "#page=25", "Brief, page 14: EPA&rsquo;s own testimony that it was not investigating closures.", "A page of the plaintiffs' brief with EPA's testimony that it is not investigating power plant and mine closures highlighted")}

<h2>What Judge Bailey ordered</h2>
<p>Judge Bailey read Section 321(a) to require EPA to &ldquo;both track and monitor the effects of the Clean Air Act and its implementing regulations on employment, and evaluate the cause of specific job dislocations,&rdquo; down to a &ldquo;facility-and-community-specific at-risk assessment.&rdquo; He asked EPA for a plan and a schedule. EPA offered to propose a plan after two more years of research. In his final order of January 11, 2017, the judge called that response &ldquo;wholly insufficient&rdquo; and &ldquo;unacceptable,&rdquo; and found &ldquo;hostility on the part of the EPA to doing what is ordered by &sect; 321(a).&rdquo; <i>Murray Energy Corp. v. McCarthy</i>, 232 F. Supp. 3d 895 (N.D. W. Va. 2017).</p>
{fig("irresponsible", B + "#page=27", "Brief, page 16, quoting the final order.", "A page of the plaintiffs' brief quoting the district court's findings that EPA thinks it bad to make worker dislocations known")}
<p>The order required three things.</p>
<ul class="entries">
<li><b>A report by July 1, 2017:</b> EPA had to evaluate the jobs lost since it began planning and carrying out its utility strategy in 2009, identify the job losses that had happened or were still threatened, and assess what they meant for the workers and their communities.</li>
<li><b>A filing in 60 days:</b> EPA had to describe what it was doing to comply. The court later gave EPA two more months because of the change in Administrations.</li>
<li><b>Continuing evaluations:</b> within about a year, EPA had to show it had adopted measures to evaluate job losses on an ongoing basis.</li>
</ul>
<p>The court refused to go further. Citing Section 321(d), which says the section does not authorize EPA to modify or withdraw any requirement, Judge Bailey declined to stay coal regulations or bar new ones until EPA complied.</p>
<p>Even so, the evaluations would have mattered. Plaintiffs&rsquo; expert Jeff Holmstead, a former EPA Assistant Administrator, testified that evaluations from EPA itself would be such a &ldquo;powerful tool&rdquo; for communities, States and industry that &ldquo;[t]his is probably why EPA has refused&rdquo; to do them.</p>
{fig("powerful-tool", B + "#page=32", "Brief, page 21.", "A page of the plaintiffs' brief quoting Jeff Holmstead that the evaluations would be a powerful tool")}
<p>EPA appealed, and I signed our brief defending the order. On June 29, 2017, the Fourth Circuit held that the district court lacked jurisdiction and vacated the judgment. <i>Murray Energy Corp. v. Administrator of EPA</i>, 861 F.3d 529 (4th Cir. 2017), amended July 18, 2017. The Supreme Court denied certiorari on January 8, 2018, after I had left the case. No. 17-478.</p>
{fig("brief-cover", B, "Corrected Brief of Plaintiff-Appellees, Nos. 16-2432, 17-1093 &amp; 17-1170 (4th Cir. Apr. 11, 2017).", "Cover of the plaintiffs' Fourth Circuit brief with Robert D. Cheren highlighted")}

<h2>What the documents showed</h2>
<p>Discovery produced more than 130,000 internal EPA documents. They showed an agency that knew its rules would close plants and chose to argue with the closings rather than evaluate them. EPA described its plans as a &ldquo;comprehensive&rdquo; &ldquo;strategy&rdquo; to &ldquo;transform how we produce and use energy throughout the economy,&rdquo; and it knew from the start that new rules would make &ldquo;the economics&rdquo; of older coal plants &ldquo;switch dramatically.&rdquo;</p>
{fig("transform", B + "#page=19", "Brief, page 8.", "A page of the plaintiffs' brief quoting EPA's strategy to transform how we produce and use energy")}
<p>On January 26, 2012, FirstEnergy told EPA it would &ldquo;retire six older coal-fired power plants located in Ohio, Pennsylvania, and Maryland by September 1, 2012,&rdquo; and offered to answer any questions. EPA prepared &ldquo;to push back very hard.&rdquo; When OhioAmerican Energy announced on July 31, 2012, that federal rules were closing its mining operations near Brilliant, Ohio, EPA wrote talking points for a &ldquo;rebuttal to this outrageous press release.&rdquo;</p>
{fig("push-back", B + "#page=20", "Brief, page 9.", "A page of the plaintiffs' brief on FirstEnergy's plant retirements and EPA's response")}
<p>Here is the email itself.</p>
{fig("gilfillan-email", "../../" + A["297-12"] + "#page=2", "Email from Brendan Gilfillan of EPA&rsquo;s communications staff to Gina McCarthy and others, January 26, 2012 (App. 3368).", "EPA email: We need to be ready to push back very hard on this")}
<p>Months later, EPA&rsquo;s Administrator used an alias account to direct her deputies to &ldquo;push back on&rdquo; what she called a &ldquo;PR scam&rdquo; of reports that EPA was costing coal jobs. The next spring, one of those deputies, then Acting Administrator, supervised an effort to &ldquo;mount&rdquo; a &ldquo;counter offensive&rdquo; against the &ldquo;myth&rdquo; that EPA&rsquo;s actions were costing people their jobs.</p>
{fig("pr-scam", B + "#page=21", "Brief, page 10.", "A page of the plaintiffs' brief on the Administrator's alias account and the PR scam email")}
<p>And the emails themselves. &ldquo;Richard Windsor&rdquo; was the alias account of the Administrator, Lisa Jackson.</p>
{fig("windsor-email", "../../" + A["297-11"] + "#page=2", "Email from &ldquo;Richard Windsor&rdquo; to a White House official, Gina McCarthy and others, October 17, 2012 (App. 3364).", "EPA email: We should all use the limited opportunities we do have to push back on this latest PR scam")}
{fig("perciasepe-email-1", "../../" + A["297-10"] + "#page=2", "Email from Acting Administrator Bob Perciasepe, March 17, 2013 (App. 3361).", "EPA email noting that Virginia's attorney general gave his Employment Prevention Agency talk at CPAC")}
{fig("perciasepe-email-2", "../../" + A["297-10"] + "#page=3", "The same email, continued (App. 3362).", "EPA email: Are we in a position to mount any counter offensive on this myth?")}

<h2>Discovery, and two trips to the Fourth Circuit</h2>
<p>Judge Bailey ordered EPA to produce its documents and to make its people available for depositions. EPA asked the Fourth Circuit for a writ of mandamus to stop the discovery. It filed its petition on June 12, 2015, and we filed our response four days later. The Fourth Circuit denied the petition on July 9, 2015. <i>In re McCarthy</i>, No. 15-1639.</p>
<p>That order opened the agency&rsquo;s files and led to my first depositions:</p>
<ul class="entries">
<li><b>Ronald C. Evans,</b> former director of EPA&rsquo;s Air Economics Group (October 2015).</li>
<li><b>Dr. Ann Ferris,</b> an economist at EPA&rsquo;s National Center for Environmental Economics (November 2015).</li>
<li><b><a href="{D}">Prof. Charles D. Kolstad</a></b> of Stanford, EPA&rsquo;s expert witness on economics (June 2016).</li>
<li><b>Dr. Albert M. McGartland,</b> director of the National Center for Environmental Economics (August 2016).</li>
</ul>
<p>We also noticed the deposition of the Administrator, Gina McCarthy, for November 24, 2015. I signed the notice, though I was not going to take the deposition myself. EPA asked Judge Bailey for a protective order on October 16. Briefing closed on the evening of November 4, and on November 10, before the judge had ruled, EPA filed a second mandamus petition. The Fourth Circuit gave us until 3:00 p.m. on November 13 to respond. Judge Bailey denied EPA&rsquo;s motion the day before. As I remember both petitions, the deadlines meant working through the night.</p>
<p>Judge Bailey&rsquo;s order set out what EPA had been telling Congress and the public: that it had never done a Section 321(a) evaluation and could not find a single report. In court, EPA said it had been doing the evaluations all along.</p>
{fig("mccarthy-order-137", "../../" + A["164"] + "#page=18", "Memorandum Order Denying Motion for Protective Order, November 12, 2015, page 18 (App. 137).", "Order: the fair reading of these statements is that the EPA has never made any evaluations of job losses under section 321(a)")}
<p>That &ldquo;dichotomy in positions,&rdquo; he held, was the extraordinary circumstance that justified deposing a sitting Administrator. He also stayed the deposition until December 4, 2015, four days into the Paris climate conference.</p>
{fig("mccarthy-order-138", "../../" + A["164"] + "#page=19", "Page 19 (App. 138).", "Order: the dichotomy in positions constitutes extraordinary circumstances; the deposition may not be taken prior to December 4, 2015")}
<p>Some outside commentators noticed that the date in our notice fell six days before the Paris climate conference opened on November 30 and read it as strategy. It was a coincidence. On November 25, the Fourth Circuit granted EPA&rsquo;s petition and barred the deposition, and it explained its reasons on December 8. <i>In re McCarthy</i>, 636 F. App&rsquo;x 142 (4th Cir. 2015). In that opinion the court also recorded EPA&rsquo;s offer to have judgment entered against it if its documents fell short.</p>

<h2>The Ferris deposition</h2>
<p>I deposed Dr. Ann Ferris, an economist at EPA&rsquo;s National Center for Environmental Economics, in Washington on November 4, 2015. She had looked into the history of employment analysis at EPA for the lawsuit, so I asked her about the early warning system. She knew of no program at EPA that produced data like the old closure reports. Asked whether EPA could identify the plant closings it causes, she said the old method would still work.</p>
{fig("ferris-105", "../../" + A["297-7"] + "#page=7", "Ferris deposition, page 105 (App. 3348).", "Deposition page: does EPA have the capacity to identify plant closings that it causes?")}
{fig("ferris-106", "../../" + A["297-7"] + "#page=8", "Page 106 (App. 3349).", "Deposition page: if this data were available again, the methodology that was used previously could be reasonably applied")}
<p>The Bureau of Labor Statistics had also stopped tracking mass layoffs for lack of funding, which she found disappointing as a labor economist. As she understood it, the early warning system had rested on an analysis of each company&rsquo;s financial information.</p>
{fig("ferris-268", "../../" + A["259-1"] + "#page=3", "Page 268 (App. 882).", "Deposition page about the end of the mass layoff statistics program and reinstating the early warning system")}
{fig("ferris-270", "../../" + A["259-1"] + "#page=5", "Page 270 (App. 884).", "Deposition page: there was an underlying analysis done of the financial information from the firms")}
<p>EPA&rsquo;s own guidance had changed too. Earlier editions of its Guidelines for Preparing Economic Analyses described financial analysis as a method for assessing plant closures; the employment section of the 2010 edition no longer mentioned it. She agreed that was &ldquo;potentially significant.&rdquo;</p>
{fig("ferris-229", "../../" + A["297-7"] + "#page=12", "Page 229 (App. 3353).", "Deposition page: it seems potentially significant that financial analysis was previously identified as a methodology and isn't in the 2010 document")}

<h2>The Kolstad deposition</h2>
<p>I <a href="{D}">deposed Charles Kolstad</a> in the Denver, Colorado offices of Squire Patton Boggs on June 8, 2016, from 9:02 in the morning until nearly 6:00 at night. Neither of us was based in Denver or from there, but it was a convenient place for both of us.</p>
<p>Kolstad is an environmental economist, now a senior fellow emeritus at Stanford&rsquo;s Institute for Economic Policy Research, who earlier chaired the economics department at the University of California, Santa Barbara. For the Intergovernmental Panel on Climate Change, he was a coordinating lead author of the chapter on social, economic and ethical concepts and methods in its Fifth Assessment Report, published in 2014. EPA retained him as its expert witness on economics. As he put it in the deposition, he was not asked to give an opinion on Section 321(a). He &ldquo;was asked to opine on the methods the EPA uses for evaluating employment impacts.&rdquo; I deposed him on that report.</p>
<p>Years earlier, for the Natural Resources Defense Council, he had reviewed an industry-funded study of how EPA&rsquo;s boiler rule would affect paper mills, known as the Fisher study, and given it a grade. Much of the afternoon was about that grade.</p>
<p>Before we got to the grade, I asked him whether workers would want early warning that an EPA rule threatened the power plant their mine depended on.</p>
{fig("kolstad-workers-158", D + "#page=156", "Page 158.", "Deposition page: would individual workers appreciate the opportunity to know as early as possible")}
{fig("kolstad-workers-159", D + "#page=157", "Page 159: examining the value of regulatory information to affected workers and communities.", "Deposition page: That's probably a plus of knowing, at least from the miner's point of view")}
{fig("kolstad-d-or-f", D + "#page=173", "Kolstad deposition, page 196.", "Deposition page where Kolstad says he gave the study a D and counsel says he gave it an F")}
{fig("kolstad-f", D + "#page=176", "Page 199: the review, read into the record.", "Deposition page where Kolstad reads his review: If I were grading this, I would give it an F")}
<p>Then I asked what the study had been hired to do. Kolstad said its purpose was &ldquo;not obvious&rdquo; from his review. The study itself said Fisher International was asked to estimate how many mills &ldquo;would be in jeopardy of closing,&rdquo; and Kolstad agreed that meant at risk of closing.</p>
{fig("kolstad-purpose-200", D + "#page=177", "Page 200: what Fisher International was asked to do.", "Deposition page: Fisher International was asked to estimate how many mills would be in jeopardy of closing")}
{fig("kolstad-purpose-201", D + "#page=178", "Page 201: at risk of closing, or projected to close?", "Deposition page: at risk of closing; does it mean projected to close?")}
{fig("kolstad-student", D + "#page=179", "Page 202: &ldquo;To a certain extent you sound like a student coming to my office after they got an F.&rdquo;", "Deposition page where Kolstad compares counsel to a student who got an F")}
{fig("kolstad-incomplete", D + "#page=185", "Page 208: the $2,000 review, and another reviewer&rsquo;s incomplete.", "Deposition page about NRDC paying $2,000 for the review and another reviewer giving an incomplete")}
{fig("kolstad-bad-grades", D + "#page=188", "Page 211.", "Deposition page: I've gotten a few bad grades in my day. I doubt that.")}
{fig("kolstad-embarrassing", D + "#page=195", "Page 225: NRDC&rsquo;s press release.", "Deposition page asking whether Kolstad knew NRDC called his grade embarrassing")}
<h3>What Judge Bailey cited</h3>
<p>Judge Bailey relied on Professor Kolstad&rsquo;s testimony in two rulings: his October 17, 2016 opinion granting us summary judgment and his January 11, 2017 final order. These are the deposition pages he cited, with the testimony he relied on highlighted.</p>
{fig("kolstad-cited-recall", D + "#page=83", "Page 85. Quoted in the October 17, 2016 opinion, at 54, and in the January 11, 2017 final order, at 18.", "Deposition page: I don't recall seeing anything about investigating threatened plant closures in the DeMocker exhibits")}
{fig("kolstad-cited-fte-62", D + "#page=60", "Page 62. Cited with page 63 in the October 17, 2016 opinion, at 54, and in the January 11, 2017 final order, at 18.", "Deposition page asking whether EPA's FTE numbers tell how many people will be involuntarily terminated")}
{fig("kolstad-cited-fte-63", D + "#page=61", "Page 63.", "Deposition page: No, they would not answer that question")}
{fig("kolstad-cited-sab", D + "#page=225", "Page 255. Quoted in the January 11, 2017 final order, at 20.", "Deposition page: this is an important document, and probably things like that should be cleared with the SAB")}
{fig("kolstad-cited-public-interest", D + "#page=260", "Page 293. Pages 292 to 295 are cited in the January 11, 2017 final order, at 21.", "Deposition page: I really don't think that serves the public interest")}
{fig("kolstad-cited-study", D + "#page=261", "Page 294.", "Deposition page: I think the judge could ask for a study of which mines were impacted by closed power plants")}
{fig("kolstad-cited-purpose", D + "#page=262", "Page 295.", "Deposition page: he could order a report; I don't really see a purpose")}
{fig("kolstad-cited-public-record", D + "#page=124", "Page 126, lines 18 to 25. Cited in the January 11, 2017 final order, at 25.", "Deposition page: we certainly know which plants have closed, that's public record")}
<p>The <a href="{D}">full deposition transcript</a> is on this site, with <a href="{DT}">its full text</a>.</p>

<h2>The remedy hearing</h2>
<p>Judge Bailey held the remedy hearing in Wheeling on December 15, 2016. My colleague John Lazzaretti argued for the plaintiffs, and I was not expected to speak. Near the end, EPA&rsquo;s lawyer offered the court the expert reports of Dr. McGartland and Professor Kolstad, which EPA had never put in the record. The judge accepted them, and Lazzaretti asked to raise a few points about Dr. McGartland&rsquo;s testimony.</p>
{fig("hearing-reports", H + "#page=25", "Remedy hearing transcript, page 25.", "Transcript page where EPA's counsel offers the McGartland and Kolstad expert reports")}
<p>Then he turned to me. It was my first time arguing before a federal trial judge, with no notice. I told the court that EPA&rsquo;s own expert had testified that EPA could identify the plants that had closed and the mines that had shut down.</p>
{fig("hearing-cheren", H + "#page=27", "Page 27.", "Transcript page: I'll let my colleague, Mr. Cheren, address those. I'll be brief, Your Honor.")}
{fig("hearing-finance", H + "#page=28", "Page 28.", "Transcript page: this is Finance 101, it's not rocket science")}
<p>EPA&rsquo;s lawyer answered: &ldquo;I would just note that we disagree entirely with everything Mr. Cheren just said.&rdquo;</p>
<p>The court replied: &ldquo;That&rsquo;s pretty much been the fact throughout this case.&rdquo;</p>

<p class="crosslink">The whole record of the appeal, from the 1971 Senate hearings to EPA&rsquo;s internal emails, is on <a href="documents/">Section 321(a) Case Documents</a>, with a summary of each document.</p>

<h2>Sources</h2>
<ul class="entries small sources">
<li><a href="{B}">Corrected Brief of Plaintiff-Appellees Murray Energy Corporation, et al.</a>, Nos. 16-2432, 17-1093 &amp; 17-1170 (4th Cir. Apr. 11, 2017), and the record it cites.</li>
<li><a href="{P}2015-06-16-in-re-mccarthy-mandamus-response.pdf">Response to Petition for Writ of Mandamus</a>, <i>In re McCarthy</i>, No. 15-1639 (4th Cir. June 16, 2015).</li>
<li><a href="{P}2015-11-20-in-re-mccarthy-second-mandamus-response.pdf">Response to Second Petition for Writ of Mandamus</a>, <i>In re McCarthy</i>, No. 15-2390 (4th Cir. Nov. 2015).</li>
<li><i>In re McCarthy</i>, 636 F. App&rsquo;x 142 (4th Cir. 2015).</li>
<li><a href="{D}">Deposition of Charles D. Kolstad, Ph.D.</a>, <i>Murray Energy Corp. v. McCarthy</i>, No. 5:14-cv-39 (N.D. W. Va. June 8, 2016).</li>
<li><a href="{H}">Transcript of Status Conference</a>, <i>Murray Energy Corp. v. McCarthy</i>, No. 5:14-cv-39 (N.D. W. Va. Dec. 15, 2016).</li>
<li>Memorandum Opinion and Order, <i>Murray Energy Corp. v. McCarthy</i>, No. 5:14-cv-39, ECF No. 293 (N.D. W. Va. Oct. 17, 2016).</li>
<li><i>Murray Energy Corp. v. McCarthy</i>, 232 F. Supp. 3d 895 (N.D. W. Va. 2017).</li>
<li><a href="documents/">Section 321(a) Case Documents</a>: the corrected joint appendix, Nos. 16-2432, 17-1093 &amp; 17-1170 (4th Cir. Feb. 23, 2017), including the McCarthy deposition order, the EPA emails, EPA&rsquo;s letters to Congress, the early warning system reports and the Ferris deposition quoted above.</li>
<li><i>Murray Energy Corp. v. Administrator of EPA</i>, 861 F.3d 529 (4th Cir. 2017).</li>
<li>Supreme Court docket, No. 17-478 (certiorari denied Jan. 8, 2018).</li>
</ul>
<p class="crosslink">My other litigation history from those years is <a href="../clean-power-plan/">The Clean Power Plan Litigation</a>, from the first petition in 2014 to <i>West Virginia v. EPA</i>.</p>
<p class="small"><a href="../">Back to Matters &amp; Briefs</a></p>
</article>
"""

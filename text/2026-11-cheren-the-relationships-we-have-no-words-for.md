---
title: "The Relationships We Have No Words For"
citation: "Self-published (Nov. 2026)"
type: Paper
date: 2026-11
authors: ["Robert D. Cheren"]
pdf: https://bobbycheren.com/pdf/papers/2026-11-cheren-the-relationships-we-have-no-words-for.pdf
html: https://bobbycheren.com/documents/2026-11-cheren-the-relationships-we-have-no-words-for/text/
document_page: https://bobbycheren.com/documents/2026-11-cheren-the-relationships-we-have-no-words-for/
part: 1 of 1
pages: "PDF pages 1–17"
---

# The Relationships We Have No Words For

Self-published (Nov. 2026)

_This text was extracted by machine from the PDF so that it can be read, searched and quoted. Page breaks follow the PDF, with the page number printed on each page where one could be read. Footnotes appear where they fall on each page. Tables, figures and some formatting may be lost; the PDF is the authoritative copy._

## PDF page 1

a s e n i o r c a p s t o n e , e i g h t e e n y e a r s l at e r

The Relationships

We Have No Words For

Bobby Cheren

November 2026

Every yes-or-no relationship among three things, counted the way I counted them in college:

shade any regions of a Venn diagram, then treat relabelings as the same. There are eighty. English has single words for almost none of them.


## PDF page 2 (printed page 2)

the relationships we have no words for

The Relationships We Have No Words For

A senior capstone, eighteen years later

In April 2008, at twenty-one, I wrote that the point of studying data was not to explain it but to change things. “[W]hat we are looking for,” I wrote, “is points of leverage that we can use to manipulate” the distribution of the behavior. The paper’s last sentence was bigger still: “Simple approaches to complexity have and will continue to fail in the production of useful interpretations of data that are capable of benefitting mankind.” This is my attempt to finish that argument. Its claim is that the levers we most need can hide inside relationships we have no words for, and that even artificial intelligence has not yet learned to find them.

I.

A new proof sent me back to college

On November 20, the Anthropic mathematician Levent Alpöge announced a proof of the Riemann Hypothesis, the most famous open problem in mathematics, which he worked out with Claude. The next day, the communities behind the Lean proof assistant and its mathematics library reported that the formal proof passes: independent proof checkers accepted it, and its final theorem matches the standard formal statement of the hypothesis [1, 20]. Mathematicians have only begun to read it the traditional way. Following that story, much of it in conversation with Claude, sent me back to two things from my undergraduate years: my senior capstone, and two related number sequences that fascinated me in college and that I never found in any official catalog.

The reason for the first failure turned out to be simple. One of the two sequences did not have an entry in the On-Line Encyclopedia of Integer Sequences until two months ago [28]. The second is harder to explain. It has been catalogued since 1973 [27, 38]. Worse, Donald Knuth was writing about it in the spring of my senior year [17, 18]. Knuth earned his bachelor’s and master’s degrees in mathematics at the Case Institute of Technology, now part of Case Western Reserve University, where I earned my mathematics degree. When our chapter of Pi Mu Epsilon, the mathematics honor society, was founded, with me among its founding members, Knuth was inducted as its first member. I do not believe he came to the ceremony. I still do not know why my searches missed his book.

None of the mathematics here is new. George Pólya had the general method in 1940, and the counts sit in engineering tables from the 1960s. I practice law now. But even in an AI world, I think what I had to say about complexity in 2008 is worth reading, and I have the tools now to say it properly. What follows is the paper I wish I could have written then. It is meant for readers who are not mathematicians, so the pictures carry most of it, and an appendix shows the counting.


## PDF page 3 (printed page 3)

the relationships we have no words for

II.

Two circles, three circles, and a lot of counting

In college I was playing with the logical relationships between variables. Two things can be drawn as two overlapping circles and three things as three, and every yes-or-no relationship among them is a way of shading the regions: possible or impossible, outcome or no outcome. Two circles have four regions and sixteen shadings. Throw out the ones that are just the same shading with the labels swapped, and twelve distinct relationships remain. Plate 1 shows them. Three circles have eight regions (Figure 1) and 256 shadings, which reduce to 80 relationships. If only rotations of the diagram count as the same, the number is 96. I counted those by hand. Four things were beyond my pencil: they make 65,536 shadings and 3,984 relationships. At five things the count passes 37 million. The appendix shows how the counting works and where these numbers have turned up before, from Victorian logicians to the engineers who designed early circuits.

A

B

a only a&b b only

all

a&c b&c

c only

none

C

Figure 1. Three things divide the world into eight regions, counting “none.” Shade any combination and you have described a relationship. There are 28 = 256 ways to do it.

III.

The count outruns the dictionary

Now ask a different question: how many of these relationships can we say? Return to the twelve in Plate 1. English turns three of them into everyday connective words: and, or, and nor, which usually travels with neither. The others take phrases. Logicians and engineers have coined technical names for a few more, such as implication and exclusive-or, but those are terms of art. Ordinary speech gets along with three. This is hardly an accident of English. Linguists have long noted that no known language has a single word for “not both,” the relationship logicians call NAND [3, 4, 13, 16, 41]. Yet in one recent experiment, people learned a made-up word for it after a brief training session [21]. The limit is in our vocabulary. Our thinking reaches further.


## PDF page 4 (printed page 4)

the relationships we have no words for

p l at e 1

Two Things, Twelve Relationships

Two overlapping circles have four regions, so there are sixteen ways to shade them. Ignore which circle is which, and the pairs joined by arrows become one. Twelve relationships remain. Everyday English has a one-word connective (and, or, nor) for only three of them, marked ⋆.

↔

nothing

neither ⋆

one but not the other

both ⋆

always false

NOR

A AND NOT B

AND

↔

↔

not this one

exactly one

both or neither

this one

NOT A

XOR

XNOR

A

↔

not both

if one, then the other

either ⋆

everything

NAND

IMPLIES

OR

always true

Three circles: 256 shadings, 80 relationships. Four: 65,536 and 3,984. Five: about 4.3 billion and 37,333,248.


## PDF page 5 (printed page 5)

the relationships we have no words for

That literature studies two things at a time. The counting shows how quickly the gap widens past two. Three things have 80 types of relationship. We can say a few of them briefly, such as “all three,” “none of them” or “at least two of the three,” and technical vocabulary adds a handful of names, such as majority and parity. Most of the 80 require a sentence, and some require a paragraph. At four things there are 3,984 types, and at five there are 37,333,248. The connective words of ordinary speech stay at about three while the number of relationships climbs past what any vocabulary could hold (Figure 2).

how many (log scale)

100 quintillion

1 quadrillion

possible shadings

distinct relationships

everyday English connectives

10 billion

100 thousand

1 one

two

three

four

five

six

number of things

Figure 2. Possible relationships among n things, before and after treating relabelings as the same, on a logarithmic scale where each grid line is a factor of 100,000. For two things, everyday English has single-word connectives (and, or, nor) for three of the twelve.

Psychology adds a second limit. In laboratory experiments, people find categories defined by these relationships harder to learn as the shortest description of the relationship grows longer [8, 31, 36]. Short relationships are easy to learn and long ones are hard. Claude Shannon showed in 1949 why long ones dominate: there are far more relationships than short descriptions, so no fixed language, however rich, can give short descriptions to more than a tiny fraction of them [35]. The count of distinct relationships shows the same explosion. Even after every duplicate created by swapping labels is thrown away, the count runs away from any vocabulary.

To put the matter simply, the relationships we can name are a thin sliver of the relationships that exist.

IV.

The relationship that hides

One of the twelve deserves special attention: “exactly one,” known to engineers as exclusive-or, or XOR. It is true when A is present without B or B is present without A, and false when


## PDF page 6 (printed page 6)

the relationships we have no words for

both are present or both absent. Extended to three things, it becomes “an odd number of them,” or parity.

A

B

A

B

exactly one of two

out

A

0 0

1 1

an xor gate

B

0 1

0 1

out

0 1

1 0

A

B

C

an odd number of three

Figure 3. Exclusive-or three ways. Left: as a Venn shading, true in exactly one circle. Center: as the circuit symbol engineers use, with its truth table beside it. Right: extended to three inputs, true when an odd number are present. Parity is the hardest kind of relationship to detect one variable at a time.

XOR matters because it hides. Suppose the four combinations of A and B are equally common. Look at A alone and the outcome is true half the time whether A is present or not. Look at B alone and the same is true. Each variable, studied by itself, appears to do nothing. Only the combination reveals the pattern. A researcher who checks one factor at a time, or who fits a model that simply adds up a separate effect for each factor, will conclude that neither matters. Both conclusions are wrong. Of the sixteen two-circle shadings, exactly two cannot be produced by adding up separate effects and drawing a cutoff: exclusive-or and its opposite.

This is not a thought experiment. In 2001, researchers at Vanderbilt reported a combination of four variants in three estrogen-metabolism genes associated with sporadic breast cancer, although none of the variants showed a statistically significant effect alone [34]. The authors described it as the first report of a four-locus interaction in a common complex disease. It was one association study in a relatively small sample, and findings like it need independent replication before anyone treats them as settled. Geneticists have a name for interactions of this kind, epistasis, and a standard illustration is the two-gene XOR model, in which risk rises with one variant or the other but not with both [22]. Figure 4 shows the pattern with stylized numbers.

If it happens with genes, it happens with real-world social and economic problems. Consider a stylized mismatch effect. A highly educated person in a low-skill job may do poorly, and so may an underqualified person in a demanding one. Matched people do well. If the mismatches balance out, neither education nor job type shows any effect on its own, and only the match matters. A policy that helps in one setting and backfires in another produces the same signature: averaged together, its effect looks like zero.

Social science does have tools for this. Charles Ragin’s Qualitative Comparative Analysis, introduced in 1987, treats each case as a configuration of conditions and uses Boolean logic, the mathematics of these Venn shadings, to find the combinations that produce an outcome [19, 33]. It is the closest thing in social science to what my capstone asked for, and my capstone did not cite it. Even so, I know of no well-established example of a pure three-way or four-way parity relationship in social science. Whether such relationships are


## PDF page 7 (printed page 7)

the relationships we have no words for

disease risk

doing well after five years

gene b

absent

gene b

present

gene a

absent

10%

30%

avg. 20%

gene a

present

30%

10%

avg. 20%

avg. 20%

avg. 20%

low-skill

job

high-skill

job

less

schooling

70%

40%

avg. 55%

more

schooling

40%

70%

avg. 55%

avg. 55%

avg. 55%

Figure 4. Two masked relationships, with stylized numbers chosen for illustration. Left:

the genetic XOR model. When the four combinations are equally common, each gene averaged over the other shows the same 20% risk, so neither looks important, yet the right combination triples the risk. Right: a mismatch effect. Schooling and job type each average out to 55%, but matched people do far better than mismatched ones.

genuinely rare or merely hard to discover is itself an open question, and our conventional ways of identifying important variables are poorly suited to answering it.

V.

My capstone, and my protest

I made this argument in April 2008, in a five-page paper titled simply “Senior Capstone.” It opened with a sentence I would still sign: “Sophisticated methods of data analysis should be imported into social sciences.” I borrowed the geneticists’ word: “It is useful to adopt this term to refer to interactions between variables as epistasis.” And I named the problem I have just described. In nonlinear settings, I wrote, “important variables are masked, and regressions will fail to unmask them.”

The ambition was practical. When the true relationships are too tangled to write as an equation, I argued, the goal should be “to provide a sketch of the network of variables and their relationships,” because then “variables can be identified for potential interventions.” And I warned that a model built on the wrong picture would “inevitably underestimate the importance of masked variables.” Those are the variables a policymaker most needs and is least likely to see.

I would put the point about regression more carefully today. A regression can capture XOR exactly if someone thinks to include the interaction. The risk table in Figure 4 is precisely

risk = 0.10 + 0.20A + 0.20B − 0.40AB,

where A and B are 1 when the variant is present and 0 when it is absent. The trouble is the habit of leaving such terms out, and the arithmetic of putting them in. Twenty yes-or-no factors allow 1,048,555 possible interaction terms. A model that includes every one of them has 1,048,576 coefficients, one for each combination of circumstances, which means it needs data on every combination. That is the counting problem again, wearing a statistician’s


## PDF page 8 (printed page 8)

the relationships we have no words for

clothes.

The capstone also diagnosed why social scientists kept missing it. “Most individuals outside of mathematics visualize a function as a curve,” I wrote, and “[t]his functions as curves conception is detrimental.” The closest yes-or-no version of the curve habit is to give each factor its own weight, add the weights up and draw a cutoff. Of the 256 ways to shade three circles, only 104 can be produced that way. At four things, 1,882 of 65,536 can, under 3 percent. At five, 94,572 of about 4.3 billion can, roughly two in every hundred thousand [26]. Everything else requires the factors to interact, and XOR and parity are the extreme case. For a role model, the capstone pointed to genetic epidemiology and to a method called multifactor dimensionality reduction, developed by the same Vanderbilt group behind the breast cancer finding [10, 34]. Its conclusion did not hedge: “Only rarely is a linear regression technique sufficient for meaningful research. These are strong words, but they are needed.” I also acted on it. I had started college as an economics major before switching to mathematics, and by my senior year I had taken every course required for an economics major except one: econometrics, the course that teaches economists their statistical toolkit, built in large part around regression. I declined to take it, and I declined the economics minor I could easily have claimed. I told people why. My objection was the profession’s obsession with linear regressions in a world I believed was far more complex, and the people in the mathematics department, and I believe in the economics department, knew what I had chosen. I will admit that one of my mathematics advisors offered a less principled endorsement. If I did not list economics as a minor or a major, I was told, people would honestly think I was smarter.

Eighteen years later, I think the protest holds up.

VI.

Machine learning fixed half of the problem

The capstone never used the words “artificial intelligence.” It said the alternatives to regression “involve machine learning and data mining,” methods “developed for the most part in the last two decades.” In 2008 those were specialists’ terms. Machine learning is the technology that became today’s AI.

Much of what I asked for has arrived. Economists now use methods such as causal forests, which estimate how a policy’s effect varies from person to person without the analyst naming the interactions in advance, given the usual assumptions any causal comparison requires [44]. Geneticists search exhaustively for interactions like the one in Figure 4, at least among limited sets of candidate genes [10, 22]. Neural networks fit patterns across many variables that no one could write as a curve. In October, AI systems at two laboratories produced machine-checked proofs claiming to refute the Exponential Time Hypothesis, a 27-year-old conjecture about how hard a classic logic puzzle must be. The experts reviewing them have not yet ruled [2, 30]. This month brought the Riemann proof. On the narrow question of 2008, the side I took has won.

When I began writing this paper, I assumed AI had therefore mastered the complexity I


## PDF page 9 (printed page 9)

the relationships we have no words for

was worried about. It has not. The obstacle is the counting itself, and it binds every learner:

a person, a regression or a neural network. It has three parts.

1. Every unobserved combination doubles the number of explanations. With 20 yes-or-no factors there are 1,048,576 combinations of circumstances. A large enough data set could in principle observe every one of them. Real data sets rarely do, and each combination left unobserved could go either way, which doubles the number of relationships that fit the data perfectly (Figure 5). Take ten conditions, which make 1,024 combinations, and a study that observes 100 of them. If every observation is accurate, exactly 2924 different relationships agree with all of them, a number with 279 digits. No amount of computing power picks the right one. Only more evidence, or assumptions about which relationships are likely, can do that. Jevons saw this in 1874. He treated induction as deduction run in reverse, and he warned that working out the possible relationships among just four terms would take “some years of continuous labour” [14]. 2. Machines prefer simple relationships, as we do. Neural networks are strongly biased toward functions with short descriptions, which is much of why they generalize well [23, 43]. That bias is a strength when the truth is simple, which it often is. It is a blind spot when the truth is long.

3. Parity remains the hard case. Marvin Minsky and Seymour Papert’s famous 1969 critique of early neural networks turned on XOR [24]. Half a century later, the transformer architecture behind today’s language models still has documented trouble with parity. Theorists proved limits under particular assumptions, later work showed that some of those limits can be engineered around, and in practice transformers trained on parity still struggle to generalize to longer inputs [6, 11].

A

B

?

fill in

the blanks

?

?

C

what we observed

outcome

no outcome

eight relationships fit perfectly

never seen

Figure 5. Why more computing cannot replace more evidence. Five of the eight combinations have been observed, and three never have. Each unknown region could go either way, so 23 = 8 different relationships fit the observations perfectly. Light gold marks a filled-in guess. With ten conditions and 100 observed combinations, the number that fit is 2924 , a number with 279 digits.

Social science faces all three at once. Its data sets are small relative to the number of factors, and history performs few experiments. As two scholars of these methods put it,


## PDF page 10 (printed page 10)

the relationships we have no words for

“nature rarely runs all experiments” [19]. Many combinations of circumstances never occur in the data at all.

Thus, just because we are using AI does not mean we have truly mastered complexity. The machines have loosened the vocabulary limit, since a network needs no word for a relationship in order to represent it. But being able to represent a relationship is a far cry from being able to discover it. The counting limit remains, and it is the deeper of the two.

VII.

We find the levers by trying them

My capstone wanted data to find “points of leverage.” The years since, in law and policy, inside government and out, have taught me what to do when the data cannot find them. If the relationships that matter can hide, two mistakes are tempting. One is to wait for a model to tell us what works. The other is to conclude that because the regressions found no lever, there is none.

The counting shows what is wrong with the second. A flat average is exactly what a masked relationship looks like. So we should not assume a lever is missing just because an economist, for example, tells us that we cannot make more entrepreneurs, on the strength of linear regressions he ran. That is a little harsh, and I think it is true. A regression that finds nothing has not shown that nothing is there.

Figure 5 points to the answer to the first mistake. Every combination we have never observed doubles the number of possible explanations, so the remedy is to observe more combinations. A controlled trial of everything is impossible. Small experiments are within reach.

In “Walk, Don’t Run,” on my Substack, the Greenbrier Street Brief, I described the method I have arrived at [5]. Look at the system before you blame the people. Start in one State. Build it so it can be undone. And walk: reforms that last get built a session at a time. Read alongside this paper, that method is a practical answer to hidden complexity. We should run as many experiments as we can, guided by human intuition and the data we do have. They should be small, at the state and local level, so that failure is cheap, and reversible, so that a wrong guess can be undone. Each one observes a combination of circumstances no one has seen before. Many will fail. Some will reveal a lever no regression predicted. Justice Brandeis wrote in 1932 that “a single courageous State may, if its citizens choose, serve as a laboratory; and try novel social and economic experiments without risk to the rest of the country” [29]. The mathematics of hidden relationships says we should treat the States as exactly that.


## PDF page 11 (printed page 11)

the relationships we have no words for

VIII.

The Venn diagrams we cannot draw

Three circles fit on a napkin. Four things cannot be drawn with circles at all, because four circles make at most fourteen regions and a Venn diagram of four things needs sixteen. Ellipses are one way to do it, which is why the closing plate uses them. By five or six things, a Venn diagram becomes something no one can take in at a glance. The relationships do not stop there. The world is full of outcomes that depend on dozens of conditions. Twenty conditions alone make a Venn diagram with more than a million regions, and nearly every way of shading it forms a pattern with no name, no short description and next to no signal in any one condition alone.

Nature presumably does not choose its relationships at random. If it did, science would scarcely be possible. Gene regulation is a good example: across 88 published models of living systems, the rules that cells actually use are enriched for the simplest types [40]. The success of simple science shows that many relationships of consequence have structure we can exploit. What we cannot safely assume is that every relationship of consequence has the particular structure our preferred methods are built to find.

That is where nature can hide its complexity: in diagrams we cannot draw, describing relationships we have no words for. We are trying to master that world and to improve it, in medicine, in the economy and in government.

Appreciating that complexity should change how we try. It means no longer waiting for a model to name the lever, and no longer believing a flat average that says there is none. The levers are there to be found, by people willing to try things in small steps and be wrong. We should take every step along that road with a full appreciation of the complexity that confronts us.


## PDF page 12 (printed page 12)

the relationships we have no words for

Appendix

A. The counts, and where they come from

Throughout this paper I count only the simplest possible kind of relationship: for each combination of yes-or-no conditions, whether it can happen, or whether it produces the outcome. Real relationships also come in degrees, probabilities and sequences, which only make matters worse. Even within this narrow universe, the numbers are staggering. A shading can be read either way. “All A are B” leaves the A-only region blank, and “nothing is both” leaves the middle blank. Read as a rule instead, shaded combinations produce some outcome and blank ones do not. The mathematics is identical. The full relabeling sequence, 12, 80, 3,984, is entry A003180 in the On-Line Encyclopedia of Integer Sequences [27]. Its roots go back to William Stanley Jevons, who raised a closely related counting problem in the 1870s while trying to explain how science infers laws from observations. His version also treats a term and its opposite as interchangeable. W. K. Clifford worked out the four-term case of that version in 1877, George Pólya supplied a general method in 1940, and engineers later used these counts to tally distinct switching circuits [7, 14, 32, 37, 42]. By 1965, textbooks printed the whole sequence [12]. Not every shading has the same number of relabeled twins. Some look the same however you relabel the circles. Others come in families of three or six (Figure 6). Of the 80 types for three things, 16 have one version, 48 have three versions and 16 have six. The arithmetic checks: 16 + 48 × 3 + 16 × 6 = 256.

1 version

e.g. exactly one of the three

3 versions

e.g. a alone

6 versions

e.g. a alone, or a with b only

Figure 6. Why 256 shadings collapse to 80 types. A symmetric shading has one version. Others have three or six, depending on how many distinct ways the labels can be shuffled. Sixteen types have one version, forty-eight have three and sixteen have six.

B. Turning a diagram is different from flipping it

I also counted a second way, more literally. I drew the three circles symmetrically and asked which shadings were simply rotations of one another. Turning the diagram a third of a turn sends A to B, B to C and C to A. Counting that way gives 12 for two circles and 96 for three. Four things cannot be turned that way at all: a Venn diagram can have that kind


## PDF page 13 (printed page 13)

the relationships we have no words for

of turning symmetry only when the number of sets is prime [9, 45]. For four, the same idea means cycling the labels, A to B to C to D and back to A, and the count is 16,672. The gap between 96 and 80 comes from mirror images. A shading can be a turned copy of one diagram and a flipped copy of another. Figure 7 shows a pair that turning alone keeps apart and flipping joins. Sixteen such pairs exist among three circles, which is exactly the difference between 96 and 80.

A

B

turn

A

B

turn

A

B

one type

if only turning counts

C

C

C

one type if

flips count too

flip

A

B

turn

A

B

turn

A

B

a second type

if only turning counts

C

C

C

Figure 7. Each row shows one shading turned through all three positions. The two rows are mirror images. Counting only rotations, they are two types. Allowing reflections too, they become one. That is the difference between the rotation count of 96 and the relabeling count of 80.

The rotation sequence, 12, 96, 16,672, is now entry A397652. Vladeta Jovovic added it on September 28, 2026 [28]. Neither entry mentions Venn diagrams.

C. How the counting works

The counts in this paper come from Burnside’s lemma, also called the Cauchy–Frobenius lemma. To count shadings up to relabeling, take every allowed relabeling, count the shadings it leaves unchanged, and average. A relabeling shuffles the regions of the diagram into cycles, and a shading stays unchanged exactly when it shades each cycle all or nothing. A relabeling that sorts the regions into c cycles therefore leaves 2c shadings unchanged. For three things there are six relabelings:

Relabeling

How many

Cycles of regions

Shadings left unchanged

Leave the labels alone

Swap two labels

Cycle all three labels

1 3

2 8

6 4

28 = 256

26 = 64 each

24 = 16 each

Total

6 256 + 192 + 32 = 480

Averaging gives 480/6 = 80. Allowing only the three rotations gives (256 + 16 + 16)/3 = 96. The same calculation over the 24 relabelings of four things gives 95,616/24 = 3,984, and over the four cyclic relabelings it gives 66,688/4 = 16,672. In general, for a group G of relabelings, #types =

1 X c(g)

2 ,

|G| g∈G


## PDF page 14 (printed page 14)

the relationships we have no words for

where c(g) is the number of cycles g makes among the 2n regions.

Two other figures in the text follow from simple counting. A shading of n things assigns yes n

or no to each of 2n regions, so there are 22 shadings. If m of the regions have been observed, n

the other 2n − m can be filled in freely, so 2 2 −m shadings agree with the observations. With n = 10 and m = 100, that is 2924 . Finally, the shadings that can be produced by weighting each condition, adding and drawing a cutoff are called threshold functions; their counts for n = 2, 3, 4, 5 are 14, 104, 1,882 and 94,572 [26].

Author’s note. This paper was developed in collaboration with Anthropic’s Claude, which helped research the literature, develop the mathematical exposition, prepare the illustrations and draft the text under my direction. The counts were checked by computer against the sequence entries cited. The April 2008 capstone quoted here was written without such help. I take responsibility for the arguments and conclusions, and for any errors.

References

[1] L. Alpöge. Four-page note announcing a proof of the Riemann Hypothesis and its generalization to Dirichlet L-functions, written with Claude, with a formal proof in Lean. November 20, 2026. [2] Claude (Anthropic). “A 2o(n) Time Algorithm for 3-SAT.” Preprint hexagon:2610.00577, October 2026.

[3] M. Bar-Lev and R. Katzir. “Communicative Stability and the Typology of Logical Operators.” Linguistic Inquiry (2025).

[4] F. Carcassi and G. Sbardolini. “Assertion, Denial, and the Evolution of Boolean Operators.” Mind & Language (2023).

[5] B. Cheren. “Walk, Don’t Run: The Long Way to Greenbrier Street, and the Only Way to Get to Mason City.” The Greenbrier Street Brief, October 24, 2026. greenbrierstreetbrief.substack. com/p/walk-dont-run.

[6] D. Chiang and P. Cholak. “Overcoming a Theoretical Limitation of Self-Attention.” Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (2022). arXiv:2202.12172.

[7] W. K. Clifford. “On the Types of Compound Statement Involving Four Classes.” Memoirs of the Literary and Philosophical Society of Manchester 16 (1877): 88–101.

[8] J. Feldman. “Minimization of Boolean Complexity in Human Concept Learning.” Nature 407 (2000): 630–633. doi:10.1038/35036586.

[9] J. Griggs, C. E. Killian and C. D. Savage. “Venn Diagrams and Symmetric Chain Decompositions in the Boolean Lattice.” Electronic Journal of Combinatorics 11 (2004): R2. [10] L. W. Hahn, M. D. Ritchie and J. H. Moore. “Multifactor Dimensionality Reduction Software for Detecting Gene–Gene and Gene–Environment Interactions.” Bioinformatics 19 (2003):

376–382. doi:10.1093/bioinformatics/btf869.


## PDF page 15 (printed page 15)

the relationships we have no words for

[11] M. Hahn. “Theoretical Limitations of Self-Attention in Neural Sequence Models.” Transactions of the Association for Computational Linguistics 8 (2020): 156–171. doi:10.1162/tacl_a_00306. [12] M. A. Harrison. Introduction to Switching and Automata Theory. New York: McGraw-Hill, 1965.

[13] L. R. Horn. On the Semantic Properties of Logical Operators in English. Ph.D. dissertation, UCLA, 1972.

[14] W. S. Jevons. The Principles of Science: A Treatise on Logic and Scientific Method. London:

Macmillan, 1874; 2nd ed. 1877. gutenberg.org/ebooks/74864.

[15] W. S. Jevons. “On the Inverse, or Inductive, Logical Problem.” Memoirs of the Literary and Philosophical Society of Manchester, 3rd ser., 5 (1876): 119–130.

[16] R. Katzir and R. Singh. “Constraints on the Lexicalization of Logical Operators.” Linguistics and Philosophy 36 (2013): 1–29.

[17] D. E. Knuth. The Art of Computer Programming, Vol. 4, Fascicle 0: Introduction to Combinatorial Algorithms and Boolean Functions. Upper Saddle River, NJ: Addison-Wesley, 2008. [18] D. E. Knuth. The Art of Computer Programming, Vol. 4A: Combinatorial Algorithms, Part 1, §7.1.1. Upper Saddle River, NJ: Addison-Wesley, 2011.

[19] B. Kogut and C. C. Ragin. “Exploring Complexity When Diversity Is Limited.” European Management Review 3 (2006): 44–59.

[20] Lean and Mathlib communities, with the Lean FRO and the Mathlib Initiative. Joint statement on the formal proof of the Riemann Hypothesis. November 21, 2026.

[21] D. J. Lobina, J. Demestre, J. E. García-Albea and M. Guasch. “Unsaid Thoughts: Thinking in the Absence of Verbal Logical Connectives.” Frontiers in Psychology 13 (2022): 962099. doi:10.3389/fpsyg.2022.962099.

[22] B. A. McKinney, D. M. Reif, M. D. Ritchie and J. H. Moore. “Machine Learning for Detecting Gene–Gene Interactions: A Review.” Applied Bioinformatics 5 (2006): 77–88. [23] C. Mingard, H. Rees, G. Valle-Pérez and A. A. Louis. “Deep Neural Networks Have an Inbuilt Occam’s Razor.” Nature Communications 16 (2025): 220. doi:10.1038/s41467-024-54813-x. [24] M. Minsky and S. Papert. Perceptrons. Cambridge, MA: MIT Press, 1969. [25] S. Muroga. Threshold Logic and Its Applications. New York: Wiley, 1971. [26] OEIS Foundation. “A000609: Number of Threshold Functions of n or Fewer Variables.” The On-Line Encyclopedia of Integer Sequences. oeis.org/A000609.

[27] OEIS Foundation. “A003180: Number of Equivalence Classes of Boolean Functions of n Variables under Action of Symmetric Group.” The On-Line Encyclopedia of Integer Sequences. oeis.org/A003180.

[28] OEIS Foundation. “A397652: Number of Equivalence Classes of Boolean Functions of n Variables under Cyclic Rotations of the Variables.” Added by V. Jovovic, September 28, 2026. oeis.org/A397652.


## PDF page 16 (printed page 16)

the relationships we have no words for

[29] New State Ice Co. v. Liebmann, 285 U.S. 262, 311 (1932) (Brandeis, J., dissenting). [30] OpenAI. “The Exponential Time Hypothesis Is False.” Preprint, October 17, 2026, revised October 25, 2026.

[31] S. T. Piantadosi, J. B. Tenenbaum and N. D. Goodman. “The Logical Primitives of Thought:

Empirical Foundations for Compositional Cognitive Models.” Psychological Review 123 (2016):

392–424.

[32] G. Pólya. “Sur les types des propositions composées.” Journal of Symbolic Logic 5 (1940):

98–103.

[33] C. C. Ragin. The Comparative Method: Moving Beyond Qualitative and Quantitative Strategies. Berkeley: University of California Press, 1987.

[34] M. D. Ritchie, L. W. Hahn, N. Roodi, L. R. Bailey, W. D. Dupont, F. F. Parl and J. H. Moore. “Multifactor-Dimensionality Reduction Reveals High-Order Interactions among EstrogenMetabolism Genes in Sporadic Breast Cancer.” American Journal of Human Genetics 69 (2001): 138–147. PMC1226028.

[35] C. E. Shannon. “The Synthesis of Two-Terminal Switching Circuits.” Bell System Technical Journal 28 (1949): 59–98.

[36] R. N. Shepard, C. I. Hovland and H. M. Jenkins. “Learning and Memorization of Classifications.” Psychological Monographs 75, no. 13 (1961).

[37] D. Slepian. “On the Number of Symmetry Types of Boolean Functions of n Variables.” Canadian Journal of Mathematics 5 (1953): 185–193.

[38] N. J. A. Sloane. A Handbook of Integer Sequences. New York: Academic Press, 1973. [39] N. J. A. Sloane and S. Plouffe. The Encyclopedia of Integer Sequences. San Diego: Academic Press, 1995.

[40] A. Subbaroyan, O. C. Martin and A. Samal. “Minimum Complexity Drives Regulatory Logic in Boolean Models of Living Systems.” PNAS Nexus 1 (2022): pgac017. doi:10.1093/pnasnexus/pgac017.

[41] W. Uegaki. “The Informativeness/Complexity Trade-off in the Domain of Boolean Connectives.” Linguistic Inquiry (2022). doi:10.1162/ling_a_00461.

[42] A. Urquhart. “Enumerating Types of Boolean Functions.” Bulletin of Symbolic Logic 15 (2009):

273–299. doi:10.2178/bsl/1246453975.

[43] G. Valle-Pérez, C. Q. Camargo and A. A. Louis. “Deep Learning Generalizes Because the Parameter-Function Map Is Biased towards Simple Functions.” International Conference on Learning Representations (2019). arXiv:1805.08522.

[44] S. Wager and S. Athey. “Estimation and Inference of Heterogeneous Treatment Effects Using Random Forests.” Journal of the American Statistical Association 113 (2018): 1228–1242. doi:10.1080/01621459.2017.1319839.

[45] S. Wagon and P. Webb. “Venn Symmetry and Prime Numbers: A Seductive Proof Revisited.” American Mathematical Monthly 115 (2008): 645–648.


## PDF page 17

f o u r t h i n g s , s i x t e e n r e g i o n s , 3 , 9 8 4 r e l at i o n s h i p s

Diagrams we cannot draw,

describing relationships

we have no words for.

Five things: 37,333,248 relationships. Six: about 25.6 quadrillion. Bobby Cheren, The Relationships We Have No Words For (2026)

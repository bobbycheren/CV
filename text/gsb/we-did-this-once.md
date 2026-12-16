---
title: "We Did This Once"
subtitle: "Lessons from Y2K to Prepare for an AI Future"
author: Robert D. Cheren
publication: Greenbrier Street Brief
date: 2026-11-28
original: https://greenbrierstreetbrief.substack.com/p/we-did-this-once
page: https://bobbycheren.com/writing/gsb/we-did-this-once/
---

# We Did This Once

*Lessons from Y2K to Prepare for an AI Future*

By Robert D. Cheren · Nov. 28, 2026 · Original: https://greenbrierstreetbrief.substack.com/p/we-did-this-once

## Yes, it is keeping me up

I started this piece a little before four in the morning on October 15, which is either evidence for the question in the graphic or evidence against my judgment. My argument fits in three sentences. Artificial intelligence has made the old holes in our software cheap to find and cheap to exploit. It has also made them much cheaper to fix. And the world has already run one campaign to scrub its code against a deadline, and won it. We called it Y2K.

What we lack is the campaign. Before I could finish saying so, the news supplied a better opening than the one I had.

*Note: This article deals with a technical subject, but I have made every effort to keep it accessible, so that someone with no coding or security background can follow what is going on.*

## PHP2Shell was the warning shot

On the morning of Tuesday, October 20, someone posted on Hacker News that two critical flaws in PHP were about to go public. PHP is the language running beneath nearly 70 percent of the websites whose server-side language is known, including every site built on WordPress, Drupal or Joomla. The post came down, but screenshots spread, and that evening PHP’s security team announced it would ship its fixes a day early. The fixes went out Wednesday morning. By then a video of a working attack was circulating, and Cloudflare, Patchstack and other firms were reporting attack attempts against real servers. Researchers call the pair PHP2Shell.

A web server keeps a pool of worker processes, each handling one request after another. The attacker sends a request designed to make PHP run out of memory partway through setting up, for example while it is tracking the progress of a file upload. PHP abandons that request and frees the memory it was using, but it keeps a pointer to that memory. When the same worker picks up the attacker’s next request, it follows the stale pointer and trusts whatever it finds. In other words, PHP forgets to clean up after a crash, and the attacker moves into the mess. Arranged correctly, that lets someone with no password run code on the server or read leftovers from other visitors’ requests, which can include passwords and keys. Because the flaw sits in PHP itself, a website’s own code can be flawless and the site is still exposed. Wiz, one of the firms that found the flaws, says every PHP version released in the last decade carries at least one of them. The cure is for PHP to clean up after a failed request before the worker moves on, and the only way to get it is to install the new version. As one PHP core developer put it before the release, “the only mitigation is patching/upgrading PHP.”

The flaws were found with AI, and by the right people first. Calif, a security firm auditing PHP under an OpenAI program called Patch the Planet, found the first one on August 1 using OpenAI’s newest model and reported it to PHP on August 11. Patch the Planet deserves a word of credit. OpenAI launched it in June with the security firm Trail of Bits, pairing its most capable models with human security engineers who check what the models find and help the volunteers who maintain widely used open-source software write and test the fixes. Trail of Bits sums up what those volunteers get in four words: “Patches, not just findings.” That is the argument of this whole piece. Wiz found related flaws on its own in mid-August with help from Google’s and OpenAI’s models, and reported them on August 24. Wiz says a single researcher did in a week what once would have taken a world-class team months. That is Wiz’s own estimate, offered without a measurement behind it. OpenAI’s summary is the sentence I would frame: “To our knowledge, frontier AI found these vulnerabilities before attackers did.”

The repair is where things got hard, and the PHP Foundation has been unusually candid about why. By its account, one of its own developers had spotted signs of the underlying memory bug in 2024, but nobody found a way to exploit it, and other work came first. When the security team did try to fix it, every option had a cost: one broke compatibility, one opened a new way to crash servers, and one forced changes on thousands of add-ons. The work stalled and restarted for months. The Foundation calls the delay “a structural failure, caused by both the security team’s decision process and its lack of resources.” What the August reports added was proof that the bug could hand a stranger control of a server. Even then, the secret leaked a day early, and Amazon later reported that its decoy servers caught someone trying the attack on October 17, four days before the fix. Amazon does not know how the attacker learned of it. That leaves two likely explanations: the details leaked from the small circle that knew, or someone else found the flaw independently, quite possibly with the same kind of AI tools. Amazon put the lesson in one line: “An embargo protects defenders only until someone else finds the same bug.”

Then there is the long tail. Researchers estimate that between 1.3 million and 1.9 million internet-facing servers may be vulnerable. Among servers that display their PHP version, about 758,000 run branches PHP no longer supports, against about 272,000 on supported ones. Nearly three in four, in other words, run versions PHP itself has stopped updating. PHP published source-code fixes for a few of those older branches. For everything else, and for anyone who does not know which version they run, the practical choices are an upgrade or the off switch.

Governments moved within hours. CISA told every organization running PHP to patch immediately. Britain’s National Cyber Security Centre and the European Union’s computer emergency team told anyone who could not patch to isolate their systems or take them offline, and many did. In the Netherlands, several government and university sites went dark. Finland’s state IT center shut down public-facing central government services as a precaution. BambooHR, an American human-resources software company, suspended its service in the United States, Canada and Ireland. That first Wednesday, no one had publicly confirmed a successful break-in. A watchTowr researcher supplied the obvious caveat: “Whilst nobody has been successful to date, we don’t expect that will last long.” It did not last long. Starting October 30, according to Check Point, attackers used PHP2Shell to get into unpatched Check Point security gateways, the boxes companies buy to keep attackers out, then used a second flaw to take full control. The first wave hit Israeli organizations and wiped some of their servers. A second wave reached organizations in many countries.

Those European governments turned off their own websites because, on a few hours’ notice, they could not be sure every PHP server they ran was safe. That is hardly surprising. RAND made the point in August in a single sentence: “Hardening a system requires knowing what it contains.” The planners of Y2K would have recognized the problem at once, because inventory was where their work began.

## We did this once

Most people remember Y2K as a punch line. In the late 1990s the world learned that decades of software stored the year as two digits and would read 2000 as 1900, in banks, payroll systems, power plants and air traffic control. Gartner, the technology research firm that corporate IT departments rely on for forecasts, put the worldwide cost of fixing it at $300 billion to $600 billion, roughly $600 billion to $1.2 trillion in today’s dollars. Programmers went through old code line by line. Regulators demanded readiness reports and published who was ready and who was not. In September 1999 the electric industry ran a drill with more than 20,000 people at over 500 utilities, practicing how to keep the lights on if normal communications failed.

Then midnight came, almost nothing happened, and Y2K became a joke about people hoarding canned goods. But the quiet was the product of the work. RAND, in its August paper on hardening the software beneath our infrastructure, gave the verdict in five words: “The effort was overwhelmingly successful.”

PHP2Shell is no one-off. In April, Anthropic reported that its newest model had found a flaw in the networking code of OpenBSD, an operating system whose whole reputation is security, that had sat there for 27 years. Do the subtraction. That bug was written at about the time the world was scrubbing its code for Y2K, and it survived a quarter century in an operating system famous for auditing its own code. A machine found it in a search that cost, all told, less than $20,000 in computing.

That is the half of the story you have heard. The other half is that the same machines can repair what they find, and AI coding tools now let one engineer do work that used to take a team. The world will spend about $247.5 billion on cybersecurity this year, according to Gartner’s September forecast, and the question is how much of it goes to closing old holes. The tools exist, and so does the precedent. We did this once, and this time we have better help.

## The holes are old and fixable

“Vulnerability” makes this sound like magic. It mostly is not. The flaws AI is finding are a handful of mistakes programmers have made since the 1970s, sitting in code nobody has had time to reread. Picture them and you can picture the fix. Four kinds are worth picturing, along with a fifth that needs no AI at all.

**The box that holds more than it should.** Code written in C and C++ sets aside a fixed amount of memory for incoming data and trusts the programmer to check that the data fits. When the check is missing, an attacker sends too much, and the overflow spills into memory the program uses to decide what to do next. Anthropic’s April report describes one in FreeBSD’s network file-sharing code that had been there for 17 years: a 128-byte space that would accept up to 400 bytes. The model built an attack that used the overflow to take over the machine across the network, without a password. The fix is a line of code that measures the data before copying it. RAND notes that this family of memory errors accounts for roughly 70 percent of serious vulnerabilities in major codebases, by the vendors’ own analyses. That makes them the best news in this piece. The most common kind of serious flaw is also among the simplest to fix, and its pattern is exactly the kind AI is good at spotting and repairing.

**The counter that rolls over.** Computers store numbers in slots of fixed size, so a number that grows too large wraps around like an odometer, and a comparison between two numbers can give the wrong answer with no sign of trouble. That is the 27-year-old OpenBSD bug: a comparison of 32-bit sequence numbers that overflowed and let a remote attacker crash any machine that answered a network connection. The FFmpeg video library, which sits inside a large share of the world’s media software, had a 16-year-old cousin. It marked unclaimed entries in a table with the number 65,535, so a video file built with 65,536 pieces made the last piece look unclaimed and wrote past the end of the table. Both have since been fixed.

**The front door that does not check the key.** Not every flaw involves memory. Some are plain logic. Anthropic reports finding web applications in which a request shaped a particular way skipped both the password and the two-factor code and landed the attacker in an administrator’s account. A human auditor misses these because the code looks reasonable. The model catches them because it can check what the code is supposed to do against what it actually does.

**The patch that teaches the attack.** When a vendor fixes a flaw, the fix is public, and the difference between the old code and the new is a map to the hole. Anyone who has not installed the fix is still standing in it. Anthropic gave its model 100 known Linux kernel flaws from 2024 and 2025. It picked 40 it judged exploitable and turned more than half of its attempts into full takeovers of the machine. One took about half a day and cost less than $1,000. The patch that would have stopped it already existed.

**The device nobody locked.** Some holes need no AI at all. In late 2023, hackers affiliated with Iran’s Revolutionary Guard took over industrial controllers at water and wastewater facilities in several states. Federal agencies found the controllers reachable from the open internet and likely still using their factory default passwords. The attackers defaced the screens with an anti-Israel message. The fix was to change the password and pull the device off the public internet.

Each of these comes down to a specific line, setting or update. Some repairs take an afternoon. Others take months of testing. Either way, someone has to own the work until the fix is installed.

## The old bargain is over

Software has always shipped with holes in it. That was a bargain, and for decades a reasonable one. Proving a large program free of serious flaws was so expensive that almost nobody outside a few fields like avionics tried. Companies tested for the obvious problems, shipped, and fixed whatever turned up later. The bargain rested on one assumption: finding a hole was slow, skilled and expensive, so the defender usually had time to patch before many attackers could use it.

AI has broken that assumption at every stage at once. Before release, a model can read the code and probe for flaws on a scale no human testing team could afford. After release, the same capability lets an attacker comb old code for holes nobody has found, or read a fresh patch and work backward to the hole it closes. That second trick is no longer a forecast. On November 16, Google’s Threat Intelligence Group reported that criminals are now using AI frameworks to “continuously scan software updates, figure out what flaw was patched, and build an attack for it,” all “without human involvement.” Google’s headline was blunt: “The era of autonomous attacks has arrived.” Congress’s own watchdog now says much the same. On November 20, the Government Accountability Office reported that attackers have begun using AI agents “to autonomously carry out multiple stages of an attack with minimal human input.” And once a flaw is found, AI helps write and test the fix. The old work was a race to patch whatever someone happened to stumble on. The amount of checking we can now afford, before release and after, has grown enormously, and the checking has to grow with it. Google, which sells AI defense tools and so has a stake in the point, put it in one sentence: “Defending against machine-speed threats at human speed isn’t feasible.”

AI has not changed the last step. A fix protects no one until somebody installs it, and PHP2Shell showed how long that tail runs.

## The doomsayers have the facts and the wrong conclusion

Since April the security trade press has read like a weather service that issues only tornado warnings. Forrester wrote that AI will break the way companies manage vulnerabilities and warned that “attackers can go from discovery to exploit in minutes.” The Cloud Security Alliance told corporate security chiefs to brace for an “AI vulnerability storm.” Everything those warnings say about speed is true. But their own evidence is an implicit indictment of waiting. If attackers move in minutes, what is the case for a five-year plan? What does a storm warning accomplish if nobody boards up the windows? And who, exactly, is supposed to do the boarding? Fatalism is a decision too. It is the decision to do nothing and call it realism.

The serious institutions are saying something more useful: the next year or two is dangerous, but over the long run, defenders who get organized can come out ahead.

The National Academies, in a rapid consultation this summer, conceded that attackers probably hold the advantage for now, because AI compresses the steps of an attack faster than it compresses the slow work of defense. Then the consultation said this: “Over the longer term, AI may enable a fundamentally stronger defensive posture.” The condition it attached was sustained investment and coordination. That is a to-do list, not a eulogy.

The Center for Strategic and International Studies, a Washington think tank, in a July strategy funded by Google.org, the company’s charitable arm, opens with the claim that “AI can transform U.S. cyber defenses by giving defenders a variety of new tools.” Its authors want every user of enterprise software to harden its defenses within months, and they want Washington to serve as a clearinghouse that ranks the work and pays for the pieces nobody else will.

RAND’s August paper is the most useful of the group, because it treats the problem as one of engineering and management. Its authors say today’s models are already good enough to be useful at scale, mistakes and all. They say AI is cutting the cost of rigorous techniques such as formal verification, which used to be too expensive for all but the most critical systems. And they say the investments they recommend pay off whether AI progress stalls or keeps accelerating, and that operators can start now without waiting for any federal program.

DARPA ran the experiment. In its AI Cyber Challenge, which ended in August 2025, competing systems combed through more than 54 million lines of code, found 54 of 63 planted vulnerabilities and patched 43 of them, at an average of about $152 a task and about 45 minutes a patch. They also turned up 18 real flaws nobody had planted. The program manager, Andrew Carney, said the teams produced useful bug reports and patches “for a fraction of the cost of traditional methods.” DARPA then gave the winning systems away as open source.

Even the storm-warners know the precedent. The Cloud Security Alliance’s own report, the one with the storm in its title, reaches for Y2K and says, “We have done this before.” They are right. We differ only on which sentence belongs at the top.

## Repair is the bottleneck

It would be unfair to say nobody is moving. In June the President signed an executive order on advanced AI and security, and in July the White House launched GOLD EAGLE, a clearinghouse run with Treasury, CISA and the Department of War that takes in vulnerabilities from across industries, ranks them and coordinates the response. Anthropic’s Project Glasswing gave critical software makers early access to its most capable model, and its first partners reported more than 10,000 high- or critical-severity flaws. In June the program expanded to about 150 more organizations, adding power, water, health care and communications. OpenAI runs a similar program called Daybreak. In October Anthropic announced a program pairing its models with the security firms that protect grid, water and transportation control systems, along with a free scanner for open-source projects. DARPA’s winning systems are free to anyone.

It is worth pausing on what the AI companies are doing here, because it deserves more credit than it gets. They are taking their most capable models, before releasing them widely, and handing them first to the people who maintain critical software, so the holes those models can find get found and fixed before anyone else can go looking. That costs them time and money, and no law requires it. It is responsible corporate behavior, and it should be commended.

Still, look back at that list of programs. Almost every verb in it is about finding, and finding is no longer the hard part. RAND says so flatly: discovery has outpaced repair. Anthropic itself reports that months often passed between discovery and fix in Glasswing, and that the bottleneck has moved to verifying, disclosing and patching. A flaw that sits in a queue is an inventory of targets.

The gap is also institutional. The GOLD EAGLE announcement names federal agencies and unnamed companies. It does not mention states, counties, cities or the small utilities that run much of the country’s water, and it gives no budget and no measurable goal. Y2K worked because someone owned every link in the chain, from the federal agency down to the rural electric co-op, and because readiness was measured and published.

PHP2Shell showed the same gap in a single day. Two private teams found the flaws and handled them responsibly, and OpenAI says CISA and the Office of the National Cyber Director were part of the coalition it organized to coordinate the release. What nobody could do on Tuesday was tell a county clerk, a hospital or a small business whether it ran PHP, which version, and who was going to patch it. We have the scanning. We do not yet have the campaign.

## Washington should set a date

RAND names the one thing Y2K had that we lack: a date. December 31, 1999 concentrated every mind in the country. Today, in the authors’ words, we face “a steep and accelerating trajectory but no cliff.” CSIS adds that China may reach comparable AI hacking capability within about a year. A clock exists, and someone has to hang it on the wall. Washington should do seven things.

1. **Set a date.** The President and Congress should set a deadline, and I would pick the end of 2027, by which federal systems and the most critical software in each of the 16 infrastructure sectors have been through an AI-assisted assessment and had their known critical flaws fixed or walled off. Walling off counts: pulling a controller off the open internet or changing a factory password closes a hole as surely as a patch. The banking system should be first in line. A deadline will be missed in places. Y2K’s was too, and it still got the work done.

2. **Publish the scoreboard.** In 1998 the Department of Energy asked the electric industry’s reliability council to report every utility’s readiness, and the council published quarterly lists of who was ready and who was not. Each sector’s lead agency, Energy for the grid and EPA for water among them, should do the same now. GOLD EAGLE should publish what it counts: flaws received, flaws fixed and the median days between. The public numbers should be totals, not names, because a list of who has not patched is a list of targets.

3. **Pay for repairs.** CSIS asks Congress to fund security for open-source software, small businesses and local utilities. Congress should write the appropriation so the money follows repairs that are tested and installed, because the country now has far more bug reports than patches. The volunteers who maintain code the whole economy depends on should not have to choose between their day jobs and a queue of machine-written bug reports. And if ever there was a case for a standalone appropriation that moves on its own, without waiting for the next full spending bill, this is it.

4. **Bring back the 1998 safe harbor.** That year Congress passed the Year 2000 Information and Readiness Disclosure Act. It limited when a company’s readiness statements could be used against it in court, exempted joint repair work from the antitrust laws, and kept voluntarily shared readiness information out of FOIA requests and lawsuits. RAND points to those protections as part of why Y2K worked. A narrow, time-limited version for AI-found vulnerabilities would let utilities and vendors compare notes without calling their lawyers first.

5. **Give the States a seat.** GOLD EAGLE should bring in state security chiefs and state utility regulators and pass prioritized warnings to them. It is the States that oversee the water plant in a county seat.

6. **Buy hardened software.** CSIS recommends that OMB set baseline security requirements, developed with the AI labs, and apply them to federal purchases and contractors six months later. Few customers buy more software than the federal government, and it should act like it.

7. **Run the drill.** The September 1999 utility drill assumed the phones would fail and made people practice anyway. A national exercise built around a real AI-found flaw in a real control system would show which parts of the plan exist only on paper.

## West Virginia can start now

West Virginia need not wait for Washington. What follows would work in any State, and West Virginia already has two pieces of it in place.

The first is House Bill 5638, which Governor Morrisey signed this spring and which took effect in June. It created a Cybersecurity Office inside the Office of Technology, led by the State’s chief information security officer, and gave that officer power to set the type, scope and frequency of risk assessments for the state agencies it covers. Each covered agency must sit for an annual program review before November 30, and the officer reports to the Governor and the Legislature’s Joint Committee on Government and Finance by December 1. The assessments are exempt from the public records law, as they should be. The law does not reach counties, cities or utilities, although local governments may join the program voluntarily for a fee.

The second is the Public Service Commission. In May 2024, after the attacks on water controllers I described above, the PSC ordered the water and sewer utilities it regulates to assess their cyber risks within 60 days, write long-term security plans, and name an employee responsible for carrying them out. “This is a seriously developing problem across the nation,” Chairman Charlotte Lane said at the time.

Both are foundations, and neither is a campaign. Six steps would build one.

1. **Use existing authority.** The security officer can already set assessment requirements for covered agencies without a new law. The Governor can direct that every covered agency’s internet-facing systems receive an AI-assisted assessment before the November 2027 review, and that the December report count flaws found, flaws fixed and how long the fixes took. PHP2Shell is a fair test. Within a day of a warning like that one, the Office should be able to tell the Governor which state systems run PHP, on which versions, and when each will be patched.

2. **Bring counties in.** The Legislature should appropriate enough to waive the fee for counties, cities and public service districts that join the state program, and enough for the Cybersecurity Office to hire the people who will serve them, so that a county clerk’s office is not left to fend for itself.

3. **Make the PSC the scoreboard.** The PSC should follow its 2024 order with periodic, confidential readiness reports from the utilities it regulates: how many control devices are reachable from the internet, whether factory passwords are gone, and how many critical patches are outstanding. The Legislature should make explicit by statute that these filings are shielded from public records requests to the same degree as the Cybersecurity Office’s assessments.

4. **Fund a hardening corps.** WVU’s Cyber-Resilience Resource Center, where staff experts work alongside West Virginia student fellows and interns, has been doing little- or no-cost assessments for small public service districts, including the Red Sulphur district, which serves about 5,350 people in Monroe County, checking remote access points, printers, phones and other connected devices. With AI-assisted tools, a team like that could cover far more ground. The State should fund it to visit every small water and sewer system in West Virginia, and I see no reason Marshall University should not be part of the effort too.

5. **Take the free help.** Federal agencies, DARPA and the AI companies are offering free scanning, free tools and free model access to state and local governments. The Office of Technology should enroll in every legitimate program and report to the Legislature which ones it joined.

6. **Run our own drill.** The Emergency Management Division, the National Guard, the PSC, our largest electric utilities and a handful of rural water districts should run a West Virginia exercise built on a realistic attack on a control system, and publish what broke.

If the Legislature does only one of these things in 2027, it should be the second. Counties and public service districts are where the inventory is thinnest and the budgets are smallest, and a funded fee waiver is the quickest way to bring them under a program the State already runs.

## The case against me

Six objections deserve an answer.

The strongest comes from my favorite source. RAND warns that the Y2K analogy only goes so far. Y2K was one kind of defect that behaved the same way every time and could be explained to a city council in a sentence. Today’s problem is dozens of kinds of defects, and the other side is a thinking adversary who adapts. A date I pick out of the air can hardly carry the weight of the calendar turning over. I accept all of that. My answer is that an artificial deadline still does what deadlines do, which is force budgets and rank priorities, and that the real clock, an adversary with these tools, is running whether or not we name it.

Second, the National Academies think attackers hold the edge for now. I agree, and it is the best argument for hurrying I know.

Third, a found flaw is a far cry from a fixed one, and a machine-written patch can be a bad patch. DARPA’s systems fixed 43 of the 54 planted flaws they found, which is impressive and is also short of all of them, and they did it in a contest, a long way from a working power plant. Industrial control systems cannot be rebooted at will like a laptop, and much of their code is proprietary, so the operator may not be able to see it at all. RAND makes the deeper point that many operators do not know what software they run, and no one can harden what has not been inventoried. That is why my proposals start with inventory, counting and money for repairs, and why some of the most important fixes, like changing a factory password or pulling a controller off the open internet, require no patch at all.

Fourth, many of the impressive numbers here come from the AI companies themselves. Glasswing’s 10,000 findings are Anthropic’s count, and I have not seen an independent audit of them. The Government Accountability Office found in November that “there are no widely accepted evaluation criteria for assessing offensive or defensive capabilities of generative AI.” I have tried to say whose number each one is.

Fifth, a rushed campaign can do its own damage. A bad patch can take down the very service it was meant to protect, and staff pulled onto a deadline are staff pulled off incident response. That argues for ranking the work by risk, testing fixes before they go live and rolling them out in stages. It does not argue for waiting.

Finally, PHP2Shell cuts against me in one respect. The researchers did everything right, and the secret still got out a day early. Any national campaign has to assume that some fixes will be public before most people have installed them, which is one more reason to know in advance what you are running.

## Lose the sleep now

The reward for getting Y2K right was that nothing happened, and people decided it had been a hoax. I am hoping for the same reward. If we do this well, in a few years somebody will write that the AI security panic of 2026 was overblown, and the people who spent their nights checking code and changing passwords will smile and let them say it.

So yes, it is keeping me up. It should keep a few more of us up, in Charleston and in Washington, long enough to get the work organized. We did this once. Let’s get off our butts and do it again.

## Sources

· RAND, [Hardening Critical Infrastructure Software in an Era of Rapid AI Advancement](https://www.rand.org/pubs/perspectives/PEA4957-1.html) (Aug. 27, 2026), and [full PDF](https://www.rand.org/content/dam/rand/pubs/perspectives/PEA4900/PEA4957-1/RAND_PEA4957-1.pdf)

· National Academies, [Implications of Recent Advancements in Artificial Intelligence for Cybersecurity](https://nap.nationalacademies.org/resource/29493/interactive/) (2026)

· CSIS, [Making AI Work for Cyber Defenders](https://www.csis.org/analysis/making-ai-work-cyber-defenders-strategy-strengthening-us-cybersecurity) (July 15, 2026)

· Government Accountability Office, [AI and Cybersecurity: Technologies Can Magnify Cyberattacks and Enhance Cyber Defense, GAO-27-108458](https://www.gao.gov/assets/gao-27-108458.pdf) (Nov. 20, 2026)

· Google Threat Intelligence Group, [The era of autonomous attacks has arrived](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/gtig-ai-threat-tracker-q4-2026/) (Nov. 16, 2026)

· DARPA, [AI Cyber Challenge results](https://www.darpa.mil/news/2025/aixcc-results) (Aug. 8, 2025)

· White House, [GOLD EAGLE announcement](https://www.whitehouse.gov/releases/2026/07/white-house-launches-gold-eagle-initiative-for-unprecedented-cybersecurity-vulnerability-coordination/) (July 14, 2026)

· Anthropic, [Claude Mythos Preview technical report](https://www.anthropic.com/research/mythos-preview) (Apr. 7, 2026)

· Anthropic, [Expanding Project Glasswing](https://www.anthropic.com/news/expanding-project-glasswing) (June 2, 2026)

· Anthropic, [Introducing the Anthropic Cyber Mission](https://www.anthropic.com/news/anthropic-cyber-mission) (Oct. 8, 2026)

· Wiz Research, [PHP2Shell: AI uncovers critical RCE vulnerabilities](https://www.wiz.io/blog/php2shell-php-rce) (Oct. 21, 2026)

· The Hacker News, [PHP Issues Emergency Patches for Two Critical PHP2Shell RCE Flaws](https://thehackernews.com/2026/10/php-issues-emergency-patches-for-two.html) (Oct. 21, 2026)

· Huntress, [Rapid Response: php2shell](https://www.huntress.com/blog/php2shell-leaked-critical-php-vulnerabilities) (Oct. 21, 2026)

· Tenable, [php2shell FAQ](https://www.tenable.com/blog/php2shell-cve-2026-109618-cve-2026-109619-frequently-asked-questions-about-critical-php-remote) (Oct. 2026)

· CyberScoop, [PHP releases emergency fixes for 2 critical vulnerabilities](https://cyberscoop.com/php-emergency-patches-php2shell-vulnerabilities/) (Oct. 21, 2026)

· SecurityWeek, [PHP2Shell Patches Land as First Exploitation Attempts Hit Sensors](https://www.securityweek.com/php2shell-patches-land-as-first-exploitation-attempts-hit-sensors/) (Oct. 21, 2026)

· SecurityWeek, [PHP2Shell Exploited in Destructive Check Point Gateway Attacks](https://www.securityweek.com/php2shell-exploited-in-destructive-check-point-gateway-attacks/) (Nov. 13, 2026)

· Check Point Research, [PHP2Shell Exploitation on Check Point Gateway](https://research.checkpoint.com/2026/php2shell-exploitation-on-check-point-gateway/) (Nov. 12, 2026)

· PHP Foundation, [Today’s PHP Security Release, and How We’re Strengthening PHP Security](https://thephp.foundation/blog/2026/10/21/todays-php-security-release-and-how-were-strengthening-php-security/) (Oct. 21, 2026)

· AWS Security Blog, [Amazon Threat Intelligence identifies PHP2Shell exploitation prior to public disclosure in MadPot](https://aws.amazon.com/blogs/security/amazon-threat-intelligence-identifies-php2shell-exploitation-prior-to-public-disclosure-in-madpot/) (Oct. 21, 2026)

· SC Media, [CISA advises orgs to patch PHP2Shell bugs immediately](https://www.scworld.com/news/cisa-advises-orgs-to-patch-php2shell-bugs-immediately) (Oct. 21, 2026)

· Google Cloud, [Responding to core PHP vulnerabilities](https://cloud.google.com/blog/products/identity-security/responding-to-core-php-vulnerabilities-cve-2026-109618-cve-2026-109619) (Oct. 21, 2026)

· OpenAI, [Patch the Planet](https://openai.com/index/patch-the-planet) (June 22, 2026); Trail of Bits, [Patch the Planet](https://trailofbits.com/patch-the-planet/)

· HackerNoon, [NSA says patch or go offline as AI-found PHP2Shell flaws reach 70% of the web](https://hackernoon.com/nsa-says-patch-or-go-offline-as-ai-found-php2shell-flaws-reach-70percent-of-the-web) (Oct. 2026), citing VirusTotal’s count of version-visible servers

· PPC Land, [OpenAI says GPT-5.6 Sol found a PHP flaw before attackers did](https://ppc.land/openai-says-gpt-5-6-sol-found-a-php-flaw-before-attackers-did/) (Oct. 2026)

· Precursor Security, [PHP2Shell live blog](https://www.precursorsecurity.com/blog/php2shell-critical-php-rce-vulnerabilities) (Oct. 21, 2026)

· W3Techs, [Usage statistics of PHP for websites](https://w3techs.com/technologies/details/pl-php) (accessed Nov. 27, 2026)

· CISA, NSA, FBI, EPA and partners, [IRGC-Affiliated Cyber Actors Exploit PLCs](https://media.defense.gov/2023/Dec/04/2003350920/-1/-1/0/CSA-IRGC-AFFILIATED-CYBER-ACTORS-EXPLOIT-PLCS-IN-MULTIPLE-SECTORS.PDF) (Dec. 2023)

· Cloud Security Alliance, [The AI Vulnerability Storm](https://cloudsecurityalliance.org/artifacts/the-ai-vulnerability-storm) (May 2026)

· Dark Reading, [CSA: CISOs Should Prepare for Post-Mythos Exploit Storm](https://darkreading.com/cloud-security/csa-cisos-prepare-post-mythos-exploit-storm) (Apr. 13, 2026)

· Forrester, [Project Glasswing Shows That AI Will Break the Vulnerability Management Playbook](https://www.forrester.com/blogs/project-glasswing-shows-that-ai-will-break-the-vulnerability-management-playbook)

· Software Strategies Blog, [summary of Gartner’s 3Q26 information security forecast](https://softwarestrategiesblog.com/2026/10/05/gartner-3q26-information-security-forecast-post-quantum-firewalls-2030/) (Oct. 5, 2026)

· Smithsonian, [Y2K](https://www.si.edu/spotlight/y2k)

· NERC, [Preparing the Electric Power Systems of North America for Transition to the Year 2000](https://www.nrc.gov/docs/ml0037/ML003731216.pdf) (Nov. 1999)

· Congress.gov, [S. 2392, Year 2000 Information and Readiness Disclosure Act](https://www.congress.gov/bill/105th-congress/senate-bill/2392) (1998)

· West Virginia Legislature, [H.B. 5638, enrolled](https://code.wvlegislature.gov/signed_bills/2026/2026-RS-HB5638-ENR_signed.pdf) (2026); StateScoop, [West Virginia gives CISO greater authority](https://statescoop.com/west-virginia-cybersecurity-office-ciso-bill/)

· West Virginia Public Broadcasting, [Water, Sewer Providers Must Assess Security Risks As Cyberattacks Rise](https://wvpublic.org/water-sewer-providers-must-assess-security-risks-as-cyberattacks-rise/?amp=1) (May 17, 2024)

· WVU Government Relations, [Supporting the systems West Virginia relies on](https://governmentrelations.wvu.edu/let-s-go-ledger/2026/02/24/supporting-the-systems-west-virginia-relies-on) (Feb. 24, 2026)

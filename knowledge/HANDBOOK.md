# The marketing handbook: from a blank page to a running, measured programme

Built 22 December 2026 from the study’s checked digests (the study’s digests (not in this kit) to D4 and the six D5 files). It is general: for any product, company or idea, business to business (B2B) and business to consumer (B2C). It gives no advice to any particular firm. Use it with the fill in worksheets (kb/worksheets/, 00 to 10) and the test protocol (kb/TEST_PROTOCOL.md).

## How to use it

* Ten steps, in order. Each step says what to do, how the B2B and B2C tracks differ, the evidence for each move, the common mistakes, the numbers to watch, and the worksheet the step fills.
* A citation reads (angle T rank, grade). (22 T3, A) means technique 3 of angle 22, graded A. “22 §9” is angle 22 section 9, the study’s decision rule convention. Angle numbers follow the study’s map (the study’s map of 45 angles, listed in `SOURCES.md`). Where an angle’s digest gives an idea rather than a technique, it is cited as I (42 I1).
* **Every go or stop line in this handbook is a decision rule chosen by the study, set to be strict. None is a finding from a source.** Replace each floor with the rate your own economics need where you can.
* Start the one page plan (worksheet 00) on day one and fill it as you go; it is the frame for everything else (24 T1, A for the design of one trial, weak on sales).

## Part 0. Ground rules

### 0.1 How sure is each claim

| Grade | Meaning |
|---|---|
| A | Tested and read in full: an experiment or large data study whose methods and results the reader opened |
| B | Tested, known in part: from an abstract, a summary or the author’s own account |
| C | A practitioner or vendor with numbers, no comparison group |
| D | Widely repeated opinion |
| E | One person’s claim |

“A as rules” means a platform’s or regulator’s own text, read in full; it binds, but it is not an effect size.

### 0.2 Reading small numbers (22 §9)

* Write every count under about a hundred as “x of n” with its interval, never as a bare percentage.
* **Adjusted Wald 95 percent interval, by hand:** p̃ = (x + 2) ÷ (n + 4); half width = 1.96 × √(p̃ × (1 minus p̃) ÷ (n + 4)); the interval runs from p̃ minus to p̃ plus the half width, never below 0 or above 100 percent. At 5 to 15 users its average coverage of a nominal 95 percent was 96.69 percent, against 72.06 percent for the plain formula (22 T5, A).
* Worked: 12 of 300. p̃ = 14 ÷ 304 = 0.046; half width = 1.96 × √(0.046 × 0.954 ÷ 304) = 0.024; interval 2.2 to 7.0 percent.
* **A zero:** the rule of three. The true rate is probably under 3 ÷ n (0 of 20: under 15 percent; the exact one sided limit is 13.9 percent) (22 T5, A).
* **Go** when the lower bound clears the floor the line is meant to show. **Stop** when the upper bound falls below it. **Neither** in between: change one thing and rerun with fresh people. A count that only equals the floor means continue. Where a count clears by less than a tenth of a point, take the next count up.
* **Two arms compared:** go only at twice the rate with at least 40 actions in the leading arm. Arithmetic: 40 against 20 in arms of 200 gives a pooled rate of 15 percent, standard error √(0.15 × 0.85 × 2 ÷ 200) = 0.0357, z = 2.80, p ≈ 0.005 (2, decision rules). As raw counts, 40 against 20 gives z = 2.58, two sided p ≈ 0.0098, exact 0.013. A lead of 1.5 times short of that line is a retest; 20 against 10 gives p ≈ 0.07; 2 against 1 is chance.
* **Noise between periods:** at 5 a week only a tripling can be told from noise; from 10 you need 23; from 20, 36; from 50, 73 (9 T2, A). Below these, report counts and decide nothing.
* With a dozen people the rule can often show a go but rarely a stop, so most stop lines are judgements to rethink, not proof of a low rate.
* **A go line is a threshold, never an estimate.** Never write one into a forecast as if it were a measured rate (32, what the check changed).
* At small counts surprising winners are usually exaggerated: true 5 percent effects appear as 23 percent when they reach significance (22 T9, A).

### 0.3 The ethical floor

Dark patterns work: mild ones raised acceptance from 11.3 to 25.8 percent in one experiment (11 T1, A, hypothetical enrolment, never retested as such). That is why the floor must be written before the plan. The study records techniques that work but carry legal or ethical risk; a client decides against its own lines, and deception is never acceptable. The file is not legal advice: take every “does this bind us” question to a lawyer (11).

| Device | What the evidence says | The risk |
|---|---|---|
| False scarcity, countdowns, resetting timers | A countdown had no significant effect (14.3 against 14.8 percent, p = 0.78) (11 T8, A); vendor tests credit true scarcity with +2.9 percent and urgency +1.5 percent revenue per visitor (41 T3, B) | Deceptive (US FTC staff report; banned outright in the EU, UCPD Annex I point 7) |
| Fake, bought, gated or rewarded reviews | Displayed ratings moved revenue for independent restaurants, not chains (45 T2, A) | FTC 2024 rule; Google forbids any incentive or selective asking (45 T2, A as rules) |
| Undisclosed paid endorsements, gifts to reviewers | Disclosure costs a little persuasion (16 T6, B) | Unlawful in the US; the merchant must monitor partners (40 T10, rule) |
| Roll over trials that charge by default | Cut take up 35 percent; revenue gain not significant over 16 months (15 T7, A) | A dark pattern; cancellation law |
| “Not now” as the only alternative, confirmshaming | Confirmshaming alone raised acceptance 14.8 to 19.6 percent (11 T1, A) | Named by regulators |
| Streaks, loss messages, reward loops for minors | Listed among features off by default for minors (11 T2, A) | EU guidelines, UK ICO, COPPA |
| Marketing aimed at children | Rules, not effects (11 T6, A) | CAP Code, COPPA, FTC, EU |
| Cold email with no legal basis | Country rules differ (11 T5, A) | Up to $53,088 per email in the US (FTC, January 2024); consent rules in Canada, UK, EU |
| Hard to leave | Default cancellation of fraudulent subscriptions reached 99.8 percent, 63.4 points above active cancellation (11 T9, B) | Subscription law; regulators |
| Drip pricing, invented “was” prices, false low stock | Not needed (37, ruled out) | Deceptive |
| Shame and minority norms | The minority norm worked best in one tax letter test by shaming (2 T8, B) | Ethical; trust |
| Unlabelled AI, AI testimonials | Disclosure cut clicks 31.5 percent in one summary (12 T2, B) | EU AI Act labels; FTC rule (11 T10, A) |
| Bluffing about alternatives in negotiation | Works short run | Deception, sometimes fraud (35, ruled out) |
| Biometric and facial coding pretests | Added nothing over a survey in the one market test, except fMRI in one small study (43 T7, A) | Biometric data law (GDPR; Illinois BIPA, from memory) |

**The checks that go with every plan:** every prompt has a “No” as short, visible and final as “Yes” (11 T1); proof on file before any claim goes out (11 T3, A); testimonials only in the endorser’s words, connection disclosed (11 T4); law mapped by country before the first send (11 T5); market to the adult (11 T6); collect the least data (11 T7); deadlines only when true, with the reason (11 T8); leaving as easy as joining (11 T9); say when it is AI (11 T10). **The test:** the dark pattern walk through (TEST_PROTOCOL.md, test 0): go at zero failed symmetry checks.

### 0.4 Where B2B and B2C differ

| | B2B (a committee, a long cycle) | B2C (one person, a short cycle) |
|---|---|---|
| Who decides | Several roles: user, champion, signer; ask each separately (22 T3) | One person or a household; payer and user may differ (15 T4, B) |
| When they buy | Most accounts are out of market at any moment, so stay known all year and ask in the window (14 T2, B) | Purchase frequency and the habit replaced set the rhythm (24 skeleton, section 1) |
| What persuades | Checkable proof, a trial and a peer user outweigh the seller (14 T3, B) | Reviews, a free first use, a friend’s word (19 T5; 23 T1; 15 T3) |
| Relationships | Pay most where exchange is risky, long and personal: tie to objective performance r = .36 in business, .25 in consumer markets (42 I4, A) | Points schemes mostly reward people who would have bought anyway (42 I4) |
| Time for a test | About 12 to 20 weeks in order; a 45 day proposal window (22 §9) | About 4 to 6 weeks |
| Readable samples | 10 written proposals; 100 named accounts | 200 to 300 targeted visitors per version |
| Retention unit | The account, renewal date, two named users (34 T1) | The person, by sign up week, day 7 and day 30 (19 T1) |
| Evidence depth | Thinner: many B2B forms are inference from consumer or health evidence, marked as such | Deeper: most experiments are consumer |

### 0.5 The order of work

| Step | What it settles | Worksheet | Its test (TEST_PROTOCOL.md) |
|---|---|---|---|
| 0 | The ethics floor and the plan frame | 00 | Dark pattern walk through |
| 1 | Who buys, what they do now, how many | 01 | Problem interviews; count check |
| 2 | Position and message | 02 | Message check; frame test |
| 3 | Channels | 03 | Three channel test |
| 4 | Price and package | 04 | Binding offer test |
| 5 | Launch | 05 | Hand carried launch |
| 6 | Convert | 06 | Watched walk through; first sales conversations |
| 7 | Keep and renew | 07 | Return test; renewal readiness check |
| 8 | Referral and partnership | 08 | Nomination seeding test; partner screen |
| 9 | Measure and decide | 09 | Count plan dry run |
| 10 | Budget and organise | 10 | The plan sprint |

**Which bet runs first** (a rule chosen by the study, 24 skeleton 5a): (1) a bet another depends on; (2) then the bet testing the riskiest belief; (3) among those, rank by expected effect on the value number against hours and money, and run the cheapest decisive test first (decisive: a go or stop would change what you do next); (4) range, availability, first use and price before anything that buys or asks for reach; (5) at most two bets at once for a team of one. The merged order for a new concept: the ethics walk through first, then the plan sprint’s most important bet, then the one act test at 100 people where reach allows, at 30 only where it does not (11; 24; 26).

## Step 1. Understand the buyer and the market

**The point:** what people say they will buy is a poor forecast, worst for new things; learn from what they did, size from buyers you can count, and write the test before you run it (22, in one line).

### What to do

| # | Move | Evidence and size | Cite |
|---|---|---|---|
| 1 | Write the decision sheet before any research: the concept in one sentence; the three riskiest beliefs; for each, “At least X of Y [named kind of person] will Z by [date]”, X set from the economics | Founders taught the whole routine pivoted more (19 against 11 firms); firms earning revenue were nearly equal (9 against 8) and the revenue averages rest on those 17 firms and one outlier, so the trial shows changed decisions, not higher sales; a 2024 replication of 759 firms found more weak ideas ended (a partial change of result, not a repeat) | (22 T1, A for the routine; the line alone untested); (41 T2, B for 2024) |
| 2 | Describe the market from public counts before any persona: censuses, national surveys, device and data cost, channel use tables by country, latest edition | A rule of description; a population is the top of a funnel, not buyers | (10, build rules, A to C); (32, ruled out) |
| 3 | Define the market as everyone who buys the category; narrow your reach, not your brand | Share growth is about three parts more buyers to one part more loyalty (1,093 UK share changes, packaged goods); the top fifth of buyers give about 40 percent of sales in a quarter, just over 50 in a year, just over 60 in five years, never 80 | (1 T2, A for one case, B for the pattern); (1 T3, B); (42 I2, B) |
| 4 | Segment by the buyer’s current solution (and by generation, language and practice), not by ethnicity or country culture scores | Country explains a small share of individual values; cultural value adaptation r about .05, unreliable | (29 T2, B); (10 T4, A and B); (10 T5, B) |
| 5 | Interview about the last real time: about 12 people per kind of buyer, until three in a row add nothing; listen for the job in the newest customers’ own words (1 T10, D) | Code saturation at 9 interviews (91 percent of codes); by 12 interviews 88 percent of emergent and 97 percent of important themes; finds reasons, never frequencies or prices | (22 T3, A and B) |
| 6 | Ask for a behaviour, never an intention: climb a ladder of commitment (time, introduction, deposit, signed pilot) | 15.3 percent stated intent against 5.7 percent purchase within a year; hypothetical willingness to pay 21 percent above real; a stated “yes” is at most about a third of a buyer; divide a stated price by about 1.2, as a ceiling | (22 T2, A); (44 I3, A and B) |
| 7 | List the moments people start looking (category entry points), five to eight, in buyers’ words | In US business insurance more linked moments went with lower stated switching in 16 of 17 products; correlational, intentions only | (1 T1, B) |
| 8 | Watch five people use it, fix, watch five more | Five users find 85 percent of problems on average, but any one set can find as little as 55 percent | (22 T4, C and B) |
| 9 | Survey only after interviews, pretested, one idea a question, with trap items; never call it market share | In an opt in poll 12 percent of under 30s claimed a nuclear submarine licence | (22 T8, D and A) |
| 10 | Never use synthetic (AI) respondents as evidence; use AI to prepare and sort | AI panels erred 12 points on average across nearly 300 questions | (12 T3, A) |
| 11 | Build the competitor map from the buyer’s last real choice, with “do nothing” in the first row | About 40 to 60 percent of lost B2B deals ended in no decision (one firm’s data); managers named on average 3.07 major competitors | (32 T7, B and C) |
| 12 | Map the buyer’s loops, not a funnel; cut the waiting at each step | A seller’s simulation of stated preference, never retested | (24 T7, B description, C) |
| 13 | Personas only as counted segments; journey maps only from evidence, one kind of customer and one scenario at a time | No study shows mapping improves results; 21 invented traits would match about 134 people in the US (an illustration) | (36 T8, D); (36 T6, D) |
| 14 | Share buyer intelligence across the whole firm on a rhythm, judged by objective results | Market orientation correlates r = .32 with performance (114 studies), cross sectional, partly self rated | (42 I1, A) |

**Sizing and forecasting** (worksheet 01, Part C, copies angle 32’s worksheet in full):

| # | Move | Evidence and size | Cite |
|---|---|---|---|
| 15 | Forecast from the outside view first: 3 to 10 comparable past launches, low, middle, high | Structured analogies cut error 57 percent (3 papers); analogous growth trends cut first year error for new pharmaceuticals 43 percent | (32 T1, A) |
| 16 | Size bottom up from buyers you can count; any top down figure is a ceiling, labelled so | No study compares accuracy for products | (32 T2, D and C) |
| 17 | Write the forecast as a chain of named rates, each marked measured (x of n, date) or guessed; recompute every two weeks | Decomposition cut error 35 percent (17 papers); avoiding judgemental adjustment cut error 64 percent (one paper) | (32 T3, A) |
| 18 | Give a range; budget and promise on the low case | Firms say forecasts for products new to the world were about 40 percent accurate (self report); rail riders averaged about half the forecast | (32 T4, C and A) |
| 19 | Never fit a diffusion curve to early data | With five years of data a fitted Bass curve erred 19.52 points at five years against 17.28 for a naive rule; year one is about 1.5 to 2.4 percent of eventual adopters | (32 T5, A) |
| 20 | Plan for a long flat start; watch for takeoff at a small share | Mean time to takeoff 6.0 years (117 product country cases); US takeoff at about 2.5 to 3 percent of households | (32 T6, A) |
| 21 | Run the sum check: if every player’s plan adds to more than the market, name whose share falls | Listed online advertising firms implied about $523 billion of 2025 revenue against a $466 billion forecast | (32 T8, C) |
| 22 | Quote honest base rates, never the “80 to 90 percent fail” myth | About 40 percent of launched products fall short (B at most); establishments survive 79.6, 50.2 and 34.6 percent at one, five and ten years | (32 T9, A and B) |

### The two tracks

* **B2B:** interview each committee role separately, 8 to 12 per role, the signer’s answers weighing most (22 T3). Count accounts, not people; the serviceable count is accounts you can name with a decider and a budget line; the commonest error is assuming a budget line exists (32 T2). Ask “who decides, and when do they next meet?” early (7 T3).
* **B2C:** 12 recent switchers (bought in the last 30 to 90 days) on a timeline (22 T3). Count households with the problem, then cut by what your real channels reach; the commonest error is taking a population for an audience (32 T2). Name the user and the payer separately (15 T4, B).

### Common mistakes

* Reading “would you buy this?” as demand (stated intent overstated purchase about 2.7 times in one panel) (22, ruled out).
* Surveying your warm list and calling it the market; answers from your own sign ups describe your reach, not the market (29 T2).
* Focus groups as the first step; reusing interviewees as a clean sample (22, ruled out).
* “Just 1 percent of a huge market”: the share is the whole answer and it is guessed (32, ruled out).
* Rich, invented personas that breed false confidence (36 T8).

### Numbers to watch

Interviews describing a costly recent episode, of 12; commitments taken, of 12; the count check, of 30; low, middle and high obtainable; which rate in the chain is still guessed.

**Output:** worksheet 01 (buyer and market). **Tests:** problem interviews and the count check (TEST_PROTOCOL.md, tests 1 and 1a).

## Step 2. Position and message

**The point:** position against what buyers would really do without you, frame by a pattern they know, make one promise you keep, and decide wording only by a test the count can read (1; 2, in one line).

### Position

| # | Move | Evidence and size | Cite |
|---|---|---|---|
| 1 | Position in order: the real alternatives (including doing nothing), your differences, the value each gives, who cares most, then the frame, last | The method is untested; the premise that the frame changes expectations is A | (1 T5, D); (44, Dunford row) |
| 2 | Borrow a known frame by its pattern and say which part is like what; never use a rival’s name | Camera frame first: 74 percent called the product a camera; scanner frame first: 32 percent; explicit mapping only “somewhat mitigated” the first label. Comparison wins attention at a cost to belief (about 77 studies) | (1 T4, A); (44, Ries and Trout row, B) |
| 3 | Do not race to be first; never claim “first” or “only” without proof | Market pioneers failed 47 percent of the time and led 11 percent of 36 categories; early leaders failed 8 percent and led 53 percent, entering on average 13 years later. Early leaders are picked by their share in the growth phase, so part of their success is built into the definition: the study shows pioneers fail often, not that entering later causes success; it tests market entry, not Ries and Trout’s “first in the mind” | (1 T9, A); (44, Ries and Trout row) |
| 4 | Make one plain promise you can keep | Buyers sent $5.60 to $5.70 of $10 with an unenforceable guarantee against $1.80 to $2.70 without; students, lab money, never retested | (1 T8, B) |
| 5 | Sell the finished result as a process (before, during, after); for a service, productise it: specified, named, one stated price, understood on one screen | Of firms that already get referrals, 51.9 percent of buyers had ruled out a referred firm before speaking, 43.6 percent of those because they could not see how it would help | (1 T7, B); (31 T1, D and C) |
| 6 | Make a service picturable: write the first use as a minute by minute scene with one real image | Mental intangibility and generality drive perceived risk (surveys) | (31 T2, B) |
| 7 | Do not stake the plan on being seen as unique | On average 18 percent of those who find a brand acceptable call it “different”; differentiation against distinctiveness is unsettled | (1, ruled out, C); (42 I6) |
| 8 | Choose one or two recognisable assets and never change them casually | Characters, logos and styled names were most ownable of 1,281 elements; colour least; no sales effect measured | (1 T6, B) |
| 9 | One master name, plain product names; a separate name only for poor fit, real risk or findability | Among 113 large US firms one corporate name went with higher valuations; the authors draw no general rule | (31 T3, A correlation, D for a small firm) |
| 10 | Claim only what you can show today; keep every surface saying the same true thing | Inconsistency lowered attitudes through perceived hypocrisy (mixed replication) | (26 T8, D and B) |
| 11 | Values or faith signals: test them on the people you do not mean to reach | A religious symbol lowered perceived quality among less religious viewers (6.51 to 5.82, directional) and raised it among the strongly religious (6.24 to 6.93); one experiment of about 157 people, replicated once by the same team | (26 T7, A) |

### Identity

| # | Move | Evidence and size | Cite |
|---|---|---|---|
| 12 | Decide the mark’s one job (be recognised, be liked, or signal one attribute), then design for it; secure copyright assignment and font licences | Recognition logos were “very natural, very harmonious, and moderately elaborate” (195 logos) | (38 T1, B and A) |
| 13 | Match shape and type to the attribute the message stresses, never against it | Round shoe mark: comfort 6.50 against 5.35 angular (9 point scales); a headline stressing the fitted attribute raised liking 6.50 against 5.82 | (38 T4, A, one paper) |
| 14 | A new brand says what it sells in the line under its mark; keep the name itself suggestive or invented and sayable on first sight (38 T3, B) | Descriptive logos improved evaluations, “considerably attenuated” for familiar brands; descriptive names are weak in trademark law | (38 T2, B; official rule) |
| 15 | Choose colour for fit and ownership, never for a promised lift; set every word for legibility | The best known colour effect failed replication (640 people, nine projects); hard to read fonts had no effect across 16 replications | (38 T7, B); (38 T8, B) |
| 16 | Redesign by evolution; rebrand only when something real changes | Tropicana’s pack change: sales down 20 percent in two months; the average rebrand drew a small positive investor return (2.46 percent, reported) | (38 T5, B); (38 T6, B) |

### Message

| # | Move | Evidence and size | Cite |
|---|---|---|---|
| 17 | Change what people are asked to do before changing how you ask: remove a decision, set a sensible default, one obvious step | Decision structure d = 0.55, defaults d = 0.62 before bias correction; average nudges near zero after correction (d = 0.04 to 0.11); messages in 126 government trials moved action 1.4 points on 17.3 | (2 T1, A and B); (2 T2, A) |
| 18 | Nobody can pick winning wording; test only what the count can show and judge by an action | The median journal arm of 484 could detect only 6.3 points; neither experts nor lay people predicted the winner | (2 T2, A and B) |
| 19 | Open with one true person in the reader’s situation, one checkable proof, one ask | Narrative against non narrative: beliefs r = .17, attitudes .19, intentions .17 | (2 T3, B) |
| 20 | Give something real first, with nothing asked, to people new to you who showed interest; ask later, once | 9,846 letters: giving 12 percent with no gift, 14 with a small gift, 21 with a large one; no drop at the next mailing | (2 T4, A; replication not read) |
| 21 | Say what the reader gains; never frame by loss | Loss against gain framing: mean r = .01 across 219 studies | (2 T7, B) |
| 22 | State a true norm in one sentence, only once it is true | “Nine out of ten” raised tax payment 1.3 percent; false or small norms backfire | (2 T8, B) |
| 23 | Concrete, specific, honest headlines; no word tricks | Each negative word raised clicks 2.3 percent relative (one publisher); clicks are not buyers | (2 T6, A) |
| 24 | Pair “free” with the hidden cost made small, in the same sentence | One lab study: free drew fewer sign ups than a small fee for a class an hour away (14.29 against 32.39 percent); not retested | (23 T3, A as read) |
| 25 | Make each piece worth sending to one person: useful today or moving, never angry or anxious | Practical utility and awe raised sharing of 6,956 news articles (awe +30 percent odds per standard deviation; anger raised it too, +34, but is ruled out) | (3 T9, A, mixed replication); (16 T2, C) |
| 26 | Nothing public should look machine made; nothing that stands for a person should be AI | AI images that looked like AI drew 0.62 percent clicks against 0.79 for those that did not; stated comfort with material made entirely by AI 12 percent, entirely by people 62 percent | (12 T1, A observational); (12 T2, A stated) |
| 27 | Brand early and more than once; among executions that brand clearly, choose the one people enjoy; keep a working ad running and judge it on memory when buyers are in market | Feelings to brand attitude β = .486; annoyance fades while memory stays | (43 T2, A); (43 T1, A) |
| 28 | Video: package for the watch, not the click; one idea per explaining video, under about six minutes | Median engagement at most 6 minutes regardless of length (correlational) | (39 T1, A for 2016 design); (39 T2, A for length) |

### The two tracks

* **B2B:** describe a new service by the known process it resembles and the part it changes (1 T4, no B2B experiment); open with a named reference customer’s problem and a number the committee can check (2 T3, inference); tailor by committee role, not psychological profile (12 T7, A); a plain, balanced mark used the same way on every proposal (38 T1, no B2B experiment).
* **B2C:** name the habit you replace (1 T5); a customer’s true before and after, one verifiable detail, one button (2 T3); write the page a recommending friend needs: what it teaches or does, how it sounds, whether it is safe, cost, time (15 T3, B to C).

### Common mistakes

* Testing word swaps on samples of 25 to 100: no field sized difference is detectable (2, unknowns).
* Loss, guilt or fear framing; invented social proof; priming tricks (failed in Many Labs) (2, ruled out).
* “Five times as many read the headline” (Ogilvy) and “five or ten times” multipliers (Hopkins): no published method (44).
* A fresh logo to refresh sales (38, ruled out); “blue means trust, red converts” (38, ruled out).
* Borrowing a famous brand’s name or assets: comparative claims cost belief, and app stores and trademark law forbid it (1, ruled out; 25, ruled out).

### Numbers to watch

Correct read backs of 10; correct descriptions of 50 in the frame test; category and attribute named of 30 in the five second read; brand named of 50 a few days later.

**Output:** worksheet 02. **Tests:** message check (test 2), frame test (test 2a), five second read and delayed brand linkage (test 2b).

## Step 3. Choose channels

**The point:** almost nothing spreads by itself (each adopter brings about 0.1 to 0.4 others where spread can be seen), so growth at small size is a seeding problem: pick one route where buyers already gather, work it by hand, and count (3, in one line).

### Principles

| # | Move | Evidence and size | Cite |
|---|---|---|---|
| 1 | Plan spread at a coefficient of about 0.1 to 0.4 extra users per user; count seeds, not shares | Mean cascade 1.1 to 1.4 people in seven domains; about 1 in 4,000 cascades reaches 100; no measured product shows a coefficient above 1 | (3 T5, A) |
| 2 | Choose one route and work it by hand for four weeks | “No one found success from more than three” (survivors) | (3 T7, C) |
| 3 | Find the first ten customers by name through your network and the rooms buyers use; not press | Of 23 B2B firms, 12 began through personal networks, 9 by going where customers were; press alone started 2 | (41 T4, C) |
| 4 | Write a channel ledger: each route’s terms confirmed on its own page, what one sale leaves, who owns the customer, hours a month; start at most two new routes | Illustrative $34 item: own store $30.10; large bookseller at 60 percent $12.40; distributor at 55 percent $7.30 before shipping | (28 T1, A for terms, rule the study’s) |
| 5 | Test three channels at once against a written line on the costliest honest action, then concentrate on the one that clears | Never compared with choosing by taste | (41 T5, D) |
| 6 | Seed the people a community names, not the famous or self described leaders | 24 trials with health professionals: opinion leaders alone or with other education gave a median 10.8 points more practice change (alone, 9.15 points with a range crossing zero); most connected and village elders did no better than random | (21 T1, A for health care); (3 T2, A design, mixed) |
| 7 | Use connectors for hearing, trusted users for deciding | Best connected seeds raised response about 39 to 53 percent over random (120 students, a token game); upper bounds | (21 T2, A) |
| 8 | Go through the institution or person that already holds the customers, in its own channel | Parent text sign up by own effort about 1 percent, simplified 11 percent, automatic enrolment by the school 95 percent (only an institution may enrol by default) | (30 T1, A and B) |
| 9 | Put a person behind the message where trust or schooling is thin | Texts alone did not raise learning; texts plus a weekly call raised it 0.121 SD (Botswana) | (30 T2, A); (10 T2, B) |
| 10 | Stay known to the whole category all year; ask for a decision only in the buying window | One Australian category: brands that stopped mass media fell 16 percent in a year, 25 in two (brands already declining fell fastest); but just over half of more than 150 split cable stop tests showed no difference within a year | (14 T2, B); (24 T4, B) |

### What each channel can do (and the evidence behind it)

| Channel | Use it when | Key evidence | Cite |
|---|---|---|---|
| Search | Buyers type the question | Never pay for your own name unless a rival bids (eBay recovered 99.5 percent of brand clicks free; non brand ads returned minus 63 percent); 96.55 percent of pages get no Google visits; search sent 26.57 percent of visits and AI assistants 0.60 percent (November 2026) | (4 T1, A); (4 T2, C); (4, ruled out) |
| Answer pages and AI answers | Questions with a direct answer | Quotations raised share of an AI answer from 19.5 to 27.8 in a laboratory engine; keyword stuffing lowered it | (4 T3, B) |
| Content | Finished work a partner can host | 13.9 percent of 1,042 content marketers report strong results (self report); not an engine at small size | (5 and 6, ruled out, C) |
| Organic social | You can give every post a one tap, tagged path to a free step | Cadence buys tickets: 2 to 5 posts a week up to 17 percent more views per post than one (within account); judge by starts, not views | (16 T1, rule); (16 T3, C) |
| Small creators and group admins | The goal is action; every gift or payment disclosed in the post (16 T6; 40 T10) | Smallest quarter of creators returned 17.85 per unit spent against 4.67 for the largest (one firm, code tracked, not rechecked) | (16 T5, A as read) |
| Messaging groups | An admin forwards one finished piece | About four in five items never leave their first group; of those that travel, 80 percent last no more than two days | (30 T4, A and B) |
| Email to people who asked | You have permission | Five texts a week against three raised opt outs 58 percent with no gain | (18 T2, A) |
| PR | You are unknown and have real news | A negative review raised unknown authors’ sales 45 percent (one data set); write the release as the accurate story; never “media value” | (20 T4, A); (20 T1, A association); (20 T7) |
| Events | A local host who already gathers people will run your kit | Organised festivals added voters at about $28 each; a film screening doubled HIV testing; both run by researchers | (33 T1, A design, B) |
| Local presence | Buyers search a map or walk past | Complete, true free listing first; 5 to 9 percent revenue per displayed star for independent restaurants; canvassing about +4.3 points per contact against under half a point per mailing | (45 T1, A as rules); (45 T2, A); (45 T7, B) |
| Print and mail | People asked, are near or in the market | Under half a point per piece in turnout; withdrawing flyers from people who never asked changed nothing for grocers | (45 T6, B and A) |
| Paid media (search included) | One step of your funnel already converts, and you can judge it with a holdout, never platform conversions (17 T2; 9 T3) | Mean short run advertising elasticity 0.12, long run 0.24; Meta needs about 50 events in 7 days per ad set | (17 T1, A); (17 T3, B) |
| Cold outbound (B2B) | A narrow, fitted, lawful list with a stop line (law mapped by country first; up to $53,088 per unlawful email in the US, 0.3) | Vendor reply rates differ by a factor of ten (correlational); the only randomised figure: a name in the subject added 0.12 points absolute | (14 T5, A rules, C, B for the randomised figure); (11 T5, A) |
| Named accounts (B2B) | Under about a hundred large possible customers | No controlled test; self reported | (14 T6, C to D) |
| Marketplaces | Buyers search there | Be found there, keep the relationship on your own ground; the marketplace may enter your space (3 percent of products within ten months) | (28 T3, B); (37 T7, B) |
| Mobile app stores | A feature needs the phone or retention is proven | Web first for a small team; at $2.91 an install and 2 to 8 percent day 30 return, a lasting user costs about $36 to $146 (upper range) | (25 T2, D); (25 T8, C) |
| Video, podcasts, webinars | You can count the action after | Host read audio works only where listeners are attached to the host (one study of 164); roughly 31 percent of webinar registrants watch live | (39 T6, A); (39 T8, C) |
| Partners and affiliates | A partner’s buyers resemble yours and fit is obvious | Pay for added sales, proved with a holdout (Step 8) | (40 T1) |

### Choosing by product type and budget (the writer’s synthesis of the study, not a tested rule)

No source compared these combinations; each cell puts together the ranked techniques cited beside it. Treat a row as a starting bet for the three channel test (test 3), never as a finding.

| Situation | Start with | Then | Hold off | Cite |
|---|---|---|---|---|
| B2B, under about 100 possible large buyers | A named list of 20 to 50 with a route in; peer introductions | Carrier at their meetings; trade press with a customer who will speak | Broad paid ads | (14 T6; 7 T2; 33 T3; 20 T2) |
| B2B, many small firms | The association, platform or partner that already holds them | Answer pages for their questions; a small fitted, lawful cold batch with a stop line | Large outbound volume | (30 T1; 28 T7; 4 T2; 14 T5) |
| Used daily by staff inside an institution | The daily user, with a finished first unit of their own work | The institution, priced from the seats in use | A cold approach to the board | (27 T1; 27 T2) |
| B2C, local | The free map listing, honest reviews asked of every customer (never rewarded or selective), the owner’s personal contact | Targeted print to people near or in the market | Paid ads before reviews exist | (45 T1, T2, T7, T6) |
| B2C online, little money | One place users gather, through its organiser; many small creators | A second channel only after the first clears its line | Daily posting as a strategy | (3 T7; 16 T5; 16 T3) |
| B2C with money and a converting step | One closed platform, one ad set, the learning floor funded, a holdout | More only after the capped week clears | Open web display; judging by platform conversions | (17 T1 to T4) |
| A product people must touch | A marketplace to be found; a showroom where online demand exists | Own channel for repeat buyers | Exclusivity unless the marketplace brings most buyers | (28 T3; 37 T9) |
| Costly, considered purchase with many questions | One plain page per awkward question, cost first | A peer conversation | Gated content | (5 and 6 T6; 14 T3) |
| A seasonal market | Buyers’ decision date before users’ attention date | Pages live before the peak | Countdowns | (5 and 6 T3; 11 T8) |
| Trust or literacy thin | A person who holds the users, writing weekly | Broadcast as an archive | Broadcast alone | (30 T2; 10 T2) |

### Common mistakes

* “Build virality in and it will grow itself”; a viral coefficient above 1 (3, ruled out).
* “Publish more content and traffic will come” (4, ruled out).
* “Followers decide reach”; views and likes as the measure (16, ruled out).
* “Bigger influencers sell more”: more in total, far less per unit spent (16, ruled out).
* Buying ads on your own brand name by default (4 T1).
* Judging a channel by your own followers, who measure loyalty (28 T4).

### Numbers to watch

Starts (or the costliest honest action) per tagged source; cost per action against the floor (cost to reach one person ÷ what one sale leaves); hours per action for unpaid routes.

**Output:** worksheet 03 (channel ledger and choice). **Test:** the three channel test (test 3).

## Step 4. Price and package

**The point:** zero is special; when reach is the goal keep first use at exactly zero, then give a bounded, short, filled start with the price after named on day one, one plain price a year, and measure price only with an offer that can bind (23, in one line).

### What to do

| # | Move | Evidence and size | Cite |
|---|---|---|---|
| 1 | When reach is the goal, keep first use at exactly zero; never a token price in the path | Hershey’s chocolate share rose from 27 to 69 percent when 1 cent became 0; moving health goods from zero to a token price cut take up 27 to 60 points (poor households; direction transfers, sizes do not) | (23 T1, A and B, replicated in direction) |
| 2 | Give a bounded free start that proves itself in use, with the price after named on day one | A free first net raised buying a year later 6.8 points (10 percent level); trials convert 8 to 12 percent against 3 to 5 percent for open freemium (B2B software, self selected, 2023) | (23 T2, A and C) |
| 3 | Keep the trial short and filled | 7 days 15.36 percent subscribed, 14 days 14.96, 30 days 14.67 (337,724 users, one firm) | (23 T4, A); (15 T8, A) |
| 4 | Filter with a small useful effort, not a fee | A voucher step screened out 88 percent of would be non users with no loss of real users | (23 T5, B and A) |
| 5 | One door for each real size of buyer, the small door credited to the big; no decoys | Adding a real second paid version raised the original’s revenue 8.9 and 21.5 percent at one publisher; decoys small or null in the field | (23 T6, C and B) |
| 6 | Show the whole price plainly; fix one price for the year; keep faith with those who paid | 71 percent of school administrators favoured cost transparency “extremely”; catalogue customers who later saw a lower price bought less | (23 T7, B) |
| 7 | For adults who pay or give: a fixed amount with an optional extra, not open pay what you want | 64 percent bought at a fixed $5, 55 percent under pay what you want, 23 percent at $15; which wins depends on where the fixed price sits | (23 T8, A, one site each) |
| 8 | Forecast money from honest benchmarks | Apps: about 2 payers per 100 installs within 35 days; hard paywall 10.7 percent against freemium 2.1 (115,000+ apps, 2025, one vendor) | (23 T9, C) |
| 9 | Ask the price question before building the offer: past spend, budget line, signer | Stated prices run high; only a binding offer settles price | (23 T10, D and C) |
| 10 | Measure price with an offer that can bind; stated questions only for the edges | Hypothetical bias 21 percent on average, larger for conjoint type methods; incentive aligned methods matched real purchase in a field test of 1,124 | (22 T6, B) |
| 11 | Do not discount to win or keep customers; judge any promotion on its own weeks | Across 25 products promotions left no lasting after effect; retailer category margin rose for 6 of 75 brands and fell for 41 | (15 T6, B); (37 T4, A) |
| 12 | End every trial by asking again, never by charging by default | Auto renewal cut take up 35 percent and ever subscribed 23 percent; revenue about 2.5 euro cents a reader higher, not significant | (15 T7, A) |
| 13 | Before buying customers, write each order’s contribution after goods, shipping, fees and expected returns, and payback against the newest customers’ cost | Two failed direct sellers’ filings; for example Casper 2019: sales and marketing 35.2 percent of revenue, net loss 21.2 percent | (37 T1, D rule, A figures) |
| 14 | Model free shipping and returns on your own return rates before offering them | Randomised free shipping (760,395 customers): purchase 40.4 against 39.7 percent, more risky spend and a higher share returned, direction only; the 0.7 percent profit fall is the authors’ simulation from observational data (B); lenient returns in money, effort and time raise purchase more than returns | (37 T2, A and B); (37 T3, B) |

### The two tracks

* **B2B:**
  * Price the first step under what the champion may approve alone (7 T8, B and C).
  * A bounded tryout (one team, fixed end, access ends) with a paragraph on day one saying who decides, by when, at what price, judged on what (7 T1, A survey and C): in one qualitative study three of six districts negotiated longer free trials, so access ends on the end date.
  * Plan for fewer than one in three trials to convert; at least three trials per sale wanted (14 T4, B, a stated plan).
  * Productise: fixed scope, fixed price, a dated sequence (31 T1).
  * One partner terms sheet for everyone at a level (28 T2, C and D).
  * In negotiation open first, ambitious but justifiable; first movers g = 0.42; ambitious openings buy price at the cost of more impasses (g = minus 0.42, 13 effects); round numbers where the other side can still walk away (18.4 against 81.6 percent chose to negotiate with a precise against a round offer maker) (35 T1, B and A); strengthen your walk away option first (35 T4, B).
  * Sell first where the task is already paid for (31 T8, E and B).
* **B2C:**
  * First use free, not cheap (23 T1).
  * A free first month with the named price after (23 T2).
  * A 7 day trial with a day by day plan (23 T4).
  * Fixed price plus optional upgrade (23 T8).
  * Generous returns (37 T3).
  * A real checkout or refundable pre order to measure price (22 T6), with the truth (not yet ready, refund promised) stated before any payment (22 §9; 22 T7).

### Common mistakes

* “People value what they pay for”: the sunk cost form failed; free takers used health goods as much; a small effort screens as well as a fee (23, ruled out).
* Long trials (23, ruled out); decoys and “three tiers push to the middle” (23, ruled out).
* Charm prices: g = 0.13, shrinking after correction for publication bias (23, ruled out).
* “A 1 percent price rise gives 11 percent more profit”: arithmetic with volume held fixed (23, ruled out).
* Van Westendorp’s optimal price as the price; conjoint for a tiny B2B market (about 300 respondents needed) (22, ruled out).
* Promising money from a free product at a leader’s rate (23 T9).
* A discount at renewal: no significant effect in the one B2B contract study, and lost revenue (34 T4).

**Revenue arithmetic for two prices** (23, decision rules): the higher price wins on revenue only when commitments at the higher ÷ commitments at the lower (equal arms) exceed lower price ÷ higher price. $30 against $45: more than 0.667. With a unit cost, compare margins: (30 minus 5) ÷ (45 minus 5) = 62.5 percent.

### Numbers to watch

Commitments at the planned price of 300 (B2C) or signed of 10 proposals (B2B); contribution per order after returns; payback against the newest customers’ cost; trials converted, as counts.

**Output:** worksheet 04. **Tests:** the binding offer test and the two price test (test 4).

## Step 5. Launch

**The point:** a launch works as a short, dated, well prepared push carried by hand through people who already know you; seasons concentrate attention and also competitors (5 and 6, in one line).

### What to do

| # | Move | Evidence and size | Cite |
|---|---|---|---|
| 1 | Launch on one day, carried by hand through people who know you, for a short window (one to two weeks), then count | Founders with 10, 100 and 1,000 friends: 9, 20 and 40 percent chance of success for an average Film project (only among the third of projects with a linked Facebook account; founders with no linked account did better than those with few friends; an association); longer campaigns succeeded less | (5 and 6 T2, A correlational and C) |
| 2 | Prepare the page before the push: a short film, no errors, an early update | Spelling errors cut the chance of success 13 percent, no video 26 percent, no early update just over 13 percent (relative; crowdfunding 2009 to 2012) | (5 and 6 T4, A correlational) |
| 3 | Work to two clocks: the buyer’s decision date comes before the user’s attention date; expect more competitors inside any peak | In one seasonal peak platform sessions rose about sevenfold, yet money per campaign only 15 percent | (5 and 6 T3, B and C) |
| 4 | Offer partners a dated season they host, with a one page kit and personal letters on one day, answers within 24 hours | About 20 percent of warm partner organisations hosted a free, dated screening (one case; base rate unknown) | (5 and 6 T1, C) |
| 5 | Open the first group by hand, then copy it as a recipe | No study measures it; arithmetic and survivors | (3 T1, D and C) |
| 6 | Seed beyond your fans: recruit new, sociable carriers who like the product | About $192 of sales a conversation by non loyal agents; loyal agents added no measurable sales (one chain, an upper bound) | (21 T8, B) |
| 7 | Treat a launch platform day as visibility, not proof | Each rank place lost to unrelated same day launches cut later funding 9.5 percent of its base | (41 T7, A for the funding effect) |
| 8 | Give samples to people new to you who showed interest; judge months later, not in week one | Sample effects seen “as much as 12 months after”; cannibalisation found too | (5 and 6 T5, B); (2 T4, A) |
| 9 | Fit the slot and calendar the buyer already has; ask each buyer when they decide | Planning slots fill early | (7 T5, B and C) |
| 10 | For a festival, fit the product to its fixed hours, send at quiet hours, one invitation, no countdown | Measured only where whole countries observe it | (29 T4, A and D) |
| 11 | Fill a launch event by personal invitation, offer a friend’s ticket, give one next step, hold a second evening a week later | 38.4 percent of 17,224 invited at home came; 70 percent of first attenders came to the second; 47 percent brought a friend | (33 T6, A) |

### The two tracks

* **B2B:** staff write to their own buyer contacts on one date with a tracked link and a real closing date (5 and 6 T2; all the evidence is consumer, so this is inference); arrive before the buying or budget date, asking five buyers “when did you settle this last year?” (5 and 6 T3, D as a planning rule); a free film, course or toolkit for a dated season to bodies that gather buyers (5 and 6 T1).
* **B2C:** count your personal contacts; if hundreds, launch to them by hand on one day (5 and 6 T2, where the evidence sits); pages live before the attention peak, the ask inside it (5 and 6 T3).

### Common mistakes

* Invite only launches, waiting lists and manufactured scarcity (5 and 6, ruled out).
* Reward ladders for recruiting (paid incentives; one famous case ran on contacts plus rewards) (5 and 6, ruled out).
* “Get press to launch” (41, ruled out).
* Judging free samples in their first week (5 and 6 T5).
* A big launch with no lasting use (41 T7).

### Numbers to watch

Replies naming a next step from the launch list; first uses in the launch window by source; the same counts at four and twelve weeks.

**Output:** worksheet 05. **Test:** the hand carried launch (test 5).

## Step 6. Convert

**The point:** ask for one easy act that is ready now, take friction out of the door, answer the same day with the thing attached, put proof and a peer where buyers look alone, and never use a device that works only by pressure (26 T1; 15 T5; 14 T1; 14 T3; 11 T1).

### What to do

| # | Move | Evidence and size | Cite |
|---|---|---|---|
| 1 | Ask for one easy act that is ready the moment someone agrees, not a habit or a belief | US health campaigns changed the behaviour of about 5 points of the population for voluntary adoption, 17 with enforcement | (26 T1, B) |
| 2 | Take friction out of the door: full price shown first, first use before an account, fewest fields, who stands behind it | Of leavers (excluding 42 percent just browsing): extra costs 40 percent, distrust 19, forced account 18, too long 17; average abandonment 70.22 percent across 50 studies | (15 T5, C); (2 T1, A) |
| 3 | Ask for anything (permission, an email) at the moment of use, with one sentence of reason, of the person who can answer | Predicted grant 74 percent upfront with no reason, 92 percent in context with one (mockups); real requests were accepted 84 percent of the time anyway, so a few points | (25 T1, A as an experiment) |
| 4 | Answer every enquiry within the working day, with the thing itself attached, ending with one question that moves it forward | “Nearly seven times” as likely to qualify within an hour (an association, never tested) | (14 T1, B) |
| 5 | Put checkable proof where buyers look alone; offer a conversation with a peer user | 56 percent of software buyers talk to a user; of those who used a free trial, 74 percent called it among the most influential (review site survey) | (14 T3, B) |
| 6 | Get the first five honest reviews where buyers look, from everyone, after a real result; never rewarded, gated or written by AI (0.3; 11 T4) | Sales elasticity to review volume 0.236 and to rating 0.417 (51 studies); purchase likelihood peaks at 4.0 to 4.7 stars (association) | (19 T5, B and C) |
| 7 | Show true social information only once it is worth showing | Low numbers signal unpopularity; fabricated proof is unlawful | (15 T10, B vendor) |
| 8 | Give the welcome message one job, the first use; at most two follow ups in seven days | Welcome emails clicked 16.60 percent against 3.84 for newsletters (one vendor); new users responded about four times more to messages than daily users (one company) | (18 T3, C and A) |
| 9 | Below thousands per arm, do not A/B test small things; test whole alternatives in sequence and repeat any win | About 70 percent of tested effects are true nulls; winners add 0.1 to 1 percent; colour 0.0, buttons minus 0.2 percent; about 114,000 users per arm to detect 4.4 percent | (15 T9, A) |

### The two tracks

* **B2B:**
  * Arm the champion with a one page packet, a two minute film, the price in one line, and ask “who decides, and when do they next meet?” (7 T3, B and C).
  * Treat a trial as a sales step with success agreed in writing first (14 T4, B).
  * Judge every conversation by whether it ends in an agreed, dated next step. Treat a lot of seller talk or about twenty questions as a warning light, not a target: won deals averaged 57 percent seller talk against 62 for lost, a vendor gap that “isn’t massive” (35 T7, C).
  * Define a lead in one sentence and route every one to one place (14 T7, B).
  * Forecast from stage history, not sellers’ hopes (35 T8, C to E).
  * Hire sellers for learning and adapting, not personality: knowledge r = .28, adaptiveness .27, role ambiguity minus .25; personality dispositions did not predict sales (35 T3, A).
  * Pay for results against a reachable target about 20 percent above typical, and keep paying beyond it: a conditional bonus gave about 20 percent more sales; unconditional cash up front about minus 8 percent (35 T2, B, one firm each).
* **B2C:**
  * First use in one sitting with no sign up wall (26 T1; 15 T5).
  * One system rating prompt at a moment of success; never a happiness check before it (25 T6, A as rules).
  * In a store, put people on the floor when buyers are there: 4.5 percent more revenue after adding staff to the peaks a retailer’s own data showed (168 stores) (35 T5, B).

### Common mistakes

* “Respond within five minutes, 100 times more likely”: an observational audit, never tested (14, ruled out).
* “Fix your checkout for a 35 percent lift”: single fixes move revenue under 1.2 percent (15, ruled out).
* “The golden talk to listen ratio is 43:57”; “MEDDIC raises win rates 20 to 30 percent”; “hire extroverts” (35, ruled out).
* Review gating, “happiness checks”, rewarded reviews (25; 45).
* Countdown timers and invented places left (11, ruled out).

### Numbers to watch

Began of opened; finished first use of began; enquiries answered within one working day of all received; agreed dated next steps of conversations; reviews per month.

**Output:** worksheet 06. **Tests:** the watched walk through and the first sales conversations test (test 6).

## Step 7. Keep and renew

**The point:** count your own retention by start cohort before spending on keeping anyone; repeat use is habit; hold back a group from every keeping message, because contact can cause leaving; plan the second year on the first day (19; 15; 34, in one line).

### What to do

| # | Move | Evidence and size | Cite |
|---|---|---|---|
| 1 | Count retention by start cohort: start and active dates per customer, grouped by start month, fixed checkpoints, counts with intervals under 100, and a value line ≈ yearly margin × retention ÷ (1 + discount rate minus retention) | 1 percent more retention went with 2.45 to 6.75 percent more customer value (five firms, retention estimated). Illustration: $20 × 0.6 ÷ (1 + 0.1 minus 0.6) = $24; at 0.7, $35 | (19 T1, A as arithmetic) |
| 2 | Compare return rates only with benchmarks whose source, base and definition you name | Apps: day 1 about 12 to 28 percent, day 7 about 6 to 18, day 30 about 2 to 8 (vendors’ own customers) | (25 T3, C) |
| 3 | Tie use to an existing routine and a fixed weekday; act on the gap since last use | A gap lowered attendance for 76 percent of gym members, a same weekday raised it for 69 percent; habits took a median of roughly 122 to 226 days | (15 T1, A) |
| 4 | Send news the person can act on this week, tied to their own goal | Goal naming reminders raised savings about 16 percent, generic ones none; weekly texts with a child’s data cut course failures 27 percent | (18 T1, B) |
| 5 | Cap messages at about three a week across channels; announce the rhythm and keep it; reminders only when asked for, never counting days (19 T8) | Five texts against three: opt outs up 2.9 points on a 5 percent base, no group benefited; announcing fewer emails cut unsubscribes 0.49 to 0.30 percent | (18 T2, A) |
| 6 | Write the weekly message in three parts: a fact, one small act, encouragement | Parents’ home activities up 0.22 to 0.34 SD (self reported); a tip alone lowered engagement 0.22 to 0.36 SD | (26 T2, A); (18 T4, B) |
| 7 | Hold back a third to a half of a small list from every retention or win back message; keep sending only if the contacted group does better | A helpful mailing left 10 percent of mobile customers gone against 6 percent not contacted (one telecom test) | (19 T3, B); (18 T10, B) |
| 8 | Aim keeping efforts at those who can be moved (uneven use, a fixable drop), not those likeliest to leave | Targeting by response “significantly more effective” than by risk (abstract) | (19 T4, B) |
| 9 | Ask one question at a natural end and read only the extremes; watch change, not level; never pay staff on it | Top two box satisfaction and NPS predicted two year retention about equally (Akaike weights 49.6 against 49.1 percent); Customer Effort Score worst; NPS level predicted nothing in seven brands | (19 T2, A) |
| 10 | Answer every complaint with a fair fix, an apology and a fast process; let the customer choose among two or three fair remedies; do not overpay | Paying beyond the loss raised satisfaction with handling less than plain compensation (17 experiments); choice of remedy r = .20 to .28 with outcomes | (36 T1, B and A); (36 T9, A) |
| 11 | Prevent the second failure, above all for new customers | Recovery lowers leaving after a complaint but does not offset the failure | (36 T2, B) |
| 12 | Fix the worst moment and design the ending; never neglect the middle | Peak and end predict memory r = .581, comparable to the plain average; a gentler ending gave a return odds ratio of 1.41 (one clinical trial) | (36 T3, B) |
| 13 | Measure resolution first; then effort and satisfaction together | The effort score was the weakest predictor of retention in the peer reviewed comparison | (36 T4, C); (19 T2, A) |
| 14 | A loyalty programme only where people buy often; expect little; test against a held back store or period | Weak excess loyalty in two of six brands, among non members too | (19 T9, B) |
| 15 | Invest in relationships where exchange is risky, long and personal; remove conflict first | Conflict r = minus .67, expertise .62, communication .54; contact frequency .16 and length .13 | (42 I4, A) |
| 16 | Service quality starts with whoever delivers: name them, define what counts as working before the first delivery, back them within a day | Every link of the service profit chain significant (meta analysis) | (31 T4, B) |
| 17 | If you build a community, test it with a randomised invitation | Joiners spent about 19 percent more (observational); in two randomised tests membership alone did nothing | (41 T8, A and B) |
| 18 | In a subscription split churn into voluntary and failed payment; fix failed payment with retries and expiry warnings | Involuntary churn 1.25 of 3.60 points in one vendor’s network | (37 T10, C) |

### The two tracks

* **B2B (keeping institutions):**
  * Plan the second year on the first day: one page naming two users, a review about two months before the budget meeting, and the second year’s price and contents. In community programmes 12 of 14 teams were still running at year 8 with a paid coordinator in fortnightly contact; the two that stopped had lost their leaders (34 T1, A as description).
  * Make the benefit visible to staff each term in their own terms, and answer the four renewal questions before the budget (used? cost per head? does anything else do the same? which need met?) (34 T2, A and D).
  * Read use from the first month and treat a fall as a reason to ask, not a verdict. Use fell before leaving for 70 percent of leavers, but on single members the best model scored 78 percent correct against 86 for “everyone renews” (34 T3, A).
  * For a team of one, customer success is same day, consistent help, never a renewal discount (34 T4, B, calculated scenarios).
  * Write the win back rule before the first loss (34 T5, B); keep references checkable and alike to the next buyer (34 T6, B).
* **B2C:**
  * Cohorts by sign up week, day 7 and day 30 (19 T1).
  * One question at day 30 (19 T2).
  * A gap reminder past the person’s own rhythm (15 T1).
  * A one question exit survey and a win back offer matched to the reason, tested against a held back group (19 T7, B).
  * Easy leaving (11 T9).

### Common mistakes

* “5 percent more retention, 25 to 95 percent more profit”: online firms, no method; the “5 percent” means cutting defection five points at an assumed zero cost (19, ruled out).
* “Five times as much to win a customer as to keep one”; “win back is eight times likelier”: no source with a method (19; 34, ruled out).
* “NPS is the one number you need” (19, ruled out).
* “Reaching out to at risk customers can only help” (19, ruled out).
* “Hire a customer success manager and churn falls”: no causal test (34, ruled out).
* “21 days to form a habit” (15, ruled out); “we miss you” sequences without a holdout (18, ruled out).
* “A failure well fixed creates a more loyal customer”: satisfaction only, not repurchase (36, ruled out).

### Numbers to watch

Repeat of the core action in week 2 of the first 30; day 7 and day 30 return by cohort; both named users active in each of the last four weeks (B2B); unsubscribes per 100 a month; complaints resolved at first contact.

**Output:** worksheet 07. **Tests:** the return test, the cohort retention check and the renewal readiness check (test 7).

## Step 8. Grow by referral and partnership

**The point:** at small size nothing spreads by itself, so seed the people others name, ask experienced staying customers for introductions, make the passed on thing a gift to the friend, keep first contact free of share asks, pay partners only for the sales they add, and disclose every paid recommendation (21; 40, in one line).

### Word of mouth

| # | Move | Evidence and size | Cite |
|---|---|---|---|
| 1 | Ask members whom they listen to; start with the one most often named | Health professionals: opinion leaders alone or with other education gave a median 10.8 points more change (24 trials, IQR 3.5 to 14.6; alone, 9.15 points with a range crossing zero); in villages a nominated seed went with 65 percent more calls, but the randomised arm comparison gave p = 0.19 | (21 T1, A for health care); (3 T2, A design, mixed) |
| 2 | Ask for one personal message to one named person, at a moment of success, never automatic | Personal invitations converted 10 percent per message against about 0.1 percent for automatic notices | (3 T3, A) |
| 3 | Ask for introductions from people who have used it through a full cycle and are staying; keep them involved; hold some back | Referred bank customers were 16 to 25 percent more valuable; the edge vanished when the referrer left (one bank, paid referrers) | (21 T3, A observational) |
| 4 | Make what is passed on a gift to the friend, in words of help, sent person to person | Helping words raised any referral 60 percent and total referrals 86 percent, with a fixed reward in place (about 100,000 customers) | (21 T4, B, never retested) |
| 5 | Keep the first contact free of share requests; if added later, test against no ask | A share request at the offer cut the customer’s own response from 9.05 to 7.22 percent; revenue equal once friends added; the naive comparison (45.68 against 3.71 percent) would have looked a triumph | (21 T5, A, working paper) |
| 6 | Write the passed on message for one listener and the moment that brings it to mind | Directions only; to one listener what is useful | (21 T6, B) |
| 7 | Expect most talk to be offline and private: ask every new customer how they heard | 91 percent of brand talk face to face or by phone (more than 32,000 respondents, 2010 to 2011, commissioned by a seller) | (21 T7, C) |
| 8 | Inside institutions, seed more than one person per place, starting with the colleague others go to | Seeding about 6 percent of a school with fortnightly support cut peer conflict reports 30 percent (children’s conduct, not product adoption); two adult seeds for a product is inference | (27 T4, A and C) |
| 9 | Show the next user a real peer’s words, never a crowd that is not there | Popularity cue 0.21 SD, research cue 0.24 SD on likelihood to recommend (stated intention) | (27 T5, A design) |

### Partnerships

| # | Move | Evidence and size | Cite |
|---|---|---|---|
| 10 | Price every partner on the sales it adds: switch one partner type off in some regions or weeks for at least a full buying cycle and compare total sales | 2,446 of 4,523 merchants were targeted by at least one affiliate practice that intercepts buyers; one vendor’s holdout found “no change in revenue” after switching off cashback affiliates | (40 T1, A for prevalence, C for method) |
| 11 | Write affiliate terms that pay only for what you would not otherwise get; let no one paid on partner volume police the programme | Networks went with 0.19 to 0.41 more observed fraud cases per merchant than in house teams (association) | (40 T2, A for the association) |
| 12 | Choose partners for an obvious fit you can state in one sentence | Fit with purchase intention 0.541 (same respondents, inflated) | (40 T3, B) |
| 13 | Make sponsorships long and local; speak of what it does for the audience, not the fee | Length to perceived sincere motive β = 0.440; international sponsor β = minus 0.388; sponsorship and shareholder value not significant across 34 studies | (40 T4, A for attitudes) |
| 14 | Treat cobrands and cause tie ins as modest levers | Cobrand launches: about 1 percent five day abnormal return; cause tie in: 4.9 percent weekly sales lift for a 3.2 percent donation over 11 weeks | (40 T6, A); (40 T8, B) |
| 15 | Borrow a partner’s name only where it has much to lose and really checks what it vouches for | Laboratory only | (40 T7, B) |
| 16 | Disclose every paid recommendation beside the link, in plain words | A legal floor; advertisers must train and monitor their network | (40 T10, official guidance) |
| 17 | Ask a platform partner for placement, not payment; ask an introducer to stay in the thread | Alliance value rises with experience at alliances (no size) | (28 T7, C to D); (14 T9, C to D) |
| 18 | Keep one list price on every route; a free channel beside a paid one eats less than feared | Free online editions did not measurably slow print in 62 of 67 newspapers | (28 T5, A for the null) |
| 19 | Treat public or institutional funds with approved vendor lists as a budget line; read the rules word by word and see a lawyer before registering | 917,988 account holders in 18 states; 28 percent of one state’s awards unspent | (28 T6, A for the law, C) |

### The two tracks

* **B2B:**
  * Ask after a full cycle of use (the study’s rule, not a finding), involve the introducer in the start, and never pay staff for introductions, which “could be conceived as a bribe” (21 T3).
  * Build a reference portfolio sorted by sector and size, each with a willing contact, a number and a story (34 T6).
  * Ask partners already serving your target accounts (14 T9).
* **B2C:**
  * The friend gets the trial or discount, the sender gets nothing (21 T4).
  * Turn the share button off on landing and first screens; after success, alternate weeks with and without the ask (21 T5).
  * Twenty small creators with tagged codes before one large one, each gift or payment disclosed in the post (16 T5; 16 T6).

### Common mistakes

* “Referral rewards drive growth”: a referral reward added 3 percent at one firm (C); paid drives reached a few percent (21, ruled out).
* “Your biggest fans are your best spreaders” (21, ruled out); “find the influencers” (21, ruled out).
* “Counting shares proves word of mouth works” (21, ruled out).
* “Affiliate marketing is risk free: you only pay for sales”: you pay for credited sales (40, ruled out).
* “The bigger and more famous the sponsorship, the better” (40, ruled out).
* Ambassador programmes as an engine: no measured evaluation found (27, ruled out).

### Numbers to watch

New customers by “who told you?” per seed; introductions per ten asked against ten held back; a partner’s new to you share of its first 50 claimed sales; total sales with and without a partner type.

**Output:** worksheet 08. **Tests:** the nomination seeding test, the partner screen and the closed group seeding test (test 8).

## Step 9. Measure and decide

**The point:** counting where people came from is not knowing what brought them; tag every door, keep your own first source record, learn causes only by switching something off or holding a group back, and read no change smaller than noise (9, in one line).

### What to do

| # | Move | Evidence and size | Cite |
|---|---|---|---|
| 1 | Write every test down before running it; log every test; plan for most ideas to fail | Reported success rates 8 to 33 percent at large firms; about 70 percent of tested effects truly null | (22 T1); (41 T1, B) |
| 2 | Tag every door with one lowercase list of neutral codes; record the first source on your own server; read “direct” as unknown | In one 2023 panel every private messaging visit arrived as “direct” | (9 T1, A as the maker’s requirement, C) |
| 3 | Read counts against noise: counts with intervals and the noise table | See 0.2 | (9 T2, A) |
| 4 | Learn causes by switching off: two weeks off and on, or alternate weeks; compare the total, not the channel’s tags | A randomised holdout turned a naive return of over 4,100 percent into minus 63 percent; paid search added 0.66 percent to sales | (9 T3, A) |
| 5 | Keep back a random group from every send: a third to a half on lists of a few hundred, one in ten only on many thousands | 70 randomised email promotions raised spending 37 percent; only about 10 percent of the rise came through redeemed codes | (9 T4, B) |
| 6 | Find the leak with stage counts, then judge a fix by a bar written first | Arithmetic | (9 T5, A) |
| 7 | Ask once, at the first act, how they found you: random order, including “Someone sent it to me” and “I do not remember”; read beside tags | About half answer; recalled exposure and recalled behaviour together exaggerate effects | (9 T6, C, D, B) |
| 8 | Keep a cohort table by week of joining, in counts | No source tests that it improves decisions | (9 T7, C and D) |
| 9 | Use only the measurement rung your data can carry; no mix model without two to three years of weekly data and varied spend | 104 data points for 26 parameters is “too low to estimate the model reliably” (the maker’s own words) | (9 T8, A as stated requirement) |
| 10 | Never trust platform conversions, clicks or open rates | Across 663 Facebook experiments observational methods overstated the true lift about two to five times (angle 17’s reading) or three to five times (angle 9’s reading); more than half of email opens may be machines | (17 T2, A and B); (9, ruled out); (18 T5, rule) |
| 11 | Read one value number weekly; keep a monthly board page in absolute counts, no cumulative charts | None measured; one investor’s 5 to 7 percent a week is a selected sample’s figure | (24 T6, E and D) |
| 12 | Measure memory work over quarters and activation over days and weeks, separately | Median short term advertising elasticity .05; price elasticity minus 2.62, more than 20 times larger | (42 I3, A); (17 T7, B) |
| 13 | Judge automated campaigns, partners and events only against a holdout or matched place | Manual campaigns won for 58 percent of brands in one vendor’s holdouts; event lifts counted early mistake acceleration for gain | (12 T6, B and C); (33 T2, B) |
| 14 | Treat every published or vendor benchmark as an upper bound | Unselected TV elasticities (median 0.014) are a sixth to a tenth of published meta analytic means | (9, ruled out) |
| 15 | Read any marketing book or framework with four questions: survivorship, behaviour or intention, independent retest, did the test measure the claim the author made | More than half of one famous book’s “visionary” firms failed to match the market afterwards | (44, build); (42, build) |

### The two tracks

* **B2B:** the deal is the unit: record each account’s first source and every later contact in one register (9 T1); hold back a random third of accounts from a sequence and compare meetings (9 T4, an illustration, untested in B2B); most firms under a few hundred deals a year never pass the second rung of the ladder (9 T8); read pipeline stages over months.
* **B2C:** the person is the unit; store the first tag on the account (9 T1); a one question “how did you hear” on the confirmation page (9 T6); weekly cohorts at day 1, 7 and 30 (9 T7; 25 T3).

### Common mistakes

* “Last click or the platform’s report tells you what works”; “data driven attribution fixes last click” (9, ruled out).
* “Direct traffic is brand strength” (9, ruled out).
* “B won by 60 percent” at small counts (9; 22, ruled out).
* “Every business should run a mix model” (9, ruled out).
* Moving a line after the result (24 skeleton, guards).

### Numbers to watch

The share of new customers with an unknown source; the one value number, weekly; tests judged on their preset line, of tests run.

**Output:** worksheet 09 (count plan and test log). **Test:** the count plan dry run (test 9).

## Step 10. Budget and organise

**The point:** write the plan as one living page of choices and bets with lines set in advance; get range, availability and first use right before buying reach; budget before revenue by the cost of the task and an affordable loss; never go dark; run memory and decision on two clocks (24, in one line).

### What to do

| # | Move | Evidence and size | Cite |
|---|---|---|---|
| 1 | Write the plan on one page (worksheet 00), in angle 24’s skeleton: header; diagnosis; three choices (target, position, objective); range, availability and first use; offer and price; two streams; five or fewer bets, each with its preset line; budget; team and tools; rhythm; board page; guards. Review it on a fixed rhythm: weekly number, monthly bet review, quarterly review of the three choices | See Step 1, move 1; planning “beneficial”, moderated by newness and culture | (24 T1, A design, B) |
| 2 | Fix range, availability and first use before buying reach | In mature grocery brands total elasticities: product range 1.37, distribution 0.74, advertising 0.13, discounting 0.04; first use first is the study’s inference | (24 T2, B) |
| 3 | Before revenue, budget the cost of the planned bets, capped at an affordable loss | The only principled methods before revenue | (24 T3, B and D) |
| 4 | With revenue, cost the task and compare voice against the market where measurable; use sector surveys only as a sanity check | 10 points of excess share of voice went with 0.5 points of share growth a year (leaders 1.4, challengers 0.4); B2B 0.7 points per 10, tentatively; surveys put spending at 7.7 percent of revenue (Gartner 2025) or 9.4 and 9.0 percent (CMO Survey 2025), not checked, and disagree for the same year | (24 T3, B and C) |
| 5 | Fund any test to a readable sample: 200 to 300 visitors per version; for paid media at least one week of the platform’s learning floor | Floors by multiplication: about $150 a week for one Meta ad set at $3 an event; $750 at $15; about $10,000 for a B2B lead at $200 | (24 skeleton, section 6); (17 T3, B) |
| 6 | Keep a small, steady presence that never goes dark (24 T4, B); run two streams on two clocks: memory (always on, judged quarterly) and decision (in the window, judged weekly) | The 60:40 and 46:54 ratios are award entry optima, “not to be followed too precisely” | (24 T5, B and C) |
| 7 | As a team of one, own the choices, rent or automate the execution, keep the tool stack small; tie each tool to a bet | Tools about $20 a person a month (second hand); 95 percent of B2B marketers use AI, 39 percent say AI content improved performance | (24 T8, C) |
| 8 | Guard against known failures: one contact register, an owner and date on every commitment, lines never moved after a result | Two automated systems acting on one contact is a known failure | (24 T9, B) |
| 9 | Organise the firm around buyer intelligence shared across departments; reward market results | Interdepartmental connectedness r = .56 and market based rewards r = .41 with market orientation | (42 I1, A) |

### The two tracks

* **B2B:** budget goes to people, events, samples and partner commissions more than media (24 skeleton, section 6); the founder keeps the relationships (24 T8); the register is the shared CRM, with no marketing email while sales holds an open conversation (24 T9).
* **B2C:** budget goes to test spend that reaches a readable sample, with the survey range only as a check (24 T3); the founder keeps voice and offer (24 T8); the register is the customer list with suppression rules (24 T9).

### Common mistakes

* “Spend X percent of revenue on marketing”: it gives zero before revenue, invites cuts, and methods give “significantly different budgets” for the same brand (24, ruled out).
* “60:40 brand to activation is the law” (24; 17, ruled out).
* “Cut advertising in a recession because it works less then”: neither short nor long run elasticity was lower in recessions (24, ruled out).
* “Most strategies (60 to 90 percent) fail in execution”: estimates range from 7 to 90 percent on weak evidence (24, ruled out).
* Long annual plan documents; vanity numbers on the board page (24, ruled out).

### Numbers to watch

Spent against the cap; bets judged on their preset line, of bets run; weeks without a gap in presence; duplicate or missed follow ups (target 0, a full count).

**Output:** worksheet 10 (budget sheet) and worksheet 00 (the one page plan). **Test:** the plan sprint (test 10).

## The one test for each step, in one table

Every line is a count of actions, a threshold chosen by the study (22 §9), not a finding and not a rate to forecast with. Arithmetic: adjusted Wald 95 percent, p̃ = (x + 2) ÷ (n + 4), half width = 1.96 × √(p̃ × (1 minus p̃) ÷ (n + 4)). “Shows” is the rate the lower bound clears.

| Step | Test | B2B go line | B2C go line | Arithmetic for the go line | Stop or rethink | Cite |
|---|---|---|---|---|---|---|
| 0 | Dark pattern walk through | Zero failed symmetry checks | Same | A full audit of every prompt, so no interval | Any failed check: fix | (11, one test) |
| 1 | Problem interviews | 6 of 12 per role describe a costly recent episode and 3 of 12 commit | Same, 12 recent switchers | 6 of 12: 8 ÷ 16 = 0.500, half width 0.245, interval 25.5 to 74.5 percent, shows above about a quarter (5 of 12 gives 19.4). 3 of 12: 5 ÷ 16 = 0.3125, half width 0.227, 8.5 to 54.0, shows above about 8 percent | Under 3 of 12 describe an episode: a judgement to rethink (2 of 12: 3.8 to 46.2; with 12 people no count proves a rate below a quarter) | (22 §9, Step 1) |
| 1a | Count check | 6 of 30 named institutions qualify | 6 of 30 reachable people or places | 8 ÷ 34 = 0.235, half width 0.143, 9.3 to 37.8 percent, shows above about 9 percent (5 of 30 gives 7.0) | 0 of 30: rethink, a judgement (upper bound 13.8; no count of 30 shows a stop) | (32, decision rules) |
| 2 | Message check | 7 of 10 per role say back what it is and who it is for | 7 of 10 per buyer type | 9 ÷ 14 = 0.643, half width 0.251, 39.2 to 89.4 percent, shows above about 4 in 10; to show more than half needs 9 of 10 (57.1) | Rewrite below 7; a stop only at 0 of 10 (upper bound 32.6) | (22 §9, Step 2) |
| 3 | Three channel test | 5 of 100 named accounts request a pilot or call | Free: 20 of 200 sign up and 10 of those use it; paid at a 2 percent need: 12 of 300 | 5 of 100: 7 ÷ 104 = 0.067, half width 0.048, 1.9 to 11.5, shows above about 2 percent. 20 of 200: 22 ÷ 204 = 0.108, half width 0.043, 6.5 to 15.0. 10 of 20: 12 ÷ 24 = 0.500, half width 0.200, 30.0 to 70.0. 12 of 300: 14 ÷ 304 = 0.046, half width 0.024, 2.2 to 7.0, clears 2 (11 of 300 gives 2.01, under a tenth of a point above, so the next count up) | B2B 0 of 100: a judgement (upper bound 4.6). Free: 5 or fewer of 200 (upper bound 5.9, below 6.5). Paid: 0 of 300 (upper bound 1.6) | (41, decision rules; 22 §9, Step 4) |
| 4 | Binding offer | 2 of 10 written proposals signed within 45 days | At a 2 percent need, 12 of 300 refundable pre orders | 2 of 10: 4 ÷ 14 = 0.286, half width 0.237, 4.9 to 52.2, shows above about 5 percent. 12 of 300 as in step 3 | 0 of 10: change the offer, a judgement (rule of three under 30 percent; exact 25.9). 0 of 300 for B2C | (22 §9, Step 3) |
| 5 | Hand carried launch | 10 replies naming a next step from a list of about 100 | Same | 10 of 100: 12 ÷ 104 = 0.115, half width 0.061, 5.4 to 17.7 percent, shows above about 5 percent (9 of 100 gives 4.7) | Under 5 of 100: the offer or list is wrong, a judgement (4 of 100 has an upper bound of 10.3, so it proves no low rate) | (5 and 6, decision rules) |
| 6 | Watched walk through | 4 of 5 per role reach first value unaided in round two | 4 of 5 | 6 ÷ 9 = 0.667, half width 0.308, 35.9 to 97.5, shows above about a third; more than half needs 5 of 5 (50.6) | No stop: fix and repeat until met | (36, one test) |
| 6a | First sales conversations | 5 of 10 end in an agreed, dated advance | 9 of 30 buy at the planned price | 5 of 10: 7 ÷ 14 = 0.500, half width 0.262, 23.8 to 76.2, shows above one in five (4 of 10 gives 16.9). 9 of 30: 11 ÷ 34 = 0.324, half width 0.157, 16.6 to 48.1, shows above about 15 percent (8 of 30 gives 14.1) | B2C 0 of 30 (upper bound 13.8, below the 15 percent floor) | (35, decision rules) |
| 7 | Renewal readiness | 8 of 10 accounts with both named users active each of the last four weeks | 20 of 40 used in each of the last two weeks before the first charge | 8 of 10: 10 ÷ 14 = 0.714, half width 0.237, 47.8 to 95.1, shows above about 48 percent (7 of 10 gives 39.2). 20 of 40: 22 ÷ 44 = 0.500, half width 0.148, 35.2 to 64.8, shows above about a third (19 of 40 gives 33.0) | B2B 1 or fewer of 10 (upper bound 42.9). B2C 8 or fewer of 40 (upper bound 35.1, below 35.2) | (34, decision rules) |
| 8 | Nomination seeding | Named seeds bring at least 10, at least twice the comparison, interval lower bound above half, two seeds bringing someone | Same | Smallest go, 10 against 2: 12 ÷ 16 = 0.750, half width 0.212, 53.8 to 96.2, clears half (9 against 3 gives 46.0) | Neither side brings anyone in four weeks; or the named share’s upper bound falls below half | (21, decision rules) |
| 9 | Count plan dry run | 15 of 20 tagged links arrive tagged | Same | 17 ÷ 24 = 0.708, half width 0.182, 52.6 to 89.0, shows more than half (14 of 20 gives 47.8) | 5 or fewer of 20 (upper bound 47.4) | (9, one test) |
| 10 | Plan sprint | 2 of 10 named accounts agree a next step | 3 of 30 do the core action (a direction only) | 2 of 10: 4.9 to 52.2, as in step 4. 3 of 30: 5 ÷ 34 = 0.147, half width 0.119, 2.8 to 26.6, shows only above about 3 percent | 0 of 10 or 0 of 30: a judgement to rethink, not proof | (24, decision rules) |

## What nobody knows yet (the honest gaps)

* What a venture before revenue should spend; only the cost of the task and an affordable loss are principled (24).
* Whether any named sales method (SPIN, Challenger, MEDDIC) beats a firm’s trained judgement (35).
* Whether journey mapping, customer success teams, ambassador programmes or communities raise results (36; 34; 27; 41).
* How much of any seeding effect is people who would have come anyway (21).
* Whether logo, colour or typeface choices move sales in the field (38).
* Whether sponsorship moves sales; how incremental each affiliate type is (40).
* Whether podcast advertising, guesting, webinars or live selling outside China pay (39).
* Whether measured attention predicts sales independent of the seller (43).
* What a concept test’s counts at a few dozen people mean for later sales in a new category (22).
* The success rate of tests in young products (41).
* B2B forms of most techniques: thinner evidence, often inference from consumer or health settings (throughout).

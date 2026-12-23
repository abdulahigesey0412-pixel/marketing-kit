# The pipeline: from one sentence to a researched, tested marketing plan

This is the method the kit runs. It was first run end to end on 22 December 2026 for a closet concierge in Maadi, Cairo (`examples/closet-concierge/`). Follow the steps in order. Each step has an output file and a rule for when it is done. Do not skip a step because the idea seems obvious: the plan is only as good as its weakest number.

The person gives you two things: **the idea** in a sentence, and **the place** it starts in. If either is missing, ask for it once, then begin. A third is optional: **the limit**, what they can afford to lose finding out. If they do not give one, or leave the line in its brackets, write “not given” and go on.

**Show the work and keep going.** Run the steps without stopping between them. At the end of each step show the person what was made, go on without waiting for an answer, and take corrections whenever they come: change the step they touch, then everything that rests on it. Stop and wait only when the idea or the place is unclear (once, at the start); before anything is sent, posted, bought or made public; and before any customer detail is stored.

## The five rules that hold at every step

1. **Counts, not opinions.** A stated yes is not demand (in one panel 15.3 percent said they would buy and 5.7 percent did). Only an action that costs the person something counts: a deposit, a dated booking, an introduction, a signed proposal.
2. **Every number has a source you opened.** Mark each one *found* (read in a source, with its address and date), *derived* (arithmetic on found numbers, shown), *chosen* (a decision, to be tested) or *unknown* (searched and not found, or not searched yet). A chosen number either names the found anchors it came from or is marked an *allowance*: a figure with no found anchor, such as the minutes lost between two jobs, to be measured in the first deliveries. An allowance is never called found. Never fill a gap with a guess, and never borrow a figure from another country without saying so.
3. **Lines before results.** Every test has its go count and its stop count written, with the arithmetic from `tools/lines.py`, before anyone is asked anything.
4. **No pressure and no private data.** No invented scarcity, countdown clocks, rewarded reviews or undisclosed paid recommendations. No customer’s name, address, phone or picture in the repository, in an issue or in a prompt.
5. **Describe the law, never rule on it.** Say what a source says and write the question for a lawyer or an accountant.

## Step 0. Load the kit and see what you can do

Read `knowledge/KNOWLEDGE.md` sections 1 to 3, 5 and 7 whole. Leave section 4 for later: open the block for an angle (pricing, partners, local business and so on) when a step touches it. This keeps the pipeline in mind on a smaller model; a Claude with room to spare may read the file whole. Then check what this Claude can do and say it to the person in three lines: can it search and read the web; can it run several researchers at once; can it write files, run Python and use GitHub; can it publish a page. Use everything available. Where something is missing, say what will be weaker (for example: with no web access, every market number must come from the person and is marked *unknown* until sourced).

**Output:** `work/00_capabilities.md`. **Done when** the three lines are written and shown. Go on.

## Step 1. The decision sheet (an hour, before any research)

Copy `templates/01_decision_sheet.template.md` and fill it, with `knowledge/worksheets/01_buyer.md`, Part A, for the thinking. It holds:

* the idea in one sentence, and the place;
* **the first area:** the one district, street or group to start in (the briefs ask for it);
* the one person it is for and the moment she or he is in;
* **who pays?**
* **who must say yes before the payer can even be asked?** A building, a school, a clinic, a shop, a parent or an employer can hold the door without paying. Name this gatekeeper, or write “no one”;
* **one unit of delivery:** what one sale delivers, the thing every cost is counted for;
* the limit: what the person can afford to lose finding out, if they gave it;
* the three riskiest beliefs, each as “at least X of Y [named kind of person] will Z by [date]”. No costs are known yet, so use the kit’s default lines (`templates/tests.template.json`) for X and Y now. They are reset at step 5, before any test starts. If there is a gatekeeper, one of the three beliefs is that the gatekeeper says yes.

Where the person has not said, fill the line with your best reading, mark it as yours, and go on.

**Output:** `work/01_decision_sheet.md`. **Done when** every line is filled or marked not given, and the sheet has been shown to the person.

## Step 2. Six studies of the market (the research)

Run the six briefs in `briefs/`, each with `briefs/RESEARCH_RULES.md`. Run them at the same time if you can start helpers; otherwise one after another. Search in the language of the place as well as in English.

| Brief | Question | Output |
|---|---|---|
| R1 | Who already does any part of this here, and what do they charge? | `research/R1_rivals.md` |
| R2 | Who are the buyers, how many, where, and at which moments do they want it? | `research/R2_buyers.md` |
| R3 | What does it cost to deliver here, and what do people already pay for things like it? | `research/R3_costs.md` |
| R4 | How do businesses like this find their first customers here, and which exact routes exist? | `research/R4_routes.md` |
| R5 | Which rules touch it (described, not judged), and what must a lawyer and an accountant answer first? | `research/R5_rules.md` |
| R6 | Who does this best anywhere, step by step, and what do look alike businesses in similar markets show? | `research/R6_best_and_analogues.md` |

Each file marks every fact FULL (page read), PART, SUMMARY (a search summary only), WEAK (a vendor, an aggregator, an anecdote) or NOT FOUND, and ends with what could not be found. **Done when** all six exist and each ends with its gaps.

Then check: a helper who did not write a file opens its ten most load bearing claims at their sources and corrects it (`briefs/CHECK.md`). Expect about one claim in four to be overstated. With one Claude and no helper, do the check yourself in a separate pass, opening each source again as if for the first time, and say plainly in the check log and to the person that it was not independent.

When a search summary and the opened page disagree, the page wins and the summary’s number is dropped.

## Step 3. One file of variables

Put every number the plan will use into `data/variables.json` (copy `templates/variables.template.json`): currency, what one unit of the product or service takes to deliver, wages or material costs, travel or shipping, tools, payment fees, the prices found nearby (the anchors), the buyers counted, and the rules that carry a number. Each with value, unit, kind, source and mark. Then the chosen numbers: the price, any deposit, the size of the first offer, the days promised for delivery and the cap on what is sold for each week or run, each with its reason from the anchors, or marked an allowance (rule 2).

**Sales tax is never left out in silence.** What one sale leaves must show sales tax (VAT or its local name) as its own line, or say beside the result in capitals: SALES TAX NOT COUNTED. When the tax is already inside a consumer price, its share of that price is rate ÷ (100 + rate), not the rate itself. Whether this business must charge it is a question for the accountant, and it comes before the price is shown to anyone.

**Output:** `data/variables.json`. **Done when** no number in the plan is missing from it, every *chosen* number names its anchors or is marked an allowance, and sales tax is shown or declared not counted.

## Step 4. The plan, through the editing lens

Write `PLAN.md` from `templates/PLAN.template.md`, using `knowledge/HANDBOOK.md` for the method and the `jobs-lens` skill for the edit: one person, one sentence under fifteen words, the whole product on one screen with one thing to do, and a list of what was cut.

The plan has these parts and no more: the sentence; the person and the moment; the whole product on one screen (the offer as a customer would see it); what the research says (one table); the sums for one unit, from `tools/sums.py`; the first thirty days; the tests and their lines; how customers are found, in order; the no list; the rules that shape the design; what is not known.

**Output:** `PLAN.md`. **Done when** a stranger can say back what it is, who it is for and what happens this week.

## Step 5. The tests and their lines

Take the tests in the order and with the numbers of `templates/tests.template.json`; `knowledge/TEST_PROTOCOL.md` says how each is run. It numbers its tests differently, so find the match in each test’s `protocol_test`:

1. conversations about the last real time;
2. a message check;
3. the offer by hand;
4. strangers and a costly action;
5. a watched or timed first delivery;
6. whether they come back;
7. partners.

**When there is a gatekeeper, test 7 runs first.** If step 1 names someone who must say yes before the payer can be asked, the partners test goes out in week one, keeping its number, and the offer tests (3 and 4) wait on its answer. Tests 1 and 2, and test 5 on your own things, can run beside it.

**The return check (test 6)** is read in week 5, or within one normal buying interval, whichever is longer. No one repairs a bicycle or moves house every five weeks.

**The day 30 decision** rests on tests 1, 2 and 5 and what is known of 3. The others may still be running: say so, and never read an unfinished test as a result.

Now reset the X and Y of the three beliefs on the decision sheet from the sums, before any test starts. For each test, run `tools/lines.py` to get the go and stop counts and paste the arithmetic. Set the floor for the paid test from the sums: what reaching one person costs, divided by what one sale leaves.

**Output:** `data/tests.json` (copy `templates/tests.template.json`) and one test card for each test in `docs/tests/`, one file per test, as the `test-card` skill says. **Done when** every test has a go count, a stop count or the words “no stop: fix and repeat”, and a date.

## Step 6. The words and the delivery

Write the words a customer sees (`docs/WORDS.md`): the one screen offer, the reply to someone who writes first, the confirmation, the thank you with one introduction asked (after delivery, never at first contact), the honest review ask, the refund. In the customer’s own language where that is not English; the owner reads and settles it. Write how one unit is delivered, step by step and timed (`docs/DELIVERY.md`), with **the delivery promise**: the date said at the moment of sale, no more sold than can be delivered by it, word sent before the date if it will slip, and what each late delivery cost to repair. Where the business shows pictures, or its product is a picture, write the picture protocol (`docs/PICTURES.md`): one fixed setup, one shot list, and the count of pictures true to the object where pictures are what is sold. Write the questions for the lawyer and the accountant in the order they must be answered (`docs/QUESTIONS.md`); the rights questions, a name checked before any design work on it above all, come before anything is public. For work that can hurt someone or damage property (brakes, food, electrics, children, a home), liability and insurance are among the questions that come before the first customer, paid or not. Where the business handles anything of the customer’s (property, data, pictures, a visit to a home), write the one page she or he agrees to (`docs/CONSENT.md`), headed as a draft for the lawyer.

**Done when** nothing in the words breaks rule 4, the promised days and the cap in `docs/DELIVERY.md` match `data/variables.json`, and every question names the rule it comes from.

## Step 7. The page and the repository

If you can publish a page, build the plan as one page a phone can read, from `templates/page/` (the `plan-page` skill says how), with the offer, the sums, the thirty days, the tests and a count reader. If you can use GitHub, put the whole folder in a **private** repository, one issue per test with its counts, milestones for the thirty days, and the forms in `.github/` (`tools/setup_github.sh` creates the labels, the milestones and the issues once the repository exists; it refuses a public repository unless told). Ask before making anything public or sending anything to anyone.

**Done when** the person has a link or a file they can open on a phone.

## Step 8. The scale plan (what happens after “go”)

The first thirty days prove or kill the idea. The scale plan says what the business does once a test passes, so that growth is planned before it is needed. It is written now, before any test has run, so that its first gate can be handed back. Write `SCALE.md` from `templates/SCALE.template.md`, using `knowledge/HANDBOOK.md` steps 3 to 10 and the worksheets:

| Part | What it holds | From |
|---|---|---|
| Channels | The route that passed its test, worked alone until it stops paying, then the next two, each with the count that admits it | Handbook step 3, worksheet 03 |
| Price and packages | The price ladder: the first offer, the second purchase, what a year of one customer could bring, each marked measured or chosen | Handbook step 4, worksheet 04 |
| Keeping customers | What brings a customer back, the return check (in week 5, or within one normal buying interval, whichever is longer) and a second one at month 3 or after the next interval, the win back note, and a group left alone so the effect can be seen | Handbook step 7, worksheet 07 |
| Referral and partners | One introduction asked after delivery; partners paid only for sales they add, shown with a group held back | Handbook step 8, worksheet 08 |
| Measuring | The one count for each stage, read weekly as a count with its range; no channel credited without a holdout | Handbook step 9, worksheet 09 |
| Budget and people | Twelve months in three cases (low, middle, high) from the sums; the first hire only after the count that pays for it; never more than the limit on the decision sheet before the first gate; who does what | Handbook step 10, worksheet 10 |
| The gates | For each move: the test that admits it, its go and stop counts, and its evidence grade from the knowledge base | `knowledge/TEST_PROTOCOL.md` |

Every move in the scale plan carries the grade of its evidence and its own gate. Nothing in it is spent before its gate passes.

**Output:** `SCALE.md`. **Done when** each of the seven parts names its first move, its gate and its grade, and the twelve month budget shows its arithmetic.

## Step 9. Hand back, then keep the counts

Hand back in this order:

1. the sentence;
2. the verdict in three lines: what is cheap, what is unknown, what could stop it;
3. the price and what one sale leaves;
4. the three things to do this week;
5. the scale plan’s first gate;
6. what was not found;
7. what needs a lawyer or an accountant.

If a gatekeeper must say yes first, asking them is one of the three things to do this week. Then stop. From then on the person says the day’s numbers and you record them with `tools/ledger.py` and read each against its line, without softening: go, stop, or neither.

## If the business is already running

Start with an audit instead of step 1. There are two, and they answer different questions:

| Audit | It asks | Output |
|---|---|---|
| `brand-audit` | What does the business show the world, is it one brand, is it the owner’s to use, and what should be kept? For a business with pictures, posts, a shop or order records | `work/BRAND_AUDIT.md` and `work/TASTE_PROFILE.md` |
| `marketing-audit` | Do its offers, prices, channels and results stand up to `knowledge/AUDIT_LENS.md`? | `work/AUDIT.md` |

Run `brand-audit` first where there is something to look at, then `marketing-audit`. Put the fixes of both in one list, rank the fixes by gates first, waste second, then gain against cost, and enter the pipeline at the step the audit shows is weakest.

## How long it takes

With web access and helpers: the research about fifteen minutes, the plan and its parts about thirty more. With one Claude and no helpers: about two hours of working time. With no web access: the plan’s shape in twenty minutes, with every market number waiting on the person.

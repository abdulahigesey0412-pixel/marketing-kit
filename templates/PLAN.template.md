# The plan: [the business] in [the place]

*Copy this file to `PLAN.md`. Fill each part, then delete the lines in italics and every example. Keep the eleven parts and add no others.*

Written [date]. Every number below comes from `data/variables.json`, where each has its source in `research/`. Numbers marked *chosen* are decisions and are what the tests exist to check: each names its found anchors, or is marked *allowance*, a figure with no found anchor that the first deliveries will measure. Neither is ever called found. Nothing here has been tested yet. Nothing has been sent, posted or bought.

**How to read this template.** The examples come from one plan, a closet concierge in Maadi, Cairo, that photographs a client’s wardrobe at home. They show the shape and the size of each part. None of their numbers is true of your business. This table says what the same words mean elsewhere.

| Kind of business | One unit | An action that costs the customer something | What limits a day |
|---|---|---|---|
| Bakery | One weekly order, or one cake | A paid first order, or a refundable order for next week | Oven hours and the delivery round |
| Tutoring | One month of lessons for one learner | A paid first month, or a deposit for a dated lesson | Teaching hours |
| App | One paying customer for one month | A real checkout, or a refundable order before launch | Support hours and hosting |
| Consultancy | One project of fixed size and price | A signed written proposal | The owner’s own days |
| Home service | One visit | A deposit for a dated visit | Minutes on site and travel |

## 1. The sentence

*Under fifteen words: what the customer has afterwards, and by when. No name, no adjectives, no explanation of how.*

**[The sentence.]**

> **Example, replace:** “Your whole wardrobe on your phone by tonight. We come to you.”

## 2. The person and the moment

*One person, not a group; the moment that makes her or him act; what she or he does today instead, including nothing; and whether the research counted that moment or only read about it.*

[One person in one area. The moment. What happens today instead. What the research did and did not find about it.]

**Who pays?** [The user, or someone else: an employer, a parent, a school.]
**Who must say yes before the payer can even be asked?** [Nobody, or name the gatekeeper: a building manager, a school, a clinic, a shop, a parent, an employer.]

*If there is a gatekeeper, she or he is a second person with a reason of her or his own: write it in one line. The partners test (test 7) then runs first, in week one, and tests 3 and 4 wait for it.*

> **Example, replace:** One woman in Degla or Sarayat with more clothes than she can see, a full week, and help at home. The moment is the switch between summer and winter, a trip or a wedding. What she does today: nothing, mostly. The research found these moments in the press but no count of how many households act on them, so they are where to look, not proof.

## 3. The whole product on one screen

*Exactly what a customer would see on a phone: the sentence, what happens, the whole price, how to change one’s mind, and one thing to do. One verb. If it does not fit one screen, cut the product, not the type size.*

> **[The sentence.]**
> [What happens, in two or three short lines, with the size and the time.]
> **[Price]**, the whole price. [The price of anything extra.]
> [The date it arrives or happens, if not at once.]
> [What holds the place, and that it is returned in full.]
> [The one promise that answers the customer’s largest worry.]
> **[One verb: book, order, start, sign.]**

> **Example, replace:** “We come to your home. In about five hours, up to 100 pieces are steamed, photographed and sorted into an album on your phone. EGP 4,000, the whole price. EGP 500 holds your day, returned in full if you change your mind. Your pictures stay with you. Book on WhatsApp.”

## 4. What the research says

*One table, one line for each question that could change the plan. Write “not found” where nothing was found. The last column names the study (R1 to R6). If a study was not run, write “not run” and move its questions to what is not known.*

| Question | What was found | Where |
|---|---|---|
| Does anyone here already do this? | | R1 |
| What do people pay for nearby things? | | R1, R3, R6 |
| What does one unit cost to deliver? | | R3 |
| How did businesses like this find their first customers here? | | R4 |
| Where do these buyers already gather? | | R4 |
| What does the law touch? (described, not judged) | | R5 |
| How many buyers fit? | | R2 |
| [The question about trust or habit that worries you most] | | R2 |

> **Example, replace:** Does anyone in Cairo do this? One firm sells a home session with wardrobe photographs for EGP 7,500, only inside a styling bundle. No one sells the catalogue by itself (R1). How many affluent households are in Maadi? Not found (R2).

## 5. The sums for one unit

*Run `python3 tools/sums.py --from data/variables.json` and copy the lines, first at the middle cost, then at the highest honest cost. Under the table write what is not included and the things that follow from it. Beside a chosen price write the weakest mark among its anchors. If the tool warns that a line was not counted, write “not counted” in its row and say below that what is left is overstated; for sales tax write SALES TAX NOT COUNTED beside the result.*

One unit is [one unit].

| Line | Middle case ([currency]) | High cost case ([currency]) |
|---|---|---|
| Price (*chosen*; weakest anchor: [mark]) | | |
| Labour: hours × wage | | |
| Employer’s share on top of pay | | |
| Materials | | |
| Travel or shipping for one unit | | |
| Travel for the day ÷ [N] units a day | | |
| Paid tools and services | | |
| Equipment, spread over [N] units | | |
| Payment fee | | |
| Sales tax inside the price: rate ÷ (100 + rate) of the price, or SALES TAX NOT COUNTED | | |
| **Left** | | |

Not included: [the owner’s own time, income tax, insurance, anything else left out or not found].

What follows:

1. [Is the open question the cost, or whether people want it?]
2. [How many units a month pay for the first person hired: monthly cost ÷ what one unit leaves.]
3. [What limits a day, as a number: (working minutes in a day − fixed minutes a day) ÷ units a day = the most minutes one unit may take.]
4. [If a day holds more than one unit: how many units pay for the day? The day’s wages, travel and other day costs ÷ (price − what each unit costs by itself), rounded up.]

> **Two worked examples of the limit, replace.** A repair day of eight bikes: (480 − 60) ÷ 8 = 52.5 minutes a bike. The closet concierge, where one visit fills the day: (480 − 20) ÷ 1 = 460 minutes a visit, and 460 ÷ 100 = 4.6 minutes a piece.

> **Example, replace:** Price 4,000; labour 5.333 hours × 55.29 = 294.9; employer’s insurance 55.3; taxi 70.0; image redrawing 561.3; kit 136.7; left 2,881.8. What follows: five visits a month cover one assistant (13,656 ÷ 2,882 = 4.7), and the open question is whether people want it, not whether it can be afforded.

## 6. The first thirty days

*Four or five rows, each with a date and something a stranger could check. Questions for a lawyer or an accountant that block the start come first; practice on yourself or a friend comes before any customer. If the work can hurt someone or damage property (brakes, food, electrics, children, homes), no customer’s delivery happens before the liability and insurance answers are written.*

| When | What | Done when |
|---|---|---|
| **This week** (to [date]) | [The blocking questions in `docs/QUESTIONS.md`; one full unit made or delivered for yourself, timed] | [Answers written down; the time for one unit known] |
| **This week** | Any proposal that has 45 days to be answered goes out now, on the owner’s own word: to gatekeepers or partners (test 7), or to firms in place of test 4 | [Ten] sent; the 45th day written down |
| **[Dates]** | Twelve conversations (test 1). Ten strangers read the one screen (test 2) | Counts in the ledger |
| **[Dates]** | The offer by hand to everyone you know who fits (test 3), once any gatekeeper has said yes. The first deliveries, timed (test 5) | [Paid commitments] counted; five deliveries timed |
| **Day 30: [date]** | Decide: go on, change one thing, or stop | A decision written with its counts |

**What the day 30 decision rests on:** tests 1, 2 and 5, and what is known of test 3 by then. It does not wait for the rest. The 45 day proposals are still open on day 30, which is why they go out in week one. The 300 strangers of test 4 usually take longer than a month, and test 4 starts only if test 3 passes. A test still running is written “not yet”, never as a pass or a fail.

**Optional: a launch ritual.** *For a thing made in runs. Delete this if the limit is not true. It starts only after test 3 says go.*

| Part | Fill |
|---|---|
| The run | {N} units, numbered 1 to {N}. **Why no more:** [the true reason: material, hours, one pair of hands]. It equals or is below `delivery_promise.cap` |
| The date | Opens [date], delivered by [date]. The days left are named in [one to three] posts, never as a clock beside the price |
| The name for the people who buy | [Name], used in the thank you, never to press anyone |
| What happens when it is sold out | [Nothing more is sold from this run.] A second run is not promised, and is never called the last one if it may not be |

*The ritual is practice, from one brand audit (grade E: one case). The evidence is thin, and part of it is against:*

* *A true limit: the direction is supported, but 384 of 416 effects were hypothetical (`knowledge/MYTHS.md`, 15.3); one vendor’s tests gave 2.9 percent more revenue a visitor without recording whether the limits were true (41 T3, B). Manufactured scarcity is ruled out (`knowledge/KNOWLEDGE.md`, section 4, angles 5 and 6).*
* *A countdown: the evidence goes against this part of the ritual. A timer did nothing in one large test, 14.3 against 14.8 percent, p = 0.78 (11 T8, A), and countdowns are on the knowledge base’s list of what does not work at a launch (angles 5 and 6). Name the date because it is useful, and expect no lift.*
* *One day and a short window: film projects with longer campaigns did worse, an association only (06_05 T2, A).*
* *A name for buyers: untested here; membership of a brand community alone brought no gain in two randomised tests (41 T8, B).*

> **Example, replace:** This week: take the first six questions to a lawyer, buy the kit, and catalogue the owners’ own two wardrobes, timed. Done when the answers are written down and the minutes a piece are known.

## 7. The tests and their lines

*Copy from `data/tests.json`. Every go and stop count is written, with its arithmetic, before anyone is asked anything, and never moves after a result. Count people you know apart from strangers.*

These are decision rules chosen by the study behind the kit, worked with `tools/lines.py`. They are not findings, and a go count is never a forecast.

**If someone must say yes before the payer can be asked** (part 2), test 7 runs FIRST, in week one: ten written proposals to such people, go at 2 of 10, stop at 0 of 10. Tests 3 and 4 wait for its go. Tests 1 and 2 run meanwhile, and so does test 5 on your own things. The tests keep their numbers.

| No. | Test | Go | Stop | Between | Date |
|---|---|---|---|---|---|
| 1 | **Twelve conversations** with people who had this need in the last 90 days. First question: [ ] | 6 of 12 describe a recent, costly episode (25.5 to 74.5 percent) and 3 of 12 take a commitment (8.5 to 54.0) | Fewer than 3 of 12 with an episode (a judgement) | Change the person, 12 fresh | |
| 2 | **Ten strangers read the one screen** | 7 of 10 say back what it is and who it is for (39.2 to 89.4) | 0 of 10 | Rewrite, 10 fresh | |
| 3 | **The offer by hand** to about 100 named people, one to two weeks | 10 or more name a next step (5.4 to 17.7) | Under 5 (a judgement) | Change one thing | |
| 4 | **Strangers pay:** 300 qualified visitors through one route | 12 or more of 300 (2.2 to 7.0), at a 2 percent floor. Your floor: cost to reach one person ÷ what one sale leaves = [ ] percent | 0 of 300 (under 1.6) | 1 to 11: change one thing, 300 fresh | |
| 5 | **Five timed deliveries** | 4 of 5 customers accept with nothing redone (35.9 to 97.5), at or under [ ] minutes a [unit]: (working minutes − fixed minutes a day) ÷ units a day | No stop: fix and repeat | | |
| 6 | **Do they come back?** | 8 of the first 40 [use it or order again] in week 5, or within one normal buying interval, whichever is longer (10.3 to 35.1); 3 of the first 10 buy a second paid thing within 60 days (10.6 to 60.8) | 0 of 40 (under 7.5) | Ask why | |
| 7 | **Partners:** ten written proposals to businesses that already serve this buyer, or to the gatekeepers of part 2 | 2 of 10 agree in writing within 45 days (4.9 to 52.2) | 0 of 10 (under 26) | 1 of 10: change one thing | |

*If you sell to firms and cannot reach 300 visitors, replace test 4 with ten written proposals at the real price: go at 2 of 10 signed within 45 days, stop at 0 of 10.*

**Where each test comes from.** `knowledge/TEST_PROTOCOL.md` numbers its tests differently. This plan always uses the kit’s numbers, on the left.

| The kit’s test | The protocol test it comes from |
|---|---|
| 1. Twelve conversations | 1. Problem interviews |
| 2. Ten strangers read the one screen | 2. Message check |
| 3. The offer by hand | 5. The hand carried launch |
| 4. Strangers pay | 4. Pre sale: the binding offer, run as one with 3. The honest smoke test |
| 5. Five timed deliveries | 6. Watched use, for the line of 4 of 5; the time limit is the kit’s own |
| 6. Do they come back? | 7. The pilot and the retention checks, for 6a; 6b is the kit’s own line |
| 7. Partners | 8. Seeding and partner tests, for its purpose; the line of 2 of 10 in 45 days is from 4. Pre sale: the binding offer (B2B) |

> **Example, replace:** Test 1’s first question was “Who would you let do this in your home?”, because no source said whether women expect a woman to come. Test 4’s floor at a market was the table fee ÷ (women who stop × 2,882).

## 8. How customers are found, in order

*Three routes at most, in the order they will be tried, each with the reason from R4 or the grade from `knowledge/`. Start with people reachable by name. Say what permission is needed before a message is sent. If a study was not run, write “not run” and move its questions to what is not known.*

1. **[People you know, then one introduction from each customer, asked after delivery.]** A personal invitation converted 10 percent a message against about 0.1 percent for automatic notices (3 T3, A).
2. **[Where these buyers already gather.]** [Reason, and the fee or rule, or “not found: ask”.]
3. **[One more route, only after the first two are judged.]**

> **Example, replace:** First, people the owners know, because both Cairo home services whose start is documented began that way (R4). Second, the Thursday market on Road 250 and the school parents’ bazaar. Third, one Instagram page, judged by bookings and not by views.

## 9. The no list

*What will not be done, and the count that would change each one. Aim for eight to ten. If nothing hurts to leave out, the list is not finished.*

1. No [larger product: an app, a shop, a second line] until test 6 passes.
2. No paid advertising and no paid creators until one route converts.
3. No discounts, no countdown clocks, no invented scarcity. A real limit may be stated because it is true, and a true opening date may be named (part 6, the launch ritual).
4. No second area until [the first] works.
5. No hire before [the count that pays for it].
6. No customer’s name, address, phone or picture in the repository, ever. Counts only.
7. No customer’s private material sent to any outside service until the lawyer has answered.
8. No logo or name project before the first ten customers. The one page system in the `identity-brief` skill (two typefaces, one palette, one picture setup) is a set of choices, not a project.
9. [What this business in particular is tempted to do first.]

> **Example, replace:** No app: an album on her phone is the product until test 6 passes. No stylist yet: the lookbook is the second purchase. No hire before ten paid visits.

## 10. Rules that shape the design (described, not judged)

*Only the rules that change what the customer sees or what is stored. Say what a source says, never what the law means for you. The full list is `docs/QUESTIONS.md`. If a study was not run, write “not run” and move its questions to what is not known.*

1. [What a source says about contracts, receipts and showing the price.]
2. [What a source says about changing one’s mind and getting money back.]
3. [What a source says about personal data, or about food, children, health or money, if it applies.]
4. [What a source says about messages to people who did not ask for them.]

> **Example, replace:** A booking made by message can be withdrawn within 14 days, as described in R5; the deposit goes back the same way it came.

## 11. What is not known

*Every “not found” and every “not run” that matters, the first line always being whether anyone here will pay. Name the test or the person that will answer each.*

1. Whether anyone in [the place] will pay for this. That is the plan.
2. [What was not found], to be answered by [test or person].
3. [Any study not run, and the questions it would have answered.]
4. [Every allowance in the sums, and the delivery that will measure it.]

> **Example, replace:** Whether women expect a woman to do the visit (test 1). How many affluent households there are. Any table fee or group rule (ask).

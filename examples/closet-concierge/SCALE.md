# The scale plan: a closet concierge in Maadi

*This example’s research files and playbooks are not shipped with the kit, so a path named below may not open.*

**An example. Nothing here has been tested; every move waits behind its gate.**

Written 23 December 2026, from `PLAN.md` and `data/variables.json`. This says what happens after a test says go. It is not a forecast, and nothing in it is spent before its gate passes.

**How to read it**

1. **Every figure carries its kind:** *found* (read in a source), *derived* (arithmetic, shown) or *chosen* (a decision, to be tested). “Not found” means the research looked and did not find it.
2. **Every go and stop count is a decision rule chosen by the study** or, where marked, by this plan. None is a finding, and a go count is never a rate to forecast with. The arithmetic is pasted in part 7.
3. **Every move has a grade.** A: tested and read in full. B: tested, known in part. C: a practitioner or vendor with numbers and no comparison. D: opinion. E: one person’s claim. “No grade” means plain arithmetic or a rule of this kit. Marks such as (3 T7, C) are the study’s own.
4. Test numbers are those of `PLAN.md` section 7.

**Where we start.** Tests passed: none. The route that passed: none. What one visit leaves: EGP 2,882 (derived, `tools/sums.py`), at a price of EGP 4,000 (chosen).

**Gate 0, before everything.** The lawyer answers the first six questions in `docs/QUESTIONS_FOR_LAWYER.md`. Until then only the owners’ own wardrobes are photographed.

## 1. Channels

One route at a time, worked by hand. The next opens only when the one before it has been judged.

| Move | Gate: go | Stop | Grade |
|---|---|---|---|
| **First move:** the offer by hand to about 100 named women the owners know in Degla and Sarayat | Test 3: 10 of 100 name a next step | Under 5 (a judgement) | First customers by name: (41 T4, C). One route by hand: (3 T7, C) |
| Second route: the Thursday market on Road 250 | Test 3 has passed; then test 4: 12 of 300 strangers pay the deposit | 0 of 300 | Testing routes against a written line: (41 T5, D) |
| Third route: the school parents’ bazaar, or a mothers’ group whose admin says yes | The market has been judged; then test 4 again, 300 fresh women | 0 of 300 | (41 T5, D) |
| Fourth route: one Instagram page, answered on WhatsApp | The same, 300 fresh women, judged by deposits and not views | 0 of 300 | (41 T5, D) |
| Paid reach | **Closed for these twelve months.** See below | | The gate: (17 T1, A for elasticities, D for the gate). The learning floor: (17 T3, B) |

**What a booking costs to win: not found.** Finding it is part of the gate. In test 4 write down every pound and hour the route took, then divide by the deposits. Two limits can be worked out now:

* The most a booking may cost is what the visit leaves, 2,882 (derived). At that cost nothing is left.
* The 2 percent floor in test 4 (chosen) holds only while reaching one qualified woman costs 0.02 × 2,882 = **EGP 57.6 or less** (derived). If the market table costs more than that for each woman who stops, work the floor again and run `tools/lines.py go 300 FLOOR` before the test, never after.

**Why paid reach stays closed.** The plan allows no advertising before one route converts. There is a second reason. Meta needs about 50 events in 7 days for each advertisement set (17 T3, B). At one visit a day (chosen), 50 bookings would fill 50 days (derived). This business cannot serve the bookings that platform needs to learn from.

**Caution that binds.** It will not spread by itself: each customer brings about 0.1 to 0.4 others where spread can be seen (3 T5, A).

## 2. Price and packages

| Rung | Price (EGP) | What it leaves (EGP) | Measured or chosen |
|---|---|---|---|
| The first offer: one visit, up to 100 pieces | 4,000 | 2,882 (derived) | Chosen; not measured |
| The second purchase: a lookbook of ten outfits | 2,000 | Not found: nobody has timed one | Chosen; not measured |
| One client in a year | 4,000 + (2,000 × the share who buy the lookbook) | Not known until both are counted | The share is not known |

As an illustration only: if 3 in 10 bought the lookbook, one client would bring 4,000 + (0.3 × 2,000) = EGP 4,600 in price (derived from chosen figures).

| Move | Gate: go | Stop | Grade |
|---|---|---|---|
| **First move:** hold one whole price, EGP 4,000, shown plainly, for the year | Test 4: 12 of 300 pay the deposit | 0 of 300 | One plain price: (23 T7, B). A binding offer measures price: (22 T6, B) |
| Offer the lookbook to the first ten clients, as a test | Test 6b: 3 of 10 buy it within 60 days. Time and cost the first one, because what it leaves was not found | None: ask why, change one thing | Decision rule; no grade |
| Sell the lookbook to everyone | Test 6a **and** test 6b both say go: clients come back first | 0 of 40 in test 6a | Decision rule; no grade |
| Try EGP 4,500 with new clients only | Test 4 has passed at 4,000; then 17 of 300 pay at 4,500 | 3 or fewer of 300: keep 4,000 | Decision rule (23); a binding offer (22 T6, B) |

**The sum for 4,500.** It is the top of the one local price a buyer can compare, 4,000 to 4,500 (found). It would leave 2,882 + 500 = 3,382 (derived). It wins only if it keeps more than 2,882 ÷ 3,382 = 85.2 percent of the buyers (derived). Against 12 of 300, which is 4 percent, the floor is 4 × 0.852 = 3.41 percent (derived), and that gives the 17 and the 3. If test 4 ends on another count, work the floor again before the test.

**Caution that binds.** No discounts, as the plan says. Across 25 products, promotions left no lasting after effect (15 T6, B).

## 3. Keeping customers

| What | Ours |
|---|---|
| The reason to come back | The next time she must handle every piece: the change of season, a trip, the move to Sāḥil, a wedding, Ramaḍān and ʿĪd. How many households act on these: not found |
| The check at week 5 | One question by message: have you opened the album this week? We keep no pictures, so asking is the only way to know. Ask her permission at the visit |
| The check at month 3 | The same question to the same clients |
| The win back note | One note when the season turns, then silence. Only to clients who agreed to hear from us, and never to someone who asked for a refund |
| The group left alone | Every other client by date of visit |

| Move | Gate: go | Stop | Grade |
|---|---|---|---|
| **First move:** a table of clients by month of first visit, in counts, with no names in it | Test 6a: 8 of the first 40 open the album in week 5 | 0 of 40 | Counting by start month: (19 T1, A as arithmetic) |
| The check at month 3 | 8 of the same 40 still open it (chosen here; the study sets no line) | 0 of 40 | No grade |
| Send the win back note | Test 6a says go, and half the clients are left alone | Any sign that the contacted half does worse | (19 T3, B); (18 T10, B) |
| Build or license an app | Test 6 passes | Test 6 does not pass | No grade: the plan’s no list |

**When this gate can be read.** It needs 40 clients. In the budget below, the high case reaches the fortieth in month 6 and the middle case in month 10. The low case never does (derived). So the lookbook for everyone, and any app, may not open this year.

**The app licence** costs EGP 24,999.99 a year for ten clients (found). That is 24,999.99 ÷ 2,882 = 8.7, so nine visits (derived). It is in no case of the budget.

**Caution that binds.** Contact can cause leaving: in one telecom test a helpful mailing left 10 percent gone against 6 percent of those not contacted (19 T3, B). With these numbers the group left alone is a guard against harm, not a measurement.

## 4. Referral and partners

| Move | Gate: go | Stop | Grade |
|---|---|---|---|
| **First move:** the day after the visit, ask each client once for one introduction, in the words of `docs/WORDS.md` | Of the first 10 asked, 3 send someone who writes to us (chosen here) | 0 of 10: ask why, change the words | One personal message: (3 T3, A). Words of help, nothing for the sender: (21 T4, B, never retested) |
| Ten written proposals: the two concierge firms, laundries that collect, the resale app, an organiser | Test 3 has passed; then test 7: 2 of 10 agree in writing within 45 days | 0 of 10 | Obvious fit: (40 T3, B). The line is a decision rule |
| Pay a partner | Of its first 50 claimed sales, 27 or more are women we had no contact with | 13 or fewer of 50 | Decision rule (40); pay only for added sales: (40 T1, A for prevalence, C for method) |

**No partner is paid this year.** Fifty claimed sales from one partner is more than the whole low case (12 visits) and almost all of the middle case (54). What a partner would ask for: not found. The ten proposals are how to find out.

**Cautions that bind**

* Never ask for an introduction at first contact. A share request at the offer cut the customer’s own response from 9.05 to 7.22 percent (21 T5, A, working paper).
* No reward for the client who introduces a friend, and no discount for the friend.
* If a partner is ever paid, that is said beside the recommendation, in plain words (40 T10, official guidance).

## 5. Measuring

One count for each stage, written weekly as x of n. Counts only: no name, address, phone or picture.

| Stage | The one count | Now |
|---|---|---|
| Reached | Women shown the offer, warm and strangers apart | 0 |
| Committed | Deposits paid | 0 |
| Delivered | Albums accepted with no rework | 0 |
| Returned | Albums opened in week 5 | 0 |
| Introduced | Clients who say a person told them | 0 |

| Move | Gate: go | Stop | Grade |
|---|---|---|---|
| **First move:** one tagged link for each door, and one question to every client: “How did you hear of us?” | 15 of 20 tagged links arrive tagged | 5 or fewer of 20 | Tags: (9 T1, A as the maker’s requirement, C). The question: (9 T6, C, D, B) |
| Credit a route with bookings | Switch it off and on; from 10 visits a period, total visits fall to 2 or rise to 23 | Anything smaller: do not credit it | (9 T3, A); noise table (9 T2, A) |
| Count the market | 30 names or homes drawn at random from Degla and Sarayat: 6 of 30 fit and can be reached | 0 of 30 (a judgement) | Decision rule (32) |

**What cannot be known yet.** One visit a day is seven a week at most, and the noise table needs about ten in a period. So no route can be credited week by week. Only the high case reaches ten a month, so only there could a route be judged, month against month.

**How many affluent households there are: not found.** The one near figure is 12,800 households in the Sarayat census units (derived in the research), rich and poor together. The middle case needs 54 ÷ 12,800 = 0.42 percent of them and the high case 104 ÷ 12,800 = 0.81 percent (derived). That says the cases are not absurd. It does not say the buyers exist. The count of 30 is the first step to finding out, and it is a gate for any second district.

## 6. Budget and people

**The most we can lose without regret: not set.** The owners write it before the first pound is spent (24 T3, B and D). What is known to go out before the first paid visit:

| Known cost before the first client | EGP | Kind |
|---|---|---|
| The kit: 136.7 × 50 visits | 6,835 | Derived |
| Redrawing the owners’ own two wardrobes: 2 × 100 × 3 × 1.87 | 1,122 | Derived; the three attempts are chosen |
| **Known total** | **7,957** | Derived |
| Lawyer, accountant, registration | Not found | Ask in the first week |
| Market table | Not found | Ask the Community Services Association |

**Twelve months in three cases.** The visits are chosen illustrations, not forecasts. Each case uses the same 2,882, so only the number of visits changes.

| Row | Low | Middle | High | Kind |
|---|---|---|---|---|
| a. Visits in twelve months | 1 × 12 = 12 | 3 + 3 + 4 + 4 + (5 × 8) = 54 | 3 + 5 + 7 + 9 + (10 × 8) = 104 | Chosen |
| b. Left from visits: a × 2,882 | 34,584 | 155,628 | 299,728 | Derived |
| c. The owners’ own two wardrobes | − 1,122 | − 1,122 | − 1,122 | Derived |
| d. Kit bought and not yet earned back: 136.7 × (50 − visits) | 136.7 × 38 = − 5,194.6 | 0 | 0 | Derived |
| e. Lookbooks | 0 | 0 | 0 | Gate closed; what one leaves was not found |
| f. Cost of winning bookings | Not found | Not found | Not found | Test 4 finds it |
| **g. Left with no one hired** | **28,267.4** | **154,506** | **298,606** | Derived |
| h. Assistant: 13,656 × months | 0 | 13,656 × 6 = − 81,936 | 13,656 × 9 = − 122,904 | Derived |
| i. Labour already charged in row b, given back: 350.2 × visits in those months | 0 | 350.2 × 30 = + 10,506 | 350.2 × 89 = + 31,167.8 | Derived |
| **j. Left if the assistant is hired when her gate opens** | **28,267.4** | **83,076** | **206,869.8** | Derived |

**Not in the table,** because no figure was found: what a booking costs to win, the lawyer and accountant, table fees, phone and data, paid travel time and the time to build the album. Tax is described as 0.4 to 1.5 percent of turnover (found). On a turnover of 48,000, 216,000 and 416,000 that is 192 to 720, 864 to 3,240 and 1,664 to 6,240 (derived). An accountant must confirm it, and say whether VAT applies.

**The ceiling.** One visit a day (chosen). A month of 208 working hours (the divisor in the wage sums) in days of 8 hours is 26 days, so 26 visits a month and 26 × 12 = 312 a year. At 2,882 each that is 899,184 (derived). It is the most this shape of business can hold, not a target. The high case uses a third of it: 104 ÷ 312.

**Month by month,** in EGP. The total starts at − 7,957. Each of the first 50 visits adds 2,882 + 136.7 = 3,018.7, because the kit is already paid for; each later visit adds 2,882. “Hired” takes off 13,656 a month and gives back 350.2 a visit.

| Month | Low: visits | Low: running total | Middle: visits | Middle: hired from month 7 | High: visits | High: hired from month 4 |
|---|---|---|---|---|---|---|
| 1 | 1 | − 4,938.3 | 3 | 1,099.1 | 3 | 1,099.1 |
| 2 | 1 | − 1,919.6 | 3 | 10,155.2 | 5 | 16,192.6 |
| 3 | 1 | 1,099.1 | 4 | 22,230.0 | 7 | 37,323.5 |
| 4 | 1 | 4,117.8 | 4 | 34,304.8 | 9 | 53,987.6 |
| 5 | 1 | 7,136.5 | 5 | 49,398.3 | 10 | 74,020.6 |
| 6 | 1 | 10,155.2 | 5 | 64,491.8 | 10 | 94,053.6 |
| 7 | 1 | 13,173.9 | 5 | 67,680.3 | 10 | 113,539.8 |
| 8 | 1 | 16,192.6 | 5 | 70,868.8 | 10 | 132,205.8 |
| 9 | 1 | 19,211.3 | 5 | 74,057.3 | 10 | 150,871.8 |
| 10 | 1 | 22,230.0 | 5 | 77,245.8 | 10 | 169,537.8 |
| 11 | 1 | 25,248.7 | 5 | 80,434.3 | 10 | 188,203.8 |
| 12 | 1 | 28,267.4 | 5 | 83,076.0 | 10 | 206,869.8 |

**What it shows**

1. The known costs come back at the third paid visit in every case. The costs not found will move that.
2. **Hiring at five visits a month pays for her and little else.** Those months leave 5 × (2,882 + 350.2) − 13,656 = 2,505 instead of 14,410 (derived). The owners buy back their days. They earn more only if the visits then rise.
3. If the visitor is paid like a freelance carer, a visit leaves 2,141.1 instead (derived), and the low case leaves 12 × 2,141.1 = 25,693.2 before rows c and d.

**Who does what**

| Role | Who | Kept or handed over |
|---|---|---|
| The person, the offer, the price | The owners | Kept (24 T8, C) |
| The client’s conversation on WhatsApp | The owners | Kept |
| The visit | The owners, one at every visit | Handed to the assistant only after gate 8 |
| The counts and the one contact list | One owner, named | Kept, outside GitHub |

| Move | Gate: go | Stop | Grade |
|---|---|---|---|
| **First move:** the offer by hand (test 3), with the most we can lose written first | 10 of 100 name a next step, inside the cap | Under 5, or the cap is reached | Affordable loss: (24 T3, B and D) |
| Hire one assistant at 11,500 × 1.1875 = 13,656 a month (derived) | 13,656 ÷ 2,882 = 4.7, so 5 paid visits a month for two months in a row (the two months are chosen), **and** ten paid visits in all | Fewer than 5 in either month: do not hire | No grade: arithmetic and the plan’s own rule |

**Caution that binds.** Whether women expect a woman to do the visit was not found, and neither was how social insurance applies to part time work. Test 1 answers the first and the accountant the second, before anyone is hired.

## 7. The gates

Every move on one page, in the order it can open. A line never moves after a result.

| Order | Move | Test that admits it | Go | Stop | Grade of the move | Count so far | Open? |
|---|---|---|---|---|---|---|---|
| 0 | Photograph anyone else’s wardrobe | Lawyer’s first six questions | All six answered | Any answer that forbids it | No grade | 0 of 6 | Closed |
| **1 (first move)** | Sell visits to women the owners know, and introductions | Test 3 | 10 of 100 | Under 5 | (41 T4, C); (3 T7, C) | None | Closed |
| 2 | Take a booking every day | Test 5 | 4 of 5 albums accepted, at 4.6 minutes a piece or less | None: fix and repeat | No grade: arithmetic | None | Closed |
| 3 | Work the Thursday market | Gate 1, then test 4 | 12 of 300, with the cost of a booking written down | 0 of 300 | (41 T5, D) | None | Closed |
| 4 | Work with partners, unpaid | Gate 1, then test 7 | 2 of 10 | 0 of 10 | (40 T3, B) | None | Closed |
| 5 | Open the next route | Gate 3 judged, then its own test 4 | 12 of 300 | 0 of 300 | (41 T5, D) | None | Closed |
| 6 | Try EGP 4,500 | Gate 3 says go, then the price test | 17 of 300 | 3 or fewer | (22 T6, B) | None | Closed |
| 7 | Sell the lookbook to everyone | Test 6a and test 6b | 8 of 40, and 3 of 10 | 0 of 40 | No grade: decision rule | None | Closed |
| 8 | Hire one assistant | The hiring count | 5 a month for two months, and 10 paid visits in all | Below it | No grade: arithmetic | 0 paid visits | Closed |
| 9 | Open a second district | Maadi works: gates 3, 7 and 8 have all passed, and 5 visits a month hold for three months after the hire (chosen). Then the count of 30 in the new district | 6 of 30 | 0 of 30 (a judgement) | No grade: the plan’s own rule | None | Closed |
| 10 | Pay for reach | Not in these twelve months | | | (17 T1, A for elasticities, D for the gate) | None | Closed |

**What a second district would cost.** The taxi is 237.4 to New Cairo and 385.0 to Sheikh Zayed, against 70.0 in Maadi (derived in the research). A visit would leave 2,882 − 167.4 = 2,714.6 or 2,882 − 315.0 = 2,567.0 (derived). The journey is not the obstacle. Proof in Maadi is.

If a gate reads neither go nor stop, change one thing and run it again with fresh people. If it reads stop, take the move out and write the reason beside it.

**The arithmetic,** from `python3 tools/lines.py` (`interval`, `zero`, `go` and `stop`), run on 23 December 2026:

```text
Test 3, go     10 of 100   12 / 104 = 0.1154   half width 0.0614    5.4 to 17.7 percent
Test 3, stop    4 of 100    6 / 104 = 0.0577   half width 0.0448    1.3 to 10.3 percent (a judgement)
Test 4, go     12 of 300   14 / 304 = 0.0461   half width 0.0236    2.2 to  7.0 percent (floor 2)
Test 4, stop    0 of 300   rule of three 1.0 percent; adjusted Wald upper bound 1.6 percent
Test 5, go      4 of 5      6 / 9   = 0.6667   half width 0.308    35.9 to 97.5 percent
Test 6a, go     8 of 40    10 / 44  = 0.2273   half width 0.1238   10.3 to 35.1 percent
Test 6a, stop   0 of 40    rule of three 7.5 percent; adjusted Wald upper bound 10.7 percent
Test 6b, go     3 of 10     5 / 14  = 0.3571   half width 0.251    10.6 to 60.8 percent
Introductions   3 of 10    the same as test 6b
Introductions   0 of 10    rule of three 30.0 percent; adjusted Wald upper bound 32.6 percent
Test 7, go      2 of 10     4 / 14  = 0.2857   half width 0.2366    4.9 to 52.2 percent
Test 7, stop    0 of 10    the same as introductions
Price, go      17 of 300   19 / 304 = 0.0625   half width 0.0272    3.5 to  9.0 percent (floor 3.41)
Price, stop     3 of 300    5 / 304 = 0.0164   half width 0.0143    0.2 to  3.1 percent (floor 3.41)
Count, go       6 of 30     8 / 34  = 0.2353   half width 0.1426    9.3 to 37.8 percent
Count, stop     0 of 30    rule of three 10.0 percent; adjusted Wald upper bound 13.8 percent (a judgement)
Partner, go    27 of 50    29 / 54  = 0.537    half width 0.133    40.4 to 67.0 percent
Partner, stop  13 of 50    15 / 54  = 0.2778   half width 0.1195   15.8 to 39.7 percent
Tags, go       15 of 20    17 / 24  = 0.7083   half width 0.1818   52.6 to 89.0 percent
Tags, stop      5 of 20     7 / 24  = 0.2917   half width 0.1818   11.0 to 47.4 percent
```

**Today, 23 December 2026:** every gate is closed. The next to open is gate 0, the lawyer’s six answers. Then gate 1, the offer by hand.

# The plan: a closet concierge in Maadi

*This example’s research files and playbooks are not shipped with the kit, so a path named below may not open.*

Written 22 December 2026. Every number below comes from `data/variables.json`, where each has its source in `research/`. Numbers marked *chosen* are decisions made from found anchors and are what the tests exist to check. Nothing here has been tested yet. Nothing has been sent, posted or bought.

## 1. The sentence

**Your whole wardrobe on your phone by tonight. We come to you.**

## 2. The person and the moment

One woman in Degla or Sarayat. She has more clothes than she can see, a full week, and help at home. Something is making her handle every piece anyway: the switch between summer and winter, a trip, the move to Sāḥil, a wedding, Ramaḍān and ʿĪd. The research found these moments in the Egyptian press but found no count of how many households act on them (`research/cairo/R2_buyers_and_areas.md`, section 5). So they are where to look, not proof.

What she does today instead: nothing, mostly. Indyx’s own founder managed 15 pieces in her first hour of doing it herself. That hour is what she is paying to skip.

## 3. The whole product on one screen

> **Your whole wardrobe on your phone by tonight.**
> We come to your home. In about five hours, up to 100 pieces are steamed, photographed and sorted into an album on your phone. You give us ten minutes at the start and ten at the end.
> **EGP 4,000**, the whole price. EGP 25 a piece after the first hundred.
> EGP 500 holds your day, returned in full if you change your mind.
> Your pictures stay with you. We keep nothing.
> **Book on WhatsApp.**

That is all there is on day one: a visit, and an album. One verb: book.

## 4. What the research says

| Question | What was found | Where |
|---|---|---|
| Does anyone in Cairo do this? | One. pstyled sells a home session with wardrobe photos and a digital wardrobe for EGP 7,500, only inside a styling bundle. No one sells the catalogue by itself | R1 |
| What do people pay for nearby things? | A pstyled styling session with no visit: EGP 4,000 to 4,500. The same visit in Dubai: about EGP 13,217 for 100 pieces. In the US: about EGP 16,027. No Cairo organiser publishes a price | R1, R6 |
| What does a visit cost to deliver? | EGP 437 to 1,348 for 100 pieces in Maadi, by wage. Careful middle case: EGP 1,118 | R3 |
| Is the picture making the cost? | No. EGP 1.87 a piece | R3 |
| How did Cairo home services start? | Through friends and referrals, with the founder checking on every early customer. Neither of the two documented ones credits Instagram or advertising for its first clients | R4 |
| Where do Maadi’s women already gather? | The Community Services Association on Road 250 (a market every Thursday), the Cairo American College parents in Degla, mothers’ and expatriate women’s groups | R4 |
| What does the law touch? | Photographs inside a home; sending personal data to a foreign service (a permit is described); Arabic contracts and receipts; a 14 day right to withdraw from a booking made at a distance; no home visit to sell unless asked beforehand | R5 |
| Do women expect a woman to do the visit? | Not found anywhere. It is the first interview question | R2 |
| How many affluent households are in Maadi? | Not found. About 12,800 households in the Sarayat census units is the researcher’s own arithmetic | R2 |

## 5. The sums for one visit of 100 pieces

| Line | Careful middle case (EGP) | If the visitor is paid like a freelance carer (EGP) |
|---|---|---|
| Price (*chosen*) | 4,000 | 4,000 |
| Labour, 5.333 hours | 55.29 × 5.333 = 294.9 | 204.55 × 5.333 = 1,090.9 |
| Employer’s social insurance, 18.75 percent of an employee’s pay | 55.3 | 0 (a freelance visitor is not an employee) |
| Taxi, round trip within Maadi | 70.0 | 70.0 |
| Redrawing, three attempts a piece | 187.1 + 374.2 = 561.3 | 561.3 |
| Kit, spread over 50 visits | 136.7 | 136.7 |
| **Left** | **2,881.8** | **2,141.1** |

The insurance share is as R5 describes it (capped salary; how it applies to part time or hourly work was not found). Not included: paid travel time, the time to build the album, phone and data, and tax (0.4 to 1.5 percent of turnover under the small business law, as described in R5; an accountant must confirm, and must say whether VAT applies). SALES TAX NOT COUNTED: if VAT does apply and sits inside the price, less is left.

Three things follow.

1. **In Cairo the visit is cheap to deliver. The open questions are whether people want it and whether they trust a stranger with their wardrobe.** This is the opposite of the US, where labour ate the price.
2. **Five visits a month cover one assistant** at the middle wage with the employer’s insurance (11,500 × 1.1875 = 13,656 a month; 13,656 ÷ 2,882 = 4.7).
3. **Time matters for the day, not the cost.** One hundred pieces must fit a working day: (480 − 20) ÷ 100 = 4.6 minutes a piece at most.

## 6. The first thirty days

| When | What | Done when |
|---|---|---|
| **This week** (to 31 December) | Take `docs/QUESTIONS_FOR_LAWYER.md` to an Egyptian lawyer and accountant: the first six questions must be answered before anyone outside your own home is photographed | Answers written into the issue |
| | Buy the kit. Catalogue your own two wardrobes, timed, as the first two visits. These pictures, and only these, are the samples you show | Minutes a piece known; a real album exists |
| | Sign the decision sheet (section 7) | It is an issue in GitHub, dated |
| **1 to 14 January** | Twelve conversations about the last real time (test 1). Ten strangers read the one screen (test 2) | Counts in the ledger |
| **15 to 31 January** | The offer goes by hand, one person at a time, to everyone you know in Degla and Sarayat who fits (test 3). One of you is at every visit. Each client is asked afterwards for one introduction, never at first contact | Deposits counted; five timed visits done (test 5) |
| **Before Ramaḍān** | Decide: go on, change one thing, or stop | A decision issue, with the counts |

After that, and only if test 3 passes: strangers through the Thursday market, the school parents and one Instagram page (test 4), and written proposals to partners (test 7).

## 7. The tests and their lines

Written before any result. All are decision rules chosen by the study behind this kit, worked with `tools/lines.py`; they are not findings. Count warm contacts apart from strangers.

| No. | Test | Go | Stop | Between |
|---|---|---|---|---|
| 1 | **Twelve conversations** with women who switched a wardrobe, moved or hired help with clothes in the last 90 days. First question: who would you let do this in your home? | 6 of 12 describe a recent, costly episode (25.5 to 74.5 percent) and 3 of 12 take a dated visit (8.5 to 54.0) | Fewer than 3 of 12 with an episode (a judgement) | Change the person, 12 fresh |
| 2 | **Ten strangers read the one screen** for five seconds, then in full | 7 of 10 say back what it is and who it is for (39.2 to 89.4) | 0 of 10 | Rewrite, 10 fresh |
| 3 | **The offer by hand** to about 100 named people, one link each, two weeks | 10 or more name a next step (5.4 to 17.7). For a shorter list run `tools/lines.py go N 5` | Under 5 (a judgement) | Change one thing |
| 4 | **Strangers pay a deposit:** 300 qualified visitors to the real page through one route | 12 or more of 300 (2.2 to 7.0 percent). The floor is what reaching one visitor costs ÷ 2,882; at a market it is the table fee ÷ (women who stop × 2,882) | 0 of 300 (under 1.6) | 1 to 11: change one thing, 300 fresh |
| 5 | **Five timed visits** | 4 of 5 clients accept the album with no rework (35.9 to 97.5) and the pace is at or under 4.6 minutes a piece | No stop: fix and repeat | |
| 6 | **Do they come back?** | 8 of the first 40 open the album in week 5 (10.3 to 35.1); 3 of the first 10 buy a second paid thing within 60 days (10.6 to 60.8) | 0 of 40 (under 7.5) | Ask why |
| 7 | **Partners:** ten written proposals to businesses that already serve these wardrobes (the two concierge firms in Degla and Sarayat, pick up laundries, the resale app, an organiser) | 2 of 10 agree in writing within 45 days (4.9 to 52.2) | 0 of 10 (under 26) | 1 of 10: change one thing |

## 8. How clients are found, in order

1. **People you know, then one introduction from each client.** This is how the two documented Cairo home services began (R4). A personal invitation converted about 10 percent a message against about 0.1 percent for automatic notices in one trial (study, 03 T3, grade A, one setting).
2. **Where Maadi’s women already gather:** the Thursday market on Road 250, the school parents’ bazaar, a mothers’ group where an admin says yes. Fees and rules were not found: ask.
3. **One Instagram page** of real albums, answered on WhatsApp. Judge it by bookings, not views.

Only message people who wrote first or agreed to hear from you: the data protection law bars marketing messages without prior consent (R5).

## 9. The no list

1. No app. An album on her phone is the product until test 6 passes. An app licence that fits exists (EGP 24,999.99 a year, ten clients) and waits.
2. No stylist yet. The ten outfit lookbook (*chosen*: EGP 2,000) is the second purchase in test 6, not part of day one.
3. No advertising, no creators, no bridal fairs, no clubs until one route converts.
4. No discounts, no countdowns, no waiting list. A real limit, one visit a day, may be stated because it is true.
5. No second district until Maadi works.
6. No client’s name, address, phone or picture in GitHub, ever. Counts only.
7. No picture of a person, a face or a room. Garments on a board, nothing else.
8. No client picture sent to any service abroad, the image model and Claude included, until the lawyer has answered. Until then: a steamer, a white backdrop, and the phone’s own background removal. Redrawing is tried on your own wardrobes first.
9. No hire before ten paid visits.
10. No logo or name project. The name can wait for the first ten clients’ words.

## 10. Rules that shape the design (described, not judged)

1. Written consent before any photograph is taken in a home; garments only.
2. A contract and a receipt in Arabic, the whole price shown.
3. A booking made by message can be withdrawn within 14 days; the deposit goes back the same way it came.
4. The visit is asked for by the client beforehand. Nothing is sold on the doorstep.
5. Whether a picture of a garment tied to a client is personal data, and whether sending it abroad needs the permit the law describes, are questions one and two for the lawyer.

The full list, ordered by what must be answered first, is `docs/QUESTIONS_FOR_LAWYER.md`.

## 11. What is not known

1. Whether anyone in Maadi will pay for this. That is the plan.
2. Whether women expect a woman to do the visit.
3. How many affluent households there are, and how large their wardrobes are.
4. Any Cairo organiser’s price; any table fee, group rule or creator’s real rate.
5. How social insurance applies to part time or hourly work; the VAT threshold.
6. How pstyled makes its digital wardrobe.
7. Whether the redrawn picture is true enough to the garment. Test 5 will show.

# The worked example, in one file

The first plan the pipeline produced, with its sourced variables and its tests, joined for a Claude that reads the kit by link.



---

<!-- file: examples/closet-concierge/README.md -->

## File: `examples/closet-concierge/README.md`

# Worked example: a closet concierge in Maadi, Cairo

1. This is the first run of the pipeline, on 22 December 2026, for a home service that photographs a wardrobe into an album on its owner’s phone. **Nothing in it has been tested**, so copy its method, never its numbers.
2. Numbers: `data/variables.json` marks each one found (with its source), derived (with its arithmetic), chosen (with its reason) or unknown (left empty, never guessed).
3. Price: `price` in the same file shows EGP 4,000 chosen from what a Cairo buyer can already compare, with the test that will check it.
4. Tests and limits: `PLAN.md` section 7 and `data/tests.json` write the go and stop counts before any result; `PLAN.md` section 9 is what a no list looks like.
5. Words and delivery: `docs/` holds the visit, the messages and the lawyer’s questions; other files these pages mention (`research/`, the consent draft, the playbooks) stay in the owner’s private repository.
6. After a go: `SCALE.md` is the scale plan, with twelve months in three cases and every move closed behind its gate.



---

<!-- file: examples/closet-concierge/PLAN.md -->

## File: `examples/closet-concierge/PLAN.md`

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



---

<!-- file: examples/closet-concierge/data/variables.json -->

## File: `examples/closet-concierge/data/variables.json`

```json
{
  "_about": "Every number the plan uses, in one place. kind: found (read in a source), derived (arithmetic on found numbers, shown), chosen (a decision made from found anchors, to be tested), unknown (searched, not found). mark is the research file's own mark. Change a value only with its source, and say so in the pull request.",
  "_read_on": "2026-12-22",
  "currency": {
    "egp_per_usd": {"value": 54.33, "unit": "EGP per USD", "kind": "found", "source": "research/cairo/R3_costs_and_prices.md 1.1 (Central Bank sell rate, 10 Dec 2026, as reported in the press)", "mark": "press report; the bank's own page refused reading"},
    "pound_fall_one_year_percent": {"value": 13.8, "kind": "found", "source": "R3 1.1"},
    "urban_inflation_percent_nov_2026": {"value": 14.3, "kind": "found", "source": "R3 1.2"}
  },
  "visit": {
    "minutes_per_item": {"value": 3, "kind": "found", "source": "research/cairo/R6_indyx_and_analogues.md 6(a): Indyx catalogues 100 items in five hours", "mark": "FULL (Indyx blog); a US figure, to be timed in Cairo"},
    "setup_minutes": {"value": 10, "kind": "found", "source": "R6 6(a)"},
    "recap_minutes": {"value": 10, "kind": "found", "source": "R6 6(a)"},
    "items_in_base_visit": {"value": 100, "kind": "found", "source": "R6 1.2: Indyx's unit; OpenCloset Dubai also prices 100 items"},
    "hours_on_site_100_items": {"value": 5.333, "kind": "derived", "arithmetic": "(100 x 3 + 10 + 10) / 60", "source": "R3 section 8"},
    "self_cataloguing_items_per_hour": {"value": 15, "kind": "found", "source": "R6 section 4: Indyx's co founder logged 15 items in her first hour (Stacker, 28 Oct 2026)", "mark": "FULL, secondary"},
    "average_wardrobe_items_cairo": {"value": null, "kind": "unknown", "source": "research/cairo/R2_buyers_and_areas.md: no study of wardrobe size in Egypt found. Foreign figures only: 118 (UK, WRAP 2022), 166 to 175 (Indyx users)"}
  },
  "wages_egp_per_hour": {
    "low": {"value": 33.65, "kind": "derived", "arithmetic": "7,000 / 208", "source": "R3 2.1 and 2.3: private sector minimum wage through 2026", "mark": "FULL"},
    "low_from_jan_2027": {"value": 40.87, "kind": "derived", "arithmetic": "8,500 / 208", "source": "R3 2.1", "mark": "FULL"},
    "middle": {"value": 55.29, "kind": "derived", "arithmetic": "11,500 / 208, the midpoint of one published Maadi personal assistant range of 8,000 to 15,000 a month", "source": "R3 2.3", "mark": "one job listing"},
    "high": {"value": 204.55, "kind": "found", "source": "R3 2.3: what Cairo households pay a freelance carer by the hour (Babysits average)", "mark": "platform average"},
    "employer_social_insurance_percent": {"value": 18.75, "kind": "found", "source": "research/cairo/R5_rules_egypt.md section 2: employer 18.75 percent, employee 11 percent of monthly gross salary, capped at EGP 16,700 a month (Social Insurance Law 148 of 2019, via Chambers 2026)", "mark": "FIRM; how it applies to part time or hourly workers was not found"}
  },
  "travel_egp": {
    "round_trip_within_maadi": {"value": 70.0, "kind": "derived", "arithmetic": "official taxi tariff 17 + 4.50 x (km - 1), doubled, for an assumed 5 km", "source": "R3 3.3", "mark": "the 5 km is an assumption of the researcher, not a found distance"},
    "round_trip_to_new_cairo": {"value": 237.4, "kind": "derived", "source": "R3 3.3"},
    "round_trip_to_sheikh_zayed": {"value": 385.0, "kind": "derived", "source": "R3 3.3"}
  },
  "image_model": {
    "egp_per_item_one_attempt": {"value": 1.87, "kind": "derived", "arithmetic": "USD 0.0336 a 1K image edit plus input, at 54.33 (187.1 per 100 items)", "source": "R3 6.3", "mark": "provider's public price page, read 22 Dec 2026"},
    "available_in_egypt": {"value": true, "kind": "found", "source": "R3 6.2: Google's and OpenAI's image APIs both list Egypt"},
    "attempts_planned": {"value": 3, "kind": "chosen", "source": "a cautious allowance; to be replaced by the count from the five timed visits"}
  },
  "equipment": {
    "kit_egp_per_visit_over_50_visits": {"value": 136.7, "kind": "derived", "source": "R3 8.3 and section 5 (Egyptian retailers' 2026 prices spread over 50 visits)", "mark": "scenario"}
  },
  "payment": {
    "instapay_fee_to_receive_percent": {"value": 0, "kind": "found", "source": "R3 section 7"},
    "paymob_fee": {"value": "2.75 percent plus EGP 3 (0.03135 P + 3.42 with tax, as R3 works it)", "kind": "found", "source": "R3 section 7 and 8.3"},
    "stripe_in_egypt": {"value": false, "kind": "found", "source": "R3 section 7"}
  },
  "cost_to_deliver_100_items_in_maadi_egp": {
    "low_wage": {"value": 436.6, "kind": "derived", "arithmetic": "33.65 x 5.333 + 70.0 + 187.1", "source": "R3 8.1"},
    "middle_wage": {"value": 552.0, "kind": "derived", "arithmetic": "55.29 x 5.333 + 70.0 + 187.1", "source": "R3 8.1"},
    "high_wage": {"value": 1348.0, "kind": "derived", "arithmetic": "204.55 x 5.333 + 70.0 + 187.1", "source": "R3 8.1"},
    "add_three_attempts": {"value": 374.2, "kind": "derived", "source": "R3 8.3"},
    "add_kit": {"value": 136.7, "kind": "derived", "source": "R3 8.3"},
    "not_included": "employer social insurance (18.75 percent of labour, added in the plan for an employed assistant), paid travel time, time spent building the album after the visit, phone and data, tax"
  },
  "price_anchors": {
    "pstyled_session_egp": {"value": [4000, 4500], "kind": "found", "source": "research/cairo/R1_local_competitors.md: one hour styling session, no home visit (pstyled.com/services, read 22 Dec 2026, page undated)", "mark": "FULL"},
    "pstyled_360_egp": {"value": 7500, "kind": "found", "source": "R1: 1.5 hour home session with wardrobe photos and a digital wardrobe, inside a styling bundle", "mark": "FULL"},
    "opencloset_dubai_100_items_aed": {"value": 900, "egp": 13217, "kind": "found", "source": "R6 section 2", "mark": "FULL, vendor page"},
    "opencloset_dubai_detox_aed": {"value": 750, "egp": 11014, "note": "3 hours, 50 photographed items", "kind": "found", "source": "R6 section 2"},
    "indyx_usd_100_items": {"value": 295, "egp": 16027, "kind": "found", "source": "R6 1.2 (Stacker, 28 Oct 2026)", "mark": "FULL, secondary"},
    "indyx_usd_per_extra_item": {"value": 2, "kind": "found", "source": "R6 1.2 (Indyx blog)", "mark": "FULL"},
    "indyx_lookbook_usd": {"value": 150, "note": "ten outfits; called its most popular offering", "kind": "found", "source": "R6 1.2"},
    "home_clean_incl_wardrobe_insides_egp": {"value": 1000, "kind": "found", "source": "R1 (Taskty)"},
    "freelance_nanny_egp_per_hour": {"value": 204.55, "kind": "found", "source": "R3 8.4"},
    "organiser_price_cairo": {"value": null, "kind": "unknown", "source": "R1: no Cairo organiser publishes a price"}
  },
  "price": {
    "visit_up_to_100_items_egp": {"value": 4000, "kind": "chosen", "reason": "the lower end of the one local price a Cairo buyer can compare (a pstyled session, 4,000 to 4,500); about half of pstyled's bundle that includes wardrobe photos (7,500); about a third of the Dubai rate (13,217) and a quarter of the US rate (16,027)", "test": "PLAN.md test 4: paid deposits"},
    "per_extra_item_egp": {"value": 25, "kind": "chosen", "reason": "Indyx's ratio of extra item to base item price, 2 / 2.95 = 0.68, applied to 40 a piece gives 27; rounded down to 25"},
    "deposit_egp": {"value": 500, "kind": "chosen", "reason": "about two and a half hours of a freelance carer at 204.55; refundable in full"},
    "lookbook_ten_outfits_egp": {"value": 2000, "kind": "chosen", "reason": "Indyx's ratio of lookbook to visit, 150 / 295 = 0.51, applied to 4,000 gives 2,034; rounded to 2,000. Not offered until test 6"}
  },
  "left_per_visit_egp": {
    "middle_wage_careful": {"value": 2881.8, "kind": "derived", "arithmetic": "4,000 - (552.0 + 55.3 employer insurance at 18.75 percent of 294.9 labour + 374.2 + 136.7), paid by InstaPay"},
    "high_wage_careful": {"value": 2141.1, "kind": "derived", "arithmetic": "4,000 - (1,348.0 + 374.2 + 136.7), paid by InstaPay"}
  },
  "maadi": {
    "population_2023": {"value": 95194, "kind": "found", "source": "research/cairo/R2_buyers_and_areas.md (CAPMAS estimate)"},
    "sarayat_units_population_2017": {"value": 51678, "kind": "found", "source": "R2"},
    "sarayat_units_households": {"value": 12800, "kind": "derived", "arithmetic": "51,678 / 4.03 national household size", "source": "R2", "mark": "the researcher's arithmetic; no source publishes it"},
    "rent_range_egp_per_month": {"value": [3000, 70000], "kind": "found", "source": "R2 (Marsad Umran index, Q3 2026)"},
    "affluent_households": {"value": null, "kind": "unknown", "source": "R2: no class share, card count or decile table could be read"}
  },
  "egypt": {
    "average_household_clothing_spend_egp_a_year": {"value": 3340, "kind": "found", "source": "R2 (ERF microdata, 2021/22)", "mark": "an old figure in a country with fast inflation"},
    "instagram_users": {"value": 24500000, "share_women_percent": 47, "kind": "found", "source": "research/cairo/R4_channels.md (NapoleonCat, Nov 2026)"},
    "small_business_tax_percent_of_turnover": {"value": [0.4, 1.5], "kind": "found", "source": "research/cairo/R5_rules_egypt.md (Law 6 of 2025, text read)"},
    "vat_threshold_egp": {"value": null, "kind": "unknown", "source": "R5: 500,000 or a reported cut to 250,000, not verified"}
  },
  "catalogue_app": {
    "getwardrobe_stylist_plan_egp_a_year": {"value": 24999.99, "clients_on_pro": 10, "kind": "found", "source": "R6 section 3 and 6(c): Egypt App Store; terms updated 9 Oct 2025", "mark": "FULL"},
    "indyx_agency_use": {"value": "needs written permission", "kind": "found", "source": "R6 1.6"}
  },
  "sums": {
    "unit": "one visit of 100 pieces in Maadi, the careful middle case",
    "currency": "EGP",
    "price": "price.visit_up_to_100_items_egp",
    "lines": [
      {"label": "Labour, with the employer's social insurance", "kind": "derived", "source": "R3 2.3 and section 8 (wage and hours); R5 section 2 (18.75 percent)", "quantity": "visit.hours_on_site_100_items", "rate": "wages_egp_per_hour.middle", "plus_percent": "wages_egp_per_hour.employer_social_insurance_percent"},
      {"label": "Taxi, round trip within Maadi", "kind": "derived", "source": "R3 3.3", "amount": "travel_egp.round_trip_within_maadi"},
      {"label": "Redrawing, three attempts a piece", "kind": "derived", "source": "R3 6.3 (price of one attempt); the three attempts are chosen", "quantity": ["visit.items_in_base_visit", "image_model.attempts_planned"], "rate": "image_model.egp_per_item_one_attempt"},
      {"label": "Kit, spread over 50 visits", "kind": "derived", "source": "R3 8.3 and section 5", "amount": "equipment.kit_egp_per_visit_over_50_visits"}
    ]
  }
}

```


---

<!-- file: examples/closet-concierge/data/tests.json -->

## File: `examples/closet-concierge/data/tests.json`

```json
{
  "about": "The seven tests from PLAN.md section 7, with their lines exactly as written there. Every go and stop count is a decision rule chosen by the study (adjusted Wald interval, rule of three; TEST_PROTOCOL.md), written before any result; none is a finding. A test with two parts has one line per part. In data/ledger.csv the test column holds the line id (for example 1a). floor_percent is null where the study wrote a count rather than a floor; the count is then the line. stop null means the test has no stop line.",
  "tests": [
    {
      "order": 1,
      "name": "Interviews about the last real time",
      "who": "12 women who switched a wardrobe, moved or hired help with clothes in the last 90 days. First question: who would you let do this in your home?",
      "between": "Change the buyer, 12 fresh",
      "lines": [
        {
          "id": "1a",
          "action": "describes a recent, costly episode",
          "n_planned": 12,
          "go": 6,
          "stop": 2,
          "floor_percent": null,
          "arithmetic": "8 / 16 = 0.50; half width 0.245; 25.5 to 74.5 percent",
          "stop_note": "fewer than 3 of 12 with an episode: a judgement, not proof"
        },
        {
          "id": "1b",
          "action": "takes a commitment such as a dated visit",
          "n_planned": 12,
          "go": 3,
          "stop": null,
          "floor_percent": null,
          "arithmetic": "5 / 16 = 0.3125; half width 0.227; 8.5 to 54.0 percent",
          "stop_note": "no stop of its own; 6 or more episodes with under 3 committing reads neither"
        }
      ]
    },
    {
      "order": 2,
      "name": "Message check",
      "who": "10 strangers read the one screen",
      "between": "Rewrite, 10 fresh",
      "lines": [
        {
          "id": "2",
          "action": "says back what it is and who it is for",
          "n_planned": 10,
          "go": 7,
          "stop": 0,
          "floor_percent": null,
          "arithmetic": "9 / 14 = 0.643; half width 0.251; 39.2 to 89.4 percent"
        }
      ]
    },
    {
      "order": 3,
      "name": "Hand carried offer",
      "who": "about 100 named contacts who fit, one link each, one to two weeks",
      "between": "5 to 9: change one thing",
      "lines": [
        {
          "id": "3",
          "action": "replies naming a next step",
          "n_planned": 100,
          "go": 10,
          "stop": 4,
          "floor_percent": null,
          "arithmetic": "12 / 104 = 0.115; half width 0.061; 5.4 to 17.7 percent",
          "stop_note": "under 5: a judgement, the offer or the list is wrong"
        }
      ]
    },
    {
      "order": 4,
      "name": "Paid offer to strangers",
      "who": "300 qualified visitors through one partner or route, to the real page",
      "between": "1 to 11: change one thing, 300 fresh",
      "lines": [
        {
          "id": "4",
          "action": "pays the refundable deposit for a dated visit",
          "n_planned": 300,
          "go": 12,
          "stop": 0,
          "floor_percent": 2,
          "arithmetic": "14 / 304 = 0.046; half width 0.024; 2.2 to 7.0 percent",
          "stop_note": "0 of 300: upper bound 1.6 percent",
          "floor_note": "the floor is what reaching one visitor costs / 2,882 left a visit (PLAN.md section 5); at a market it is the table fee / (women who stop x 2,882). The 2 percent line is used until a real cost is known"
        }
      ]
    },
    {
      "order": 5,
      "name": "Five timed visits",
      "who": "five visits, each timed (the first two are the owners own wardrobes)",
      "between": "No stop: fix and repeat",
      "lines": [
        {
          "id": "5",
          "action": "client accepts the album with no rework",
          "n_planned": 5,
          "go": 4,
          "stop": null,
          "floor_percent": null,
          "arithmetic": "6 / 9 = 0.667; half width 0.308; 35.9 to 97.5 percent",
          "also_required": "the pace is at or under 4.6 minutes a piece, so that 100 pieces fit one working day: (480 - 20) / 100 (a threshold from the sums, not an interval)"
        }
      ]
    },
    {
      "order": 6,
      "name": "Do they come back?",
      "who": "the first 40 clients",
      "between": "1 to 7: ask why, change one thing",
      "lines": [
        {
          "id": "6a",
          "action": "opens the album in week 5",
          "n_planned": 40,
          "go": 8,
          "stop": 0,
          "floor_percent": null,
          "arithmetic": "10 / 44 = 0.227; half width 0.124; 10.3 to 35.1 percent",
          "stop_note": "0 of 40: rule of three, under 7.5 percent"
        },
        {
          "id": "6b",
          "action": "of the first 10, buys a second paid thing within 60 days",
          "n_planned": 10,
          "go": 3,
          "stop": null,
          "floor_percent": null,
          "arithmetic": "5 / 14 = 0.357; half width 0.251; 10.6 to 60.8 percent"
        }
      ]
    },
    {
      "order": 7,
      "name": "Partners",
      "who": "ten written proposals to businesses that already serve these wardrobes (the two concierge firms in Degla and Sarayat, pick up laundries, the resale app, an organiser)",
      "between": "1 of 10: change one thing, 10 fresh",
      "lines": [
        {
          "id": "7",
          "action": "agrees in writing within 45 days",
          "n_planned": 10,
          "go": 2,
          "stop": 0,
          "floor_percent": null,
          "arithmetic": "4 / 14 = 0.286; half width 0.237; 4.9 to 52.2 percent",
          "stop_note": "0 of 10: rule of three under 30 percent; exact bound 25.9"
        }
      ]
    }
  ]
}
```

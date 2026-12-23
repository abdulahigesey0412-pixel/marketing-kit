# How one unit is delivered

*Copy to `docs/DELIVERY.md`. Fill the slots in curly brackets. Rows that begin “Example” come from the closet concierge (`examples/closet-concierge/docs/VISIT.md`) and are replaced or deleted.*

**One unit is:** {ONE VISIT OF UP TO N ITEMS / ONE CAKE / ONE LESSON / ONE CUSTOMER’S FIRST MONTH / ONE PROJECT}, as defined in `research/R3_costs.md`.
**Planned time:** {MINUTES}, from `data/variables.json`, {VARIABLE NAME}. **The most a working day allows one unit:** ({WORKING MINUTES IN THE DAY} − {FIXED MINUTES A DAY}) ÷ {UNITS A DAY} = {MINUTES A UNIT}.

*Fixed minutes a day are spent once however many units are sold: driving there, setting up, clearing away. If one unit fills the day, units a day is 1. If a unit is divided into pieces, divide again by the pieces.*

> **Example, a repair day of eight bikes, replace:** (480 − 60) ÷ 8 = 52.5 minutes a bike.
> **Example, closet concierge, replace:** one visit fills the day, so (480 − 20) ÷ 1 = 460 minutes a visit; with 100 pieces, 460 ÷ 100 = 4.6 minutes a piece.

## The delivery promise

*The four rules are practice, from one brand audit (grade E: one case). The knowledge base holds no study of delivery dates; what it holds on failures and repairs is cited below.*

**Promised:** {DAYS} days from the sale, `delivery_promise.promised_days` in `data/variables.json`. **The cap:** {N} units {A WEEK / A RUN}, `delivery_promise.cap`. Both are *chosen* until the timed deliveries have checked them.

1. **Say the date at the moment of sale.** A day in the calendar, in the offer and in the confirmation (`docs/WORDS.md`, messages 1 and 3), not “soon” and not “two to three weeks”.
2. **Sell only what can be delivered by that date.** When the cap is reached, stop taking orders or give the next date. The cap is a true limit, so it may be said, with its reason.
3. **Send word before the date if it will slip, never after.** The message gives the new date and lets the customer choose: wait, or have the money back (`docs/WORDS.md`, message 4).
4. **Record what each late delivery cost to repair.** Refunds, apology vouchers, sending again, and the minutes.

| Late delivery | Days late | Told before the date? | Refund | Voucher or gift | Sent or made again | Minutes | Cost in all |
|---|---|---|---|---|---|---|---|
| {NUMBER, NEVER A NAME} | | {YES / NO} | | | | | |

**Late:** {X} of {N} deliveries. **Repairs in all:** {SUM}. **For each unit sold:** {SUM} ÷ {N} = {EACH}. *If this is more than nothing, it is a cost of the unit: show it beside what one sale leaves.*

**What the evidence says about repair.** A fair fix, an apology and a fast process are what a complaint needs, and paying far beyond the loss adds little (36 T1, B and A). Letting the customer choose the remedy helps (36 T9, A). Repair does not erase the failure, and the idea that a well mended failure makes a more loyal customer is false beyond satisfaction (`knowledge/MYTHS.md`, 12.6; B). At one ride firm, repeated apologies after repeated failures did worse (20 T5, B). So an apology voucher is not a plan: prevent the second late delivery, above all for a new customer (36 T2, B).

## How each step is marked

Every step carries one mark:

* **Found:** the step is in a source, named beside it (file and section).
* **Chosen:** a decision made for this plan. It has not been tried. The first timed deliveries exist to check it.

A step with no source is chosen. Do not mark it found because it seems usual.

**Limits that hold at every step** (from the no list and the rules in `PLAN.md`): {LIMIT 1}; {LIMIT 2}; no customer detail in the repository, in an issue or in a prompt.

## Which parts apply

| Part | Service in person | Product | App | Consultancy |
|---|---|---|---|---|
| 1. Before | Booking and preparation | Order and making | Sign up | Agreement and papers |
| 2. First minutes | Arrival | Collection or opening the parcel | First screen to first result | First meeting |
| 3. The work | On site | Making and packing (this comes before part 2) | What the customer does in week one | The project |
| 4. Handover and check | Together, on site | Customer checks the order | The result is seen and saved | Work presented and accepted |
| 5. Leaving | Leave the place as found | Packaging and returns | Closing or exporting the account | Files returned |

---

## 1. Before

| Step | What happens | Minutes | Mark and source |
|---|---|---|---|
| 1.1 | The customer writes or orders first | {MIN} | {FOUND or CHOSEN, SOURCE} |
| 1.2 | Reply with the one screen offer (`docs/WORDS.md`, message 2) | {MIN} | {MARK} |
| 1.2a | Check the cap, then name the delivery date before any money is taken | {MIN} | {MARK} |
| 1.3 | Take {THE DEPOSIT OR PAYMENT} by {METHOD} | {MIN} | {MARK} |
| 1.4 | Send the confirmation and, where it applies, the consent page (message 3; `docs/CONSENT.md`) | {MIN} | {MARK} |
| 1.5 | Agree the size of the job before the day, and what happens if it is larger | {MIN} | {MARK} |
| 1.6 | The day before: the note (message 4). Check the kit or materials list | {MIN} | {MARK} |
| *Example* | *Ask her to set aside what she wants captured and say ahead if it is over 100 pieces* | | *Found: Indyx, “What to expect” (R6, 6(a), step 2)* |

## 2. The first minutes with the customer

| Minute | What happens | Mark and source |
|---|---|---|
| 0 to {N} | Greet. Say what will happen, in order, and how long it takes | {MARK} |
| {N} to {N} | Agree the consent page, where it applies, before anything is touched, opened or recorded | {MARK} |
| {N} to {N} | The customer shows or says what matters most. Repeat it back | {MARK} |
| {N} to {N} | Set up. Say what the customer can now go and do | {MARK} |
| *Example: 0 to 10* | *Read and sign the consent page, agree the order of the wardrobes, set up the board and light* | *Ten minutes found (R6, 6(a), step 4); the order of the minutes chosen* |

## 3. The work

For each {PIECE / BATCH / LESSON SECTION / STAGE}, in this order:

| Step | What happens | Minutes | Mark and source |
|---|---|---|---|
| 3.1 | {STEP} | {MIN} | {MARK} |
| 3.2 | {STEP} | {MIN} | {MARK} |
| 3.3 | {STEP} | {MIN} | {MARK} |
| 3.4 | Check this piece or batch before starting the next | {MIN} | {MARK} |
| *Example* | *Take one piece, steam it, lay it flat on the board, one photograph, four fields, put it back where it came from* | *3 a piece* | *The pace and the one photograph found (Indyx, a US figure; R6, 6(a), steps 5 and 6); steaming chosen* |

**Stop and ask the customer** if any of these turns up: {THING OUTSIDE WHAT WAS AGREED}; {ANYTHING PRIVATE, FRAGILE, UNSAFE OR BELONGING TO A CHILD}; {A SIGN THE JOB WILL TAKE LONGER OR COST MORE}. No extra cost is added without a yes first.

## 4. The handover and check

| Minute | What happens | Mark and source |
|---|---|---|
| 0 to {N} | Show the finished thing. Count or check it together against what was agreed | {MARK} |
| {N} to {N} | Ask: “Is anything not right?” Put it right now, or name the day it will be | {MARK} |
| {N} to {N} | Do the deletions promised, in front of the customer where possible (table below) | {MARK} |
| {N} to {N} | Take the rest of the price. Give the receipt | {MARK} |
| *Example: 10 minutes* | *Open the album on her phone, count the pieces, she checks each is back in its place, delete the pictures from our phone in front of her* | *Ten minutes and the check found (R6, 1.6 and 6(a), step 9); the deletion chosen* |

## 5. Leaving

| Step | What happens | Mark and source |
|---|---|---|
| 5.1 | Leave the place, the account or the files as they were found | {MARK} |
| 5.2 | Check once more that nothing of the customer’s has come away with you | {MARK} |
| 5.3 | Say what happens next, and how to reach you | {MARK} |

### What is kept and what is deleted

This table must match `docs/CONSENT.md` word for word in meaning. If the two differ, stop and correct one.

| Thing | Kept or deleted | Where | Until when | Why |
|---|---|---|---|---|
| Name, contact and address | {KEPT / DELETED} | {PLACE, NEVER THE REPOSITORY} | {DATE OR EVENT} | {REASON} |
| Payment record and receipt | {KEPT} | {PLACE} | {ASK THE ACCOUNTANT} | {REASON} |
| Signed consent page | {KEPT} | {PLACE} | {ASK THE LAWYER} | {REASON} |
| Pictures, files or data of the customer’s | {KEPT / DELETED} | {PLACE} | {DATE OR EVENT} | {REASON} |
| *Example: pictures of her garments* | *Deleted from our phone* | *She has the album* | *Before we leave her home* | *“We keep nothing” is in the offer* |

## 6. Afterwards

| When | What happens | Mark and source |
|---|---|---|
| The same day | Fill the timing sheet. Record counts only, with no customer detail | {MARK} |
| The next day, or after the first real result | The thank you with **one** introduction asked (message 5). Once, no reward, never at first contact | Found: asking people to share at the first offer cut their own buying from 9.05 to 7.22 percent (`knowledge/KNOWLEDGE.md`, 21 T5, A). The day is chosen |
| {DAYS} later | The honest review ask, the same to every customer (message 6) | Found: ask everyone, never rewarded or filtered (45 T2, A). The day is chosen |
| {WEEK 5, OR ONE NORMAL BUYING INTERVAL, WHICHEVER IS LONGER} | Ask whether they still use it or would buy again (the return test in `data/tests.json`) | {MARK} |

---

## The kit or materials

**Only prices found in `research/R3_costs.md`.** An item it did not price goes under “Not priced”, with no guess beside it.

| Item | Bought once or used up each time | Price | Cheaper option found | Source section and mark |
|---|---|---|---|---|
| {ITEM} | {ONCE / EACH TIME} | {PRICE} | {PRICE, OR “none found”} | {R3 SECTION, MARK} |
| *Example: clothes rail* | *Once* | *EGP 999* | *EGP 849* | *R3, section 5, FULL* |
| **Total bought once** | | {SUM} | | |
| **Total used up each time** | | {SUM} | | |

Bought once, spread over {N} units: {TOTAL} ÷ {N} = {EACH}. This figure must match `data/variables.json`.

**Not priced:** {ITEMS}. Buy nothing that is not on this list for the first two deliveries.

---

## Timing sheet

One copy for each delivery. Times and counts only, no name.

| Part | Planned minutes | Started | Ended | Actual minutes |
|---|---|---|---|---|
| Before (making, travel, preparing) | {MIN} | | | |
| First minutes | {MIN} | | | |
| Work, first quarter | {MIN} | | | |
| Work, second quarter | {MIN} | | | |
| Work, third quarter | {MIN} | | | |
| Work, last quarter | {MIN} | | | |
| Handover and check | {MIN} | | | |
| Leaving and travel back | {MIN} | | | |
| **Total** | **{SUM}** | | | |

| Count | Number |
|---|---|
| Pieces or units done | |
| Pieces or units done again | |
| Minutes for the whole unit, and for each piece if it is divided | |
| Units done that day, and fixed minutes spent once that day | |
| At or under {THE MOST A WORKING DAY ALLOWS}? | yes / no |
| Accepted with no rework? | yes / no |
| Delivered on or before the promised date? | yes / no |
| If late: told before the date, and what the repair cost | |
| Materials used that were not on the list | |
| The step that went wrong | |

After five deliveries, replace the planned minutes in `data/variables.json` with the counted ones, and run the sums again.

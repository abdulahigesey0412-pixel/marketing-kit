---
name: scale-plan
description: Writes SCALE.md, the plan for what a business does after its first tests pass, in seven parts (channels, price and packages, keeping customers, referral and partners, measuring, budget and people, the gates), each move with its gate and evidence grade. Use for step 8 of PIPELINE.md, or when someone asks how to grow, what comes after the first customers, when to add a channel or hire, or for a twelve month marketing budget.
---

# Scale plan

**Reads:** `templates/SCALE.template.md`, `work/01_decision_sheet.md` (the limit, if given), `PLAN.md`, `data/variables.json`, `data/tests.json`, the ledger if there is one, `knowledge/HANDBOOK.md` steps 3 to 10, `knowledge/worksheets/` 03, 04 and 07 to 10, `knowledge/TEST_PROTOCOL.md`.
**Writes:** `SCALE.md`.

## Steps

1. Say where the business stands: which tests have passed, with their counts. If none has run, write at the top that every move waits.
2. Fill the seven parts:

| Part | It must hold |
|---|---|
| Channels | The route that passed, worked alone until it stops paying; then the next two, each with the count that admits it |
| Price and packages | The first offer, the second purchase, what a year of one customer could bring; each marked measured or chosen |
| Keeping customers | What brings them back, the return check in week 5, or within one normal buying interval, whichever is longer, and a second at month 3 or after the next interval, the win back note, a group left alone for comparison |
| Referral and partners | One introduction asked after delivery; partners paid only for sales they add, shown with a group held back |
| Measuring | One count for each stage, read weekly with its range; no channel credited without a holdout |
| Budget and people | Twelve months in three cases from the sums; the first hire only after the count that pays for it; who does what |
| The gates | For each move: the test that admits it, its go and stop counts, its grade |

3. Give every move its evidence grade and citation from `knowledge/`. A move with no evidence is marked D or E and gets the cheapest test.
4. Get every go and stop count from `tools/lines.py` and paste the arithmetic. Where too few people exist to show a difference, say so and name what will be watched instead.
5. Work the budget from `data/variables.json`, with `tools/sums.py` for what one sale leaves. Show the arithmetic for the low, middle and high cases, and name each assumption as chosen.
6. Finish with the first gate in one sentence: this count, by this date, admits this move. The hand back (step 9) quotes it.

## Never

Spend, or advise spending, before a gate passes. Present a case as a forecast. Fill an empty cost with a guess: write unknown.

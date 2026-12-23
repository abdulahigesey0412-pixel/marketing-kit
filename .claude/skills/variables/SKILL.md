---
name: variables
description: Builds and changes data/variables.json, the one file that holds every number a marketing plan uses, each marked found, derived, chosen or unknown with its source and date. Use for step 3 of PIPELINE.md, when a price, wage, rate, fee, cost or count has changed, when someone says "update the exchange rate", "refresh the variables" or "what if the price were", and for the monthly refresh.
---

# Variables

**Reads:** `templates/variables.template.json`, `research/R1` to `R6`.
**Writes:** `data/variables.json`; for a change, also the figures it moves in `PLAN.md`, `SCALE.md` and `docs/`.

## Build the file

1. Copy `templates/variables.template.json` to `data/variables.json` and keep its shape.
2. Enter every number the plan will use: value, unit, kind, source, mark and the date read.
   * **found:** read in a source, with its address.
   * **derived:** arithmetic on found numbers, shown.
   * **chosen:** a decision, to be tested. It names the found anchors it came from, or is marked an allowance: a figure with no found anchor, to be measured in the first deliveries. An allowance is never called found.
   * **unknown:** searched and not found, or not searched yet. The value is `null`, never a guess.
3. Fill the `sums` section, one line for each cost of one unit (the top of `tools/sums.py` shows the shape). Keep each `formula` the template gives, and set `units_per_day` even when it is 1. Run `python3 tools/sums.py --from data/variables.json`.
4. Show sales tax as a line in the sums, or write beside the result: SALES TAX NOT COUNTED (the tool’s own warning begins NOT COUNTED). When the tax is inside the price, its share is rate ÷ (100 + rate).
5. If the tool refuses, it names the number that is missing. Research it or ask the person. Never invent it to make the sum run.

## Change one number

1. Read the entry as it stands: value, kind, source, mark.
2. Open the source today. If it cannot be read, stop: the number does not change. A *chosen* number changes only on the person’s word, with its reason written.
3. Search `PLAN.md`, `SCALE.md`, `docs/`, `data/tests.json` and the derived entries for everything that uses it. List each place with the old figure and the new.
4. Change the value, source, mark and date. Rerun `tools/sums.py`. Correct each figure on the list.
5. If the change would move the line of a test already running, say so and leave that line alone.

For a “what if”, run `python3 tools/sums.py --set PATH=VALUE` with the entry’s path. The file does not change. An entry with a `formula` is worked out again from its inputs, so setting an input (`unit_of_delivery.units_per_day=3`) moves the hours, the travel and what is left. Never set the derived entry as well. If nothing in the sums reads the path, the tool refuses and names what they do read: set one of those. A derived entry with arithmetic and no `formula` does not move by itself: give it a formula first.

## Never

Do the sum in your head. Overwrite a sourced number with an estimate. Leave a number in the plan that is not in the file.

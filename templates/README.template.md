# [The business], [the place]

*Copy this file to the top of the new business’s folder as `README.md`. Fill the square brackets and delete the lines in italics.*

**[The sentence from `PLAN.md` section 1.]**

This folder is the whole kit for testing that idea in [the place]: the plan, the evidence behind every number, the tests with their lines written first, the calculators that read the results, and the instructions that let Claude run the back office. It was built on [date]. Nothing in it has been tested yet.

## Start here

*Delete any row whose file was not made.*

| You want | Open |
|---|---|
| The plan, on one page | [`PLAN.md`](PLAN.md) |
| What happens after a test says go | [`SCALE.md`](SCALE.md) |
| The plan as a page to read on a phone | [the link or the file] |
| The idea, who pays and who must say yes | [`work/01_decision_sheet.md`](work/01_decision_sheet.md) |
| Where a number comes from | [`data/variables.json`](data/variables.json), then the file it names in [`research/`](research/) |
| How one unit is delivered, step by step | [`docs/DELIVERY.md`](docs/DELIVERY.md) |
| What to ask the lawyer and the accountant first | [`docs/QUESTIONS.md`](docs/QUESTIONS.md) |
| The words to use with customers | [`docs/WORDS.md`](docs/WORDS.md) |
| The tests and their go and stop counts | [`data/tests.json`](data/tests.json) |
| To read a count against its line | [`tools/`](tools/): `lines.py`, `sums.py`, `ledger.py` |
| The marketing knowledge the plan rests on | [`knowledge/README.md`](knowledge/README.md) |

## If you are another Claude user

1. Open this folder with Claude Code, or upload `PLAN.md` and the `knowledge/` folder to a Claude project.
2. Say: **“Read CLAUDE.md and PLAN.md, then tell me what to do this week.”**
3. To run it in another area, keep the method and replace the numbers: say **“Rebuild data/variables.json for [your area]”**. Every number must come from a source you can open.

## The three rules

1. **Counts, not opinions.** Every test has its go and stop counts written before it runs. `tools/lines.py` does the arithmetic.
2. **Every number has a source or says that it is a choice.** A number is found, derived, chosen or unknown. A chosen number names its anchors, or is marked as an allowance: a figure with no found anchor, to be measured in the first deliveries. It is never called found. A number changes only with the place it was read; if the folder is on GitHub, through a pull request that names it.
3. **No customer’s name, address, phone or picture ever enters this folder.** Counts only.

## What is in each folder

| Folder | What it holds |
|---|---|
| `work/` | What Claude could do here, and the decision sheet: who pays, who must say yes, and the three riskiest beliefs |
| `research/` | The evidence: six studies of [the place] (rivals, buyers, costs, routes, rules, and the best anywhere) |
| `data/` | The variables, the tests and their lines, the ledger of counts |
| `tools/` | Three small calculators |
| `docs/` | The delivery, the questions, the words |
| `knowledge/` | A general, checked marketing knowledge base (45 categories of marketing) |
| `.claude/skills/` | What Claude can be asked to do by name |
| `.github/` | The forms for test cards, notes and weekly counts, and the workflows |

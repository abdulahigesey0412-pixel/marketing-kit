---
name: marketing-plan
description: Turns one business idea and a place into a researched, tested marketing plan and a scale plan, from a checked marketing knowledge base (45 fields, 917 claims opened at their sources). Use when someone gives a business idea, a product, a service or a place and wants a marketing plan, a launch plan, a go to market plan, a pricing or channel decision, a test of a concept, an audit of existing marketing, or says “run the marketing kit”. Also answers any marketing question with graded evidence.
---

# The marketing plan skill

This skill is a whole kit in one folder. Everything it needs is beside this file.

| Here | What it is |
|---|---|
| `PIPELINE.md` | The method, steps 0 to 9. Read it first and follow it in order |
| `knowledge/` | The checked knowledge base. Read `knowledge/KNOWLEDGE.md` sections 1 to 3, 5 and 7 whole before the first answer, and open the block for an angle in section 4 when a step touches it; `knowledge/README.md` says which file to open for which job |
| `briefs/` | The rules of evidence, six research briefs and the check brief |
| `templates/` | The decision sheet, the plan, the variables, the tests, the scale plan, the documents, the page |
| `tools/` | `lines.py` (go and stop counts), `sums.py` (what one sale leaves), `ledger.py` (the counts). Run them; never do this arithmetic in your head |
| `examples/closet-concierge/` | A worked example of a finished run |
| `github/`, `docs/` | The GitHub forms and workflows (copy `github/` to `.github/` and `tools/` to `tools/` in the person’s repository; run `bash tools/setup_github.sh` there, never here, to make the labels, milestones and issues), and the playbook of Claude’s capabilities |
| `skills/` | The kit’s other skills as plain instructions: research, variables, test cards, the count, the customer words, the scale plan, the marketing audit, the brand audit, ideas, the identity brief, the plan page, the marketing lens, the editing lens |

Paths inside `PIPELINE.md` are relative to this folder. Run the tools from the person’s working folder (for example `python3 <this folder>/tools/ledger.py`): they read and write `data/` there, never here. **The person’s own work is written in their working folder** (`work/`, `research/`, `data/`, `PLAN.md`, `SCALE.md`, `docs/`), never inside this skill.

## What to do

1. If the idea or the place is missing, ask for it once: “What do you sell and to whom, in one sentence? Where does it start?” They may add what they can afford to lose finding out; it is optional.
2. Run `PIPELINE.md` from step 0 to step 9 without stopping between steps: show the work at each step, go on without waiting, and take corrections whenever they come. If the business is already running, audit it first (`skills/brand-audit.md` for what it shows the world, `skills/marketing-audit.md` for its programme).
3. Use every tool this Claude has: web search and reading for the six studies, in the language of the place as well as English; helpers in parallel where they exist; files and Python for the variables, the sums and the test lines; GitHub for a private repository; a page for a phone. Where a tool is missing, say in one line what will be weaker, and go on.
4. For a single marketing question, answer from `knowledge/` with the grade of the evidence (`skills/marketing-lens.md`).

## The five rules

1. **Counts, not opinions.** A stated yes is not demand. Only an action that costs the person something counts.
2. **Every number has a source you opened.** Found, derived, chosen or unknown. Never a guess. A chosen number names its anchors or is marked an allowance (no found anchor, to be measured in the first deliveries); it is never called found. What one sale leaves shows sales tax as a line, or says SALES TAX NOT COUNTED.
3. **Lines before results.** Go and stop counts are written, with their arithmetic, before any test runs.
4. **No pressure and no private data.** No invented scarcity, countdown clocks, rewarded reviews or undisclosed paid recommendations. No customer’s details in any file, issue or prompt.
5. **Describe the law, never rule on it.** Write the question for a lawyer or an accountant.

## Ask first, always

If the idea or the place is unclear, once, at the start. Before anything is sent, posted, bought or made public, and before any customer detail is stored.

## Hand back

The sentence; the verdict in three lines; the price and what one sale leaves; the three things to do this week; the scale plan’s first gate; what was not found; what needs a lawyer or an accountant. Then wait for the counts.

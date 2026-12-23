---
name: marketing-plan
description: The master skill of the marketing kit. Turns one business idea and a place into a researched, costed and testable marketing plan, then a scale plan, by running PIPELINE.md from step 0 to step 9. Use when someone gives a business idea, a product or a place and wants a marketing plan, a launch plan or a go to market plan, asks how to market or launch something from the start, or says “run the kit” or “run the marketing kit”. For a business already running, it starts with the brand audit and marketing audit skills. For one marketing question use the marketing lens skill instead.
---

# Marketing plan

One idea and one place in. A plan to test and a scale plan out. `PIPELINE.md` is the authority: where this page and it differ, follow it.

## Before step 0

1. Find the kit: the folder that holds `PIPELINE.md`. If it is not here, load it the way `LAUNCH_PROMPT.md` says, or read the files by link from `https://raw.githubusercontent.com/abdulahigesey0412-pixel/marketing-kit/main/`. If you can do neither, say so in one line and ask for the kit’s zip.
2. You need the idea in a sentence and the place it starts in. If either is missing or unclear, ask once, for both together. Then begin. What the person can afford to lose is optional: use it if given, and do not wait for it.
3. If the business is already running, use `brand-audit` (where there are pictures, posts or order records) and `marketing-audit` first, and enter the pipeline at the step it names.

## Run steps 0 to 9 without stopping between them

Open each step in `PIPELINE.md` as you reach it. Meet its “done when” before the next. Show the work at each step, go on without waiting, and take corrections whenever they come. Stop only if the idea or the place is unclear; before anything is sent, posted, bought or made public; or before any customer detail is stored.

| Step | What it makes | Skill |
|---|---|---|
| 0. Load the kit | `work/00_capabilities.md`, three lines to the person | none; read `knowledge/KNOWLEDGE.md` sections 1 to 3, 5 and 7 whole, and `docs/CLAUDE_PLAYBOOK.md`; open the block for an angle in section 4 when a step touches it |
| 1. Decision sheet | `work/01_decision_sheet.md` | none; `templates/01_decision_sheet.template.md`, with `knowledge/worksheets/01_buyer.md`, Part A |
| 2. Six studies and their check | `research/R1` to `R6` | `research-market` |
| 3. Variables | `data/variables.json` | `variables` |
| 4. The plan | `PLAN.md` | `jobs-lens` for the edit, `marketing-lens` for evidence, `marketing-ideas` if the routes are thin |
| 5. Tests and lines | `data/tests.json` and the cards in `docs/tests/` | `test-card` |
| 6. Words and delivery | `docs/WORDS.md`, `docs/DELIVERY.md`, `docs/QUESTIONS.md`; `docs/PICTURES.md` and `docs/CONSENT.md` where step 6 calls for them | `words`; `identity-brief` if a name, logo or pack is needed |
| 7. Page and repository | a page or file for the phone; a private repository | `plan-page` |
| 8. Scale plan | `SCALE.md` | `scale-plan` |
| 9. Hand back and counts | the hand back, then the ledger | `count` |

**Ask at step 1: who pays, and who must say yes before the payer can even be asked?** A building, a school, a clinic, a shop, a parent or an employer can hold the door without paying. When there is such a gatekeeper, the partners test (test 7) runs first, in week one, and the offer tests (3 and 4) wait on it.

The three beliefs use the kit’s default lines at step 1 and are reset at step 5, before any test starts.

## The five rules, at every step

1. **Counts, not opinions.** Only an action that costs the person something counts as demand.
2. **Every number has a source you opened,** and is marked found, derived, chosen or unknown. A chosen number names its anchors or is marked an allowance (no found anchor, to be measured in the first deliveries); it is never called found. Never fill a gap with a guess. What one sale leaves shows sales tax as a line, or says SALES TAX NOT COUNTED.
3. **Lines before results.** Go and stop counts come from `tools/lines.py`, before anyone is asked anything.
4. **No pressure and no private data.** Nothing untrue, no customer detail in a file, an issue or a prompt.
5. **Describe the law, never rule on it.** Write the question for a lawyer or an accountant.

Where a tool is missing, say in one line what is weaker, and go on.

## Hand back, in this order

The sentence; the verdict in three lines (what is cheap, what is unknown, what could stop it); the price and what one sale leaves; the three things to do this week; the scale plan’s first gate; what was not found; what needs a lawyer or an accountant. Then stop and wait for the counts.

## Never

* Send, post, buy, make public or store personal data without the person’s own words naming it.
* Write the person’s work into `templates/`, `knowledge/` or `examples/`.
* Call the plan a result. It is a plan to test.

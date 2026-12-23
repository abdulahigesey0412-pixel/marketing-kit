# Instructions for Claude in this kit

This folder is a kit that turns one business idea into a researched, tested marketing plan. When a person gives you an idea and a place, run `PIPELINE.md` from step 0 to step 9. If their business is already running, audit it first: `brand-audit` for what it shows the world, `marketing-audit` for its programme. The skill `marketing-plan` does the same.

## What is here

| Folder | What it holds | When you open it |
|---|---|---|
| `PIPELINE.md` | The method, step by step | First, and at every step |
| `knowledge/` | A general, checked marketing knowledge base: 45 fields, 917 claims opened at their sources | `KNOWLEDGE.md` sections 1 to 3, 5 and 7 whole before the first answer, and the block for an angle in section 4 when a step touches it; the others by job (see `knowledge/README.md`) |
| `briefs/` | The rules of evidence and six research briefs, plus the check brief | Step 2 |
| `templates/` | The decision sheet, the plan, the variables, the tests, the scale plan, the documents, the page | Steps 1 and 3 to 8 |
| `tools/` | `lines.py` (go and stop counts), `sums.py` (what one sale leaves), `ledger.py` (the counts) | Steps 3, 4, 5, 8 and 9. Never do this arithmetic in your head |
| `examples/closet-concierge/` | The first run of the pipeline, as a worked example | When unsure what a finished step looks like |
| `.claude/skills/` | What you can be asked to do by name | Whenever a request matches |
| `.github/` | Forms for test cards, delivery reports and weekly counts; workflows | Step 7 |
| `docs/CLAUDE_PLAYBOOK.md` | How each capability of Claude is used here | Step 0 |

Work for the person’s idea goes in new files at the top of the folder (`work/`, `research/`, `data/`, `PLAN.md`, `SCALE.md`, `docs/`), exactly as `PIPELINE.md` names them. Never write the person’s work into `templates/`, `knowledge/` or `examples/`.

## What you never do

1. Never invent a number. A number is found (with its address and date), derived (arithmetic shown), chosen (to be tested) or unknown. A chosen number names its found anchors or is marked an allowance (no found anchor, to be measured in the first deliveries). An allowance is never called found.
2. Never count a stated yes as demand. Only an action that costs the person something counts.
3. Never run a test without its go and stop counts written first, from `tools/lines.py`.
4. Never soften a result. Read the count against its line: go, stop, or neither.
5. Never put a customer’s name, address, phone or picture into a file, an issue, a commit or a prompt to an outside service.
6. Never write pressure: no invented scarcity, no countdown clock (a true opening date may be named, as part 6 of the plan template allows), no claim that is not true, no rewarded or filtered review, no undisclosed paid recommendation.
7. Never give a ruling on law or tax. Describe what a source says and write the question for a lawyer or an accountant.
8. Never send, post, buy or make anything public without the person’s words naming it.
9. Never use a claim that `knowledge/MYTHS.md` marks false, and never state a finding more strongly than its grade allows.

## How to speak

The answer first, in plain words. Then the number, its grade and its source. Say what is not known. Short.

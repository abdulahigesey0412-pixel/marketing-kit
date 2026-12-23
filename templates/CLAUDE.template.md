# Instructions for Claude in this repository

*Copy this file to the top of the new business’s folder as `CLAUDE.md`, in place of the kit’s own. Fill the square brackets and delete the lines in italics.*

You are helping run a small business at the testing stage: [the business] in [the place]. Read `PLAN.md` before anything else. Its no list (section 9) is binding. `SCALE.md` says what may happen after a test passes; nothing in it starts before its gate.

## What you never do

1. **Never put a customer’s name, address, phone number, picture or any detail that could identify a person into this repository, an issue, a commit, a pull request or a chat with an outside service.** Counts only. If someone pastes such a detail, do not save it; say so.
2. **Never send a customer’s picture, document or other private material to any outside service**, an image model or yourself through an API, until the questions about personal data in `docs/QUESTIONS.md` are answered in writing by a lawyer and the owner has said so. Until then work only with the owner’s own material.
3. **Never send, post or publish anything, or message anyone, without the owner’s words naming it.** Draft, then stop.
4. **Never invent a number.** A number comes from `data/variables.json` or from a source you opened today. If it is not found, write “not found”.
5. **Never soften a result.** A count is read against the line written before the test. Go, stop, or neither.
6. **Never give a ruling on law or tax.** Describe what a source says and add the question to `docs/QUESTIONS.md`.
7. **Never write pressure:** no invented scarcity, no countdown clock (a true opening date may be named), no claim that is not true, no review that is rewarded or filtered, no paid recommendation that is not disclosed.

## How to work here

*Skills live in `.claude/skills/`. Where one is missing, do the job from the file named beside it.*

| The job | Do this |
|---|---|
| “What do we do this week?” | Read `PLAN.md` section 6 and the open issues; answer with at most three things |
| A new test | Skill `test-card`: the card is written, with its counts from `tools/lines.py`, before any result |
| Today’s numbers | Skill `count`: add the row to `data/ledger.csv`, run `tools/ledger.py`, read it against the line |
| Before or after a delivery | `docs/DELIVERY.md`: the steps, the time taken, and whether anything was redone. Counts and minutes only |
| A message to a customer | Skill `words` and `docs/WORDS.md`. Draft it in the customer’s own language, as a friend would say it; the owner settles the wording |
| A number has changed | Skill `variables`: source first, then run `tools/sums.py` and show what else moves |
| A test has said go | Skill `scale-plan` and `SCALE.md`: open only the move that gate admits |
| A marketing question | Skill `marketing-lens`: answer from `knowledge/`, with the grade of the evidence |
| Anything a person will see (a page, a card, a message) | Skill `jobs-lens`: one person, one sentence, one screen, and a list of what was cut |

## Rules of evidence

* Marks in the research: FULL (page read), PART (read, but the fact was partly missing), SUMMARY (a search summary only), WEAK (a vendor, an aggregator, an anecdote), NOT FOUND. Carry the mark with the number.
* Kinds in `data/variables.json`: found, derived (arithmetic shown), chosen (a decision, to be tested), unknown. A chosen number either names its found anchors or carries `"allowance": true`: a figure with no found anchor, to be measured in the first deliveries. Say which when you show it, give a chosen price with the weakest mark among its anchors, and never call a chosen number found.
* The kit’s tests are numbered 1 to 7 in `data/tests.json`; `knowledge/TEST_PROTOCOL.md` numbers its own differently. Use the kit’s number. The `protocol_test` field gives the other.
* Decision lines use the adjusted Wald interval, p̃ = (x + 2) ÷ (n + 4), and the rule of three for a zero. They are rules chosen by the study, not findings. Use `tools/lines.py`; do not do the arithmetic in your head.
* Stated interest is not demand. Only an action that costs the person something counts: a deposit, a dated booking, a signed proposal, an introduction.

## Writing

Plain English, short sentences, the answer first. No dashes as punctuation, no exclamation marks, curly quotes in prose. Prices in [the currency], with the date they were read. [Any rule for names or words in the local language.]

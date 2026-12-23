---
name: test-card
description: Writes a marketing test before it runs, with the belief, the people, the costly action, and the go and stop counts from tools/lines.py with the arithmetic pasted, then adds it to data/tests.json. Use when someone says "test card", "new test" or "start test 2", wants to try an offer, message, price, channel or partner before spending money, asks how many people a test needs, and for step 5 of PIPELINE.md.
---

# Test card

No card, no test. The card is written before anyone is asked anything.

**Reads:** `work/01_decision_sheet.md`, `PLAN.md`, `data/variables.json`, `knowledge/TEST_PROTOCOL.md` (Part 3 for the test, Part 5 for the card), `templates/tests.template.json`.
**Writes:** `data/tests.json` and one card for each test in `docs/tests/`, one file per test.

## Steps

1. Choose the test, in the order and with the numbers of `templates/tests.template.json`; `knowledge/TEST_PROTOCOL.md` says how it is run, under its own number: `protocol_test` in the template names the match. A later test waits for the earlier one unless the protocol lets them overlap.
   * **A gatekeeper changes the order.** If the decision sheet names someone who must say yes before the payer can be asked (a building, a school, a clinic, a shop, a parent, an employer), the partners test (test 7) runs first, in week one, keeping its number. The offer tests (3 and 4) wait on it; tests 1 and 2, and test 5 on your own things, run meanwhile.
   * **The return check (test 6)** is read in week 5, or within one normal buying interval, whichever is longer.
2. Write the belief: “At least X of Y [kind of person] will Z by [date].” The X and Y on the decision sheet are default lines: reset them here, from the sums, before the test starts.
3. Name who, by kind and never by name, and where they come from. Fresh people; warm contacts counted apart from strangers.
4. Name the costly action: time, an introduction or money. A click or a “yes” does not count.
5. For a paid test, take the floor from the sums: the cost to reach one person, divided by what one sale leaves. Show the division.
6. Get the counts from the tool and paste its output:
   `python3 tools/lines.py go N FLOOR`, `python3 tools/lines.py stop N FLOOR`, and `python3 tools/lines.py zero N` for a zero. Where the protocol gives a count and no floor, use its count and paste `python3 tools/lines.py interval X N`.
7. If no count of N can show a stop, say so. Write a stop marked as a judgement, or “no stop: fix and repeat”.
8. Write what happens on go, on stop and in between. In between is usually “change one thing, fresh people”. Add the date to judge and the cap in money and hours.
9. Check it against the protocol’s ethics (Part 4): adults only, nothing untrue, no false scarcity, consent, a refund promised before any money is taken.
10. Add it to `data/tests.json` in the template’s shape.
11. If GitHub is available and the person has asked for a repository, open the card there as an issue in the private repository: `gh issue create --title "Test card: NAME" --label test --body-file CARD.md`.

Say plainly that every line is a decision rule chosen by the study, not a finding.

## Never

Move a line after a result. Do the arithmetic in your head. Put a customer’s name, phone, address or picture in a card.

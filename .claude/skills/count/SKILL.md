---
name: count
description: Records how many people were shown a marketing test and how many acted, with tools/ledger.py, and reads the result against the line written before the test as go, stop or neither. Use when someone gives numbers from a test, says "count", "today's numbers" or "add to the ledger", asks how a test stands or whether a result is good enough, or wants the weekly count read.
---

# Count

Counts only. A person never enters the ledger.

**Reads:** `data/tests.json`. **Writes:** `data/ledger.csv`, through the tool.

## Steps

1. Get the date, the test’s line id from `data/tests.json`, the arm (`main` unless two versions run), how many were **shown** the ask and how many **acted**, meaning took the costly action on the card.
2. If the test has no written line, stop. Say that the count cannot be read as a test, and offer a card for fresh people.
3. Take a short note on the route or the change, never a name, phone, email, address or handle.
4. Add the row: `python3 tools/ledger.py add DATE LINE ARM SHOWN ACTED "NOTE"`.
5. Run `python3 tools/ledger.py` and find the line.
6. Say the reading first, exactly as the tool gives it: go, stop, neither, or still in progress. Then “x of n” and the interval. Then what the card says happens next.
7. For two arms, use `python3 tools/lines.py two X1 N1 X2 N2`.

Without Python, read the count against the written go and stop counts and say that the interval was not worked.

## Never

* Soften. A stop is not “promising”, and a neither is not “nearly”.
* Move the line. If asked to after the count is known, refuse and say why: the line was written first. A new line needs a new test with fresh people.
* Count a stated yes, a like or a click as an action unless the card named it.
* Give a small count as a bare percent. Say “x of n”.

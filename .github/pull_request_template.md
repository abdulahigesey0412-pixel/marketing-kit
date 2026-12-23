## What changed

<!-- In a sentence or two, in plain words. -->

## Which number or line it touches, and its source

<!-- For example: the go count of a test, or a cost in data/variables.json. Name the source (PLAN.md section, TEST_PROTOCOL.md part, or the research note). Write “none” if no number changes. -->

## Checks

- [ ] No customer detail goes into GitHub: no name, address, phone number, email or photo anywhere in this change.
- [ ] Any line changed was changed before the result it governs came in, or the change says plainly that it was not.
- [ ] `python3 -m unittest discover -s tools -p "test_*.py"` passes.

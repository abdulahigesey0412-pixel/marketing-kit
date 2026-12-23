# Labels to create

Run `bash tools/setup_github.sh` once to create these, or create them by hand in the repository’s Issues tab under Labels, or with the GitHub command line tool (for example `gh label create test --color 1D76DB --description "A test card and its result"`). The issue forms and the weekly workflow use them; a missing label is simply left off.

**No customer detail goes into GitHub:** no name, address, phone number, email or photo, in any issue, comment or file.

| Label | Colour | What it means |
|---|---|---|
| test | `1D76DB` (blue) | A test card: the belief, the people, the action, the go and stop counts, written before any result. |
| delivery | `0E8A16` (green) | One delivery report: counts and times only, the district only, no customer details. |
| interview | `5319E7` (purple) | One interview note about the last real time, with no names. |
| weekly | `FBCA04` (yellow) | The weekly count opened each Monday by the workflow, with one decision. |
| decision | `D93F0B` (orange) | A go, stop or change decision, recorded with the count that caused it. |
| rule question | `BFDADC` (pale teal) | A question about a line, a floor or a number and where it came from. |

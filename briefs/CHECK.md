*Before you start: fill {IDEA}, {PLACE}, {FIRST_AREA} and {OUTPUT}, then read `briefs/RESEARCH_RULES.md` whole. Here {OUTPUT} is the finished study you are checking. Run this brief once for each study.*

# CHECK. Are the claims the plan will rest on true at their sources?

**The idea:** {IDEA}
**The place:** {PLACE}, starting in {FIRST_AREA}
**The file to check and correct:** {OUTPUT} (one of `research/R1_rivals.md` to `research/R6_best_and_analogues.md`)

## Why this check matters

A researcher in a hurry rounds up, drops a condition, or reads a headline as a finding. The error then moves into the price, the sums and the plan, where no one will look for it again. **Expect about one claim in four to be overstated.** That is a warning, not a quota: report what you find, and if all ten hold, say so. If all ten hold easily, make sure you chose the claims that matter and not the easy ones.

## Who may do it

**Someone who did not write the study.** If helpers can be started, use a fresh one and give it the file, not your opinion of it. If there is only one Claude, do the check in a new conversation if possible; otherwise open every source again as if for the first time, and write at the top of the check log that the check was not independent. Say the same to the person.

## The one rule above the others

**Never check against memory.** A claim that sounds right is not confirmed, and a claim that sounds wrong is not wrong. Only the source, opened now, decides. A second page repeating the claim does not confirm it if both copy the same origin.

## What to do

### 1. Choose the ten most load bearing claims

A claim is load bearing if the plan would change were it false. Read the whole file, then choose in this order:

1. numbers that will enter `data/variables.json`: prices, wages, times, counts of buyers, thresholds, fees, and any time or daily capacity that the promised days and the cap rest on;
2. claims that something **does not exist** (“no one here sells this”, “none is published”);
3. claims that set the order of the routes, the choice of rival or the choice of tool;
4. rules that shape the offer, and dates by which something must be done;
5. any claim marked SUMMARY or WEAK that is written as if it were certain.

List the ten before you open anything, so that the choice is not shaped by what is easy to confirm. If the file has fewer than ten such claims, check them all.

### 2. Open each one at its source

For each claim, open the address given and find the exact place that supports it. Compare:

| Compare | The usual fault |
|---|---|
| The number | rounded, copied wrongly, or a “from” price written as the price |
| The unit | an hour for a visit, a month for a year, accounts for people, before tax for after tax |
| The date | an old figure written as current |
| The delivery time | a “from”, usual or best case time written as a date that can be promised; working days read as calendar days; making time given without the sending |
| The place | a national or foreign figure written as local |
| Who said it | a vendor’s claim written as a finding |
| The strength | “may”, “about” or “one of” dropped; one case written as a pattern; a thing seen together with another written as its cause |
| The conditions | an exception, a minimum or a group of customers left out |
| The arithmetic | do every sum again |
| The mark | FULL given to a page that was seen only in a search summary. Where the summary and the page disagree, the page wins and the summary’s number is dropped |

If the address fails, search for the same page elsewhere and for the original source. For a claim that something does not exist, run at least three fresh searches, one of them in the place’s own language, and write down the words you used. Where a rule is checked, confirm only what the source says, never what it means for the business.

### 3. Mark each claim

| Mark | Meaning |
|---|---|
| **CONFIRMED** | the source, opened now, says this, with the same number, unit, date and strength |
| **OVERSTATED** | the source supports something weaker, narrower, older or less certain |
| **WRONG** | the source says something different, or does not say it at all |
| **NOT CHECKABLE** | the source would not open, sits behind a login, or no longer shows it. This is not a confirmation |

### 4. Correct the file, by exact edits

1. Change only the words that are wrong, and nothing else. Do not rewrite the study, its style or its order.
2. Correct the claim **everywhere it appears**: the short answer table, the section, the plain reading, the answers, the final report and any sum built on it. Search the file for the old number to be sure.
3. An overstated claim is brought down to what the source says. A wrong claim is replaced by what the source says, or struck out and moved to the gaps list.
4. A claim that could not be checked keeps its place only with its mark lowered to SUMMARY or WEAK and the words “not checkable on [date]”.
5. If a correction changes one of the study’s conclusions, say so in the first line of the check log.
6. Do not add new findings to the body. If you come across something important, put it in the check log as a lead.

### 5. Look beyond the ten if they fail

If four or more of the ten are overstated or wrong, check ten more. If four or more of those also fail, say plainly that the study should be done again, and by whom.

## Output shape

Add this section to the end of the study, after its final report, under the heading **“Check log”**:

1. The date, who or what did the check, and whether it was independent.
2. The table of claims:

| # | The claim, as first written | Source opened | What the source says | Mark | What was changed |
|---|---|---|---|---|---|

3. The count: “Of 10 claims: X confirmed, X overstated, X wrong, X not checkable.”
4. **What changed**, as a list: the old words, the new words, and every place they were changed.
5. What this means for the plan: any number that must also change in `data/variables.json`, `PLAN.md` or the tests, if those already exist. Name them; do not edit them. If a time or a capacity changed, say whether `delivery_promise.promised_days` and `delivery_promise.cap` still hold.
6. What was not checked.

*Example, replace:* claim, “the service costs 150”; source, “from 150, for up to three hours”; mark, OVERSTATED; changed to “from 150 for up to three hours” in the short answer table, section 1 and the table of prices.

## Questions to answer plainly

1. Which ten claims would change the plan if they were false?
2. How many were confirmed, overstated, wrong or not checkable?
3. Did any correction change a conclusion of the study?
4. Which numbers must now be changed elsewhere in the kit’s files?
5. Is the study safe to build on, safe with named exceptions, or should it be done again?

## Final report under 200 words

End the check log with a report of under 200 words: the four counts, the most important correction, any conclusion that changed, the numbers to change elsewhere, and whether the study is safe to build on. Send the same report back to the person running the pipeline.

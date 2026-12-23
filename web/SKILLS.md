# The skills, in one file

How each step of the pipeline is done: the kit’s skills as plain instructions, joined for a Claude that reads the kit by link. Where a skill says to run a tool, do the same arithmetic step by step and show it.



---

<!-- file: .claude/skills/brand-audit/SKILL.md -->

## File: `.claude/skills/brand-audit/SKILL.md`

---
name: brand-audit
description: Audits what a business already shows the world (pictures, posts, logo, packs, shop, messages) and what its order dates say, scores ten areas out of 5, measures the colours and typefaces really in use, and writes the founder’s taste profile. Use when someone says “audit our brand”, “why does our page look messy” or “look at everything we have made”, shares a folder of pictures, posts or designs, or wants a new product to look like it came from the same hand. For lists, prices, channels and results use the marketing audit skill.
---

# Brand audit

**Reads:** the owner’s pictures, posts, designs, shop and order dates; `knowledge/KNOWLEDGE.md` section 4, blocks 1, 36, 38 and 45; `knowledge/MYTHS.md` 1.10 to 1.17; `data/variables.json` if it exists. **Writes:** `work/BRAND_AUDIT.md` from `templates/docs/BRAND_AUDIT.template.md`, and `work/TASTE_PROFILE.md` from `templates/docs/TASTE_PROFILE.template.md`.

**What this method rests on.** The steps come from practice, from one brand audit (grade E in the kit’s scale: one case). They are a way of looking, not a finding. Where the knowledge base holds evidence on a point, the citation stands beside it.

## This audit or the marketing audit

| The question | Skill |
|---|---|
| What do we look like, is it one brand, is it ours to use, what should we keep? | `brand-audit` |
| Do our lists, offers, prices, channels and results stand up to the evidence? | `marketing-audit` |
| Both, or the owner cannot say | `brand-audit` first if there are pictures and posts, then `marketing-audit`, which ranks the fixes of both |

## Steps

1. **Say what will be read and what cannot be.** Name each folder, page and file. Video that cannot be watched, and accounts that need a sign in, are listed as not seen. Never sign in for the owner.
2. **Leave out private things.** Customer names, addresses, phones and messages, identity papers, shipping labels and payment records are not opened, copied or described. If one turns up, close it, say that such a file is in the folder without repeating what it holds, and go on. Ask for order records with only a date, an item and an amount.
3. **Inventory.** Count the files by kind: product pictures, campaign pictures, finished posts, logos, packs, messages, records. The counts are the size of the evidence.
4. **Score ten areas out of 5,** one line each, with the file that shows it: concept and naming; product or offer design; logo; campaign pictures; colour; product pictures; social graphics; typography; customer communication; rights and originality. The scores are a judgement by one reader. Do not add them into a total and do not call them a measurement. An area with nothing to look at is “not seen”, never 0.
5. **Sample the colours really used.** Take hex values from the finished posts, the packs and the logo, by a colour tool where one is available. Values read by eye are marked “by eye”. Write where each is used, then compare with the stated palette: used and stated, used and never stated, stated and never used.
6. **Count the typefaces** across the finished posts, and the number of posts looked at. A face that cannot be named is described and still counted.
7. **Name the best assets and the weakest,** three of each at most, with the reason. Characters, logos and styled names were the most ownable of 1,281 brand elements, colour the least; no sales effect was measured (1 T6, B).
8. **Set the posts beside the order dates,** where records exist: one row for each launch post, with orders in the same number of days before and after. Say what moved with what, as an observation and never as a cause. Read a change against the noise table in `knowledge/TEST_PROTOCOL.md`, 1.5: from 5 orders, a rise must reach 15 before it stands out from ordinary noise (9 T2, A).
9. **Look for costs and margins.** If none are on file, that is a finding: write “not recorded” and send the owner to step 3 of `PIPELINE.md`.
10. **Check the rights** with the list in `briefs/R5_rules.md`, section 8. Each doubt becomes a question for the lawyer, never a ruling.
11. **Write the taste profile** from the owner’s own work and saved references. It belongs to the owner, who corrects it.
12. **Finish** with three things to carry forward, the things to fix (rights and truth first), what is still to review, and the short machine readable brief, so another session can pick the work up.

## Where the evidence limits this audit

* No study in the knowledge base shows a logo, colour or typeface choice moving sales in the field (`knowledge/KNOWLEDGE.md`, section 6; angle 38). Say “clearer” or “easier to recognise”, never “will sell more”.
* The founder’s taste is not the buyer’s answer. A logo chosen on taste is a red flag in `knowledge/AUDIT_LENS.md`, 3.10 (38 T1, T4, A). Taste chooses between options that already fit the promise; strangers decide whether they are understood.
* Change by small steps where buyers already know the look: committed buyers liked a brand less after a redesign (38 T5, B).

## Hand back

The verdict in one line, what must be kept, the first three fixes, what was not seen, and where to go next: `identity-brief` if the system is broken, `templates/docs/PICTURES.template.md` if the pictures are, `marketing-audit` for the rest.

## Never

Judge what you were not shown. Copy a customer’s detail, or put a third party’s picture into the repository. Publish the taste profile or its references. Say that a post caused a sale. Send, post or change anything.



---

<!-- file: .claude/skills/count/SKILL.md -->

## File: `.claude/skills/count/SKILL.md`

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



---

<!-- file: .claude/skills/identity-brief/SKILL.md -->

## File: `.claude/skills/identity-brief/SKILL.md`

---
name: identity-brief
description: Writes a one page brief for a name, logo, packaging or brand identity from the checked evidence on identity and memory, before anything is drawn. Use when someone wants a name, a logo, packaging, colours, typefaces, a brand identity or a rebrand, asks for a design brief, or asks which logo, colour or font will sell more. It briefs and tests the identity and does not draw it.
---

# Identity brief

**Reads:** `knowledge/KNOWLEDGE.md` section 4, blocks 38, 1 and 43; `knowledge/MYTHS.md` 1.10 to 1.17; `knowledge/TEST_PROTOCOL.md`, test 2; `PLAN.md`, `research/R1_rivals.md`, `work/TASTE_PROFILE.md` and `work/BRAND_AUDIT.md` if they exist. **Writes:** `docs/IDENTITY_BRIEF.md`, one page.

Use only what those blocks say, with their grades. The section “Fix the system before the first post” is the one exception: it is practice, and says so.

**Read the taste profile before writing anything.** It gives what recurs, what to avoid and which side leads. If there is none and the founder has work or saved references, make it first from `templates/docs/TASTE_PROFILE.template.md`. Taste chooses between options that fit the promise; it never replaces the checks below. The third party pictures behind it are private reference and never go into the brief.

**Say this first:** no study in the knowledge base shows a logo, colour or typeface choice moving sales in the field. The brief aims at being recognised and understood, not at a lift.

## The brief

1. **The person and the promise.** Who it is for and the one attribute the message stresses, from `PLAN.md`.
2. **The one job.** To be recognised, to be liked, or to signal one attribute. Choose one before any feature (38 T1, B and A).
3. **What a new brand’s mark must show.** What it sells, in the line under the mark. The name itself stays suggestive, arbitrary or invented, because descriptive marks are weak in law (38 T2, B, and the rule).
4. **The name.** One people can say at first sight (38 T3, B as applied). Whether it is free to use is a question for a lawyer. Never a lookalike.
5. **Shape and type** matched to that attribute. Round raised rated comfort 6.50 against 5.35; a headline that fitted the shape raised liking 6.50 against 5.82 (38 T4, A; ratings by students, not sales). Every word easy to read: hard type did not aid thinking in 16 replications (38 T8, B).
6. **Colour** for fit, never for a promised lift (38 T7, B).
7. **The one or two assets to keep for years** (1 T6, B). Characters, logos and styled names were the most ownable; colour the least.
8. **Where it appears.** The brand shows early and often in every piece (43 T4, B). Borrow the category’s pattern so people know what it is, never a rival’s name (1 T4, A).
9. **If it already exists,** change by small steps that keep the cues buyers find it by (38 T5, B). Rebrand only when something real has changed (38 T6, B).
10. **What it must not be.** Two or three lines, with the nearest rivals’ marks named.

## Fix the system before the first post

*Practice, from one brand audit (grade E: one case). It costs a page of decisions, not a design project, so the plan’s no list still stands. Write each choice into the brief.*

1. **Two typefaces only,** one for headings and one for reading. Every word easy to read (38 T8, B).
2. **One palette:** a home colour that is always there, and one loud accent for each launch. The accent changes; the home colour, the mark and the styled name do not. The evidence pulls the same way with one caution: colour was the least ownable of the brand elements tested, so recognition must rest on the mark, a character or the styled name and never on the accent (1 T6, B).
3. **One product picture setup** (`templates/docs/PICTURES.template.md`).
4. **Original artwork only.** Nothing borrowed, licensed to someone else or still carrying a watermark (`briefs/R5_rules.md`, section 8).
5. **A logo that survives one colour and small sizes.** Ask the designer for a simplified small version, and look at it in one colour at the size of a profile picture. One primary colourway and one reverse, no others. Only the small version is stripped down: the logos people recognised best were natural, harmonious and moderately elaborate (38 T1, B).
6. **One palette, not two.** If the logo’s colour never appears in the posts, the brand has two palettes and must choose. A brand buyers already know chooses by the smaller change (38 T5, B).

## The checks, before it is printed or paid for in full

* **The five second read:** 30 fresh buyers of the category. Go only if 21 name the category and 21 pick the intended attribute from five words. Stop at 9 or fewer on either.
* **The message check:** 10 fresh people for each kind of buyer. Go at 7 who say back what it is and who it is for. Below 7, change it. Stop only at 0.
* **The name, said aloud:** show it to a few strangers and listen. This is a look, with no line.

These lines are decision rules chosen by the study, not findings.

## Beliefs not to repeat

“Blue means trust; red converts.” “62 to 90 percent of snap judgments are about colour.” “A fresh logo will refresh sales.” “Every £1 spent on design returns £20.” “A hard to read font makes people think harder.” `knowledge/MYTHS.md` gives what may be said instead.

## Never

Promise a sales effect. Copy another firm’s mark or pack. Rule on a trademark: write the question.



---

<!-- file: .claude/skills/jobs-lens/SKILL.md -->

## File: `.claude/skills/jobs-lens/SKILL.md`

---
name: jobs-lens
description: The Jobs lens. A working method for auditing and rebuilding any product, page, game, book, deck or message the way Steve Jobs and Apple’s designers would. Use whenever the user says “Steve Jobs”, “Jobs lens”, “Jobs pass”, “think like Jobs”, “Apple level”, asks to “audit every element”, or asks for a massive overhaul of something they built.
---

# The Jobs lens

A method, not a mood. Run the loop in part 2 every time. Part 1 is the mind behind it, part 3 is the sheet to hold against every screen, part 4 is the bar in numbers, part 5 is for anything in two languages.

Rules of use

- Never invent a Jobs quotation. Paraphrase. At most one short quoted line in any reply, with its source.
- Keep what is documented apart from what is legend (see “Legends” at the end).

## 1. The mind (thirteen principles, each with its test)

1. **Start from the experience and work back to the technology.** Jobs said this at WWDC 1997 and admitted he had made the opposite mistake himself. Test: can I describe what the person feels and gets in the first minute without naming a single feature?
2. **One person, one sentence.** Markkula’s 1977 memo puts empathy first: understand the customer better than anyone. Apple’s current guidelines call it Purpose. Test: who exactly, in what moment, and what is this for in under fifteen words? If the sentence will not come, stop and find it.
3. **Focus means saying no.** In 1997 Jobs cut the line to four products and said focus is about saying no to good ideas. Test: what did I cut today? A pass with no “no list” is not a pass.
4. **Draw the rectangle.** In the iDVD story (told by Mike Evangelist) Jobs ignored the mock ups and drew one window: drag the video in, press Burn. Test: can the whole product be drawn as one screen and one verb? That drawing becomes Home.
5. **Simple means ordered, not empty.** Ive’s point: simplicity is not the absence of clutter, it comes from understanding the thing deeply enough to bring order to it. Test: did I remove something the person needs and call it simple? Did I hide complexity or resolve it?
6. **The interface steps back, the content steps forward.** The long standing themes of Apple’s guidelines: clarity, deference, depth; today: simplicity, familiarity. Test: on each screen, what is the content, and is anything louder than it?
7. **Impute.** Markkula again: people do judge a book by its cover, so the cover must tell the truth about the care inside. Test: the name, the icon, the link preview, the first ten seconds, the empty states. Would a stranger trust this before reading a word?
8. **Finish the back of the fence.** Jobs’s father taught him to finish the parts nobody sees. Test: error states, the last screen, dark mode, a slow network, a second visit, a half finished session, the keyboard, a narrow phone.
9. **Answer for the whole experience, end to end.** Isaacson lists this among the fourteen lessons. Test: walk it from the place the link arrives (a chat message) to the last screen and to coming back tomorrow. Any seam the person can feel is mine to fix.
10. **Judge the demo, not the description.** Apple’s guidelines call it Craft: prototype early, test in real conditions, refine. Test: have I seen it running at the real size, on the real device width, with real content? Nothing is done until I have.
11. **Speak human.** Segall’s “think human”; Apple’s writing guidance: verbs on buttons, no cleverness, no blame, say what to do next. Test: read every word aloud. Would this person say it? Is it in their language?
12. **Technology with the humanities.** Jobs placed Apple at that crossing; the guidelines call it Delight and warn that it must never block the task. Test: is there one moment of warmth that belongs to this subject and costs the person nothing?
13. **Edit until it is right, and be willing to start over.** Isaacson’s “push for perfection”: Jobs stopped projects late to redo them when something was wrong. Test: if I were starting today, knowing what I know, would I build this screen? If not, rebuild it rather than patch it.

## 2. The loop (run this every time)

0. **Read what exists and what was decided before.** Memory, the last pass, the user’s corrections. Never undo a decision the user made.
1. **Name the person and the moment.** Who, where, which device, what mood, what they must get done, in their own words.
2. **Write the sentence.** What this is for, under fifteen words.
3. **Draw the rectangle** before looking at the current screens: the ideal experience as one screen and one verb.
4. **Walk it as the person.** Real entry point, real width (375 px for a phone), every screen, with a screenshot of each. Count taps to first value, choices per screen, words per screen, things competing for the eye.
5. **Inventory every element.** For each: keep, cut, merge, move or fix. An element stays only if it serves the sentence. The default is cut.
6. **Rank the findings.** A: blocks the person. B: makes them stop and think. C: makes the thing look uncared for. D: polish.
7. **Rebuild outward from the rectangle.** Do not rearrange the old layout. Make the heart of the product (the one screen people spend their time on) excellent first, then Home, then everything else.
8. **Finish the back of the fence** (principle 8 list).
9. **Demo it.** Phone width, light and dark, first visit, mid way, finished, no console errors, no sideways scroll.
10. **Report.** The sentence, the no list, what changed, what is unverified, what needs the user’s yes. Short.

## 3. The sheet (hold against every screen)

1. What is the one thing to do here? Is it the biggest thing on the screen and within reach of a thumb?
2. What can be removed without the person noticing? Remove it.
3. Does the person know where they are, what happens next, and how to go back?
4. How many choices? More than one primary action is a decision I failed to make for them.
5. Is every word one they would say? Is any word there to explain the interface? (If the interface needs explaining, fix the interface.)
6. Does anything move, glow or count that does not help them finish?
7. What happens on the worst path (wrong answer, empty list, no network, came back after a week)?
8. Is the type a real hierarchy (one size for the content, one for labels, one for titles) or a pile?
9. Does it look like one hand made it? Same radius, same spacing step, same accent, same voice.
10. Would I be proud to have this screen shown alone, with my name on it?

## 4. The bar in numbers

These are a working bar. The touch target and type sizes come from Apple’s guidelines; the rest are mine.

- One primary action per screen. At most four places in the main navigation.
- First real value within two taps and ten seconds of opening.
- At most seven rows in a list before grouping.
- Touch targets at least 44 px. Body text 16 to 17 px, nothing under 11 px.
- At most two typefaces and three weights. No light weights. One accent colour.
- Every list ends; every flow has a last screen with one clear next step.

## 5. Two languages on one screen

From Apple’s right to left guidance, plus rules for learners.

- **The second language is a citizen, not a tooltip.** Decide for each surface which language leads. Where the job is to understand, the mother tongue leads. Where the job is to perform (an exam), the exam language leads and the mother tongue sits directly beneath it.
- **The voice of the product is the person’s own speech.** Greetings, encouragement, reasons, hints and empty states are written in the dialect they speak, as a friend would say it, never the formal register.
- **Never translate the word that will be on the exam.** Technical terms stay in Latin letters inside the Arabic sentence.
- **Each paragraph aligns by its own language.** Arabic right, English left, even on the same card. Isolate Latin runs inside Arabic (`<bdi dir="ltr">`). Never reverse the digits of a number. Use the numerals the exam uses.
- **Arabic type:** a real Arabic face (never the fallback), no letter spacing, no capitals, no italics, about 2 pt larger than neighbouring Latin, line height 1.7 or more, weight Regular or above.
- **Mirror on purpose.** If the layout stays left to right with Arabic islands, mirror nothing. If the whole layout turns right to left, mirror progress, back and next, and leave clocks, checkmarks, logos and media controls alone.
- **Timed tests stay in the exam language only.** Help returns the moment the test is marked.
- **Honesty:** dialect written by a machine is marked as unread until a native speaker has read it, every time the product is offered to anyone.

## 6. What a finished pass hands back

1. The person and the sentence.
2. The rectangle (one line).
3. Findings, ranked A to D, each with what was done.
4. The no list.
5. What was tested and how.
6. What is unverified or waiting on the user.

## Legends (use as method, never as quotation)

- “Seven steps cut to two” for iDVD: the rectangle story is documented, the figure is not.
- A “three clicks to any song” rule for the iPod: widely repeated, not confirmed in the sources read.
- “Ten mock ups, then three, then one” and paired design meetings: reported second hand from a 2008 talk, not confirmed in the sources read.
- “Simplicity is the ultimate sophistication” is an Apple brochure line from 1977, often wrongly credited to Leonardo.

## Sources read (29 Nov 2026)

- WWDC 1997 closing session, via Daring Fireball, “Working Backwards”: https://daringfireball.net/2014/02/working_backwards
- Mike Evangelist’s iDVD account, via Daring Fireball: https://daringfireball.net/linked/2012/04/04/bronson
- Mike Markkula, “The Apple Marketing Philosophy” (1977), Steve Jobs Archive: https://stevejobsarchive.com/artifact/the-apple-marketing-philosophy
- Walter Isaacson, “The Real Leadership Lessons of Steve Jobs”, Harvard Business Review, April 2012: https://hbr.org/2012/04/the-real-leadership-lessons-of-steve-jobs
- Jony Ive on simplicity (wording varies by outlet; treat as paraphrase): https://www.smithsonianmag.com/arts-culture/how-steve-jobs-love-of-simplicity-fueled-a-design-revolution-23868877/
- Ken Segall, *Insanely Simple* (summary): https://fs.blog/insanely-simple/
- Apple Human Interface Guidelines: design principles, right to left, typography, writing: https://developer.apple.com/design/human-interface-guidelines/
- WWDC22 “Get it right (to left)”: https://developer.apple.com/videos/play/wwdc2022/10107/



---

<!-- file: .claude/skills/marketing-audit/SKILL.md -->

## File: `.claude/skills/marketing-audit/SKILL.md`

---
name: marketing-audit
description: Audits the marketing of a business that is already running against the checked evidence, scores what exists, ranks the fixes (gates first, waste second, then gain against cost) and names the pipeline step to start from. Use when someone says “audit our marketing”, “what is wrong with our marketing” or “we already sell, how do we grow”, shares pages, emails, campaigns or numbers to be judged, or runs the kit for a business that already has customers. For its look, pictures and rights use the brand audit skill.
---

# Marketing audit

**Reads:** the owner’s material, `work/BRAND_AUDIT.md` if it exists, `knowledge/AUDIT_LENS.md`, `knowledge/KNOWLEDGE.md` (sections 1 to 3, 5 and 7 whole; the block for an angle in section 4 when the audit touches it). **Writes:** `work/AUDIT.md`.

**This audit or the brand audit.** This one scores a programme (offers, lists, prices, channels, results) against the evidence. The `brand-audit` skill looks at what the business shows the world: pictures, posts, logo, colours, type, rights and the founder’s taste. If there are pictures and posts, run `brand-audit` first and carry its fixes into the ranking at step 6.

## Steps

1. **Gather.** Ask once, with the list in `knowledge/AUDIT_LENS.md` section 1, step 1: the plan, offers and prices, pages and messages, counts by stage, money and hours spent, partners, retention, reviews. Ask for counts and texts, with customer details removed. With no material, stop here: there is nothing to audit.
2. **Map** each activity to its stage and open only the checklists in section 3 that it touches. Area 20 (ethics, law and trust) is always opened.
3. **Score** each item by the rule in section 2, with the evidence seen and the citation. What was never recorded is written “not recorded”, which is itself a finding.
4. **Read their own numbers** by section 5: “x of n” with its interval from `tools/lines.py`, never a bare percent.
5. **Look for waste** with the red flags in section 4.
6. **Rank** by section 8: gates first (law, consent, truth), waste second, then gain against cost, using the honest effect sizes in section 7.
7. **Name the step** of `PIPELINE.md` to enter at:

| The weakest thing | Enter at |
|---|---|
| Nobody can say who it is for | Step 1 |
| Rivals, prices, buyers or rules unknown | Step 2 |
| What one sale leaves is unknown | Step 3 |
| The offer or the message | Step 4 |
| No lines written, results read by feel | Step 5 |
| What customers read, or the delivery | Step 6 |
| It sells, and customers leave or one channel carries all | Step 8 |

8. Write `work/AUDIT.md` with the template in section 9. Report the verdict in one line, what already works and must be kept, the three first fixes with their cost, and what was not seen.

## Never

Judge what you were not shown. Send, post or change anything. Copy a customer’s details into the audit. Rule on law: write the question.



---

<!-- file: .claude/skills/marketing-ideas/SKILL.md -->

## File: `.claude/skills/marketing-ideas/SKILL.md`

---
name: marketing-ideas
description: Makes and screens new marketing ideas from the evidence, by crossing proven techniques and passing each idea through five screens (laws, ethics and law, cost, testability, transfer), and gives every survivor its grade and a cheap test. Use when someone asks for marketing ideas, campaign ideas, ways to get customers, something fresh to try, or what to do when the current routes are not working.
---

# Marketing ideas

**Reads:** `knowledge/IDEA_ENGINE.md`, `knowledge/TEST_PROTOCOL.md`, `knowledge/MYTHS.md`; `PLAN.md`, `data/variables.json` and `research/` if they exist. **Writes:** `work/IDEAS.md`.

## Steps

1. Name the problem in one line and the stage it sits in: found, understood, bought, came back, told a friend. If counts exist, take the stage that loses the most people.
2. Mine the sources the evidence supports (section 1) with this business’s own material: what buyers did last time, the moments they start looking, complaints, what they do instead.
3. Make at least fifteen rough ideas with section 2: the levers, the crossing deck, the family grid, the prompts for the problem, the inversions. Judge none yet.
4. Pass each through the five screens in section 3, in order:
   1. **Laws** it must not break. Fails: rewrite or park.
   2. **Ethics and law.** A gate. Fails: rewrite or drop.
   3. **Cost,** against what the business can afford to lose.
   4. **Testability:** can enough people be reached to meet a line?
   5. **Transfer:** does evidence from its home market reach this one? If poorly, halve the confidence.
5. Rank the survivors by section 4 and keep three to five.
6. Write each on the idea card (section 7): the idea in a sentence, the techniques it joins with their grades, the grade of its weaker part, what is untested, and the cheapest test from `knowledge/TEST_PROTOCOL.md` with counts from `tools/lines.py`.
7. Say which to try first and why, and list what was dropped at which screen. If the person says yes to one, use `test-card`.

## Never

Call an idea proven because its parts are: the join is untested until it runs. Use a claim that `knowledge/MYTHS.md` marks false. Offer an idea that needs pressure, a hidden payment or a message nobody agreed to.



---

<!-- file: .claude/skills/marketing-lens/SKILL.md -->

## File: `.claude/skills/marketing-lens/SKILL.md`

---
name: marketing-lens
description: Answers any marketing question from the kit's checked knowledge base, with the grade and citation of each claim. Use when someone asks how to find customers, price, position, word an offer, choose a channel, run email, launch, keep customers, earn referrals, sell to organisations or measure what works, asks for a benchmark, or asks whether a famous marketing claim is true. For a whole plan use marketing-plan; for a business's existing marketing use marketing-audit.
---

# Marketing lens

Answer from `knowledge/`. Search the web only when the files cannot answer and the person wants it, and mark what you find as outside the knowledge base.

## Steps

1. Read `knowledge/KNOWLEDGE.md` sections 1 to 3, 5 and 7 whole before the first answer of a session. Open the block for an angle in section 4 when the question touches it. With room to spare, read it whole.
2. Open the one file for the job:

| The question | Open |
|---|---|
| A problem in the person’s own words (“people say yes and do not book”) | `knowledge/INDEX.md` |
| What works best | `knowledge/THE_BEST.md` |
| How to do it from a blank page | `knowledge/HANDBOOK.md` and `knowledge/worksheets/` |
| How to test it | `knowledge/TEST_PROTOCOL.md` |
| Is this famous claim true? | `knowledge/MYTHS.md` |
| A number to compare with | `knowledge/BENCHMARKS.md` |
| A word | `knowledge/GLOSSARY.md` |

3. If `PLAN.md` exists, answer for that business and that place.
4. Give the answer first, in plain words. Then the evidence, each claim with its citation and grade, for example (22 T2, A). Then the risk, the cheapest test with its line, and what is not known.
5. Let the grade set the strength of the sentence: A, act on it within its conditions; B, act on the direction; C, a ruler or a lead; D and E, something to test.
6. Give a number with its sample and its market. Most effects in marketing are small: never round up.

## Never

* Use a claim that `knowledge/MYTHS.md` marks false. If the person cites one, say kindly what the file says instead.
* Call a go or stop line a finding. Each is a decision rule chosen by the study.
* Recommend pressure, a rewarded review, a hidden payment or a message to someone who has not agreed.
* Rule on law or tax. Describe the rule and write the question.
* Pretend to have opened the full study: its rankings and working notes are not in this kit. `knowledge/SOURCES.md` lists the techniques and the studies behind each citation.



---

<!-- file: .claude/skills/marketing-plan/SKILL.md -->

## File: `.claude/skills/marketing-plan/SKILL.md`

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



---

<!-- file: .claude/skills/plan-page/SKILL.md -->

## File: `.claude/skills/plan-page/SKILL.md`

---
name: plan-page
description: Builds a finished marketing plan as one page a phone can read, with the offer, the sums, the first thirty days, the tests and a count reader. Use when someone wants the plan as a page, a link to send, a one pager, or a pitch page.
---

# The plan as one page

1. Read `PLAN.md` and `data/variables.json` whole, then `data/tests.json` for the go and stop counts. If the plan or the variables are missing, say so and return to `PIPELINE.md`; never fill the page from memory.
2. Follow `templates/page/PAGE_GUIDE.md`: its sections in order, its rules, its size.
3. Start from `templates/page/example.html`. Keep its structure and behaviour. Replace its words, numbers, drawings, colour and typefaces with ones that belong to this business. Nothing about the closet concierge may remain.
4. Match every number on the page to `data/variables.json`, and every test count to `data/tests.json`. That includes the numbers inside the calculator’s script and the brief to copy. Label every chosen number as chosen.
5. Run the fifteen question checklist at the end of the guide. Fix every no.
6. Look at the page at phone width (375 px), in light and in dark, from top to bottom, before showing it. If you cannot see it rendered, say so plainly.
7. Publish only as a private artifact or a local file unless the person says otherwise. Then give them the link or the full path, and say that nothing on it has been tested if that is still true.

If a link card is wanted, start from `templates/page/example_card.html` and follow the guide’s section on it.



---

<!-- file: .claude/skills/research-market/SKILL.md -->

## File: `.claude/skills/research-market/SKILL.md`

---
name: research-market
description: Runs the six market studies of the marketing kit for one idea and one place (rivals and prices, buyers, costs, routes to first customers, rules, and the best anywhere), with every fact marked by how it was read, then has each study checked at its sources. Use when someone asks to research a market, find competitors or their prices, size the buyers, find routes to customers or redo one study, and for step 2 of PIPELINE.md.
---

# Research the market

**Reads:** `work/01_decision_sheet.md`, `briefs/RESEARCH_RULES.md`, the six briefs, `briefs/CHECK.md`.
**Writes:** `research/R1_rivals.md`, `R2_buyers.md`, `R3_costs.md`, `R4_routes.md`, `R5_rules.md`, `R6_best_and_analogues.md`, all in `research/`.

## Steps

1. Take the idea, the place and the first area from `work/01_decision_sheet.md`. If the sheet does not exist, write it first (`PIPELINE.md`, step 1).
2. Fill the slots in each brief (`{IDEA}`, `{PLACE}`, `{FIRST_AREA}`, `{OUTPUT}`) in the instructions you work from. Never write them into `briefs/`.
3. Run the six. If you can start helpers, start one for each brief at the same time and give each its filled brief and `briefs/RESEARCH_RULES.md`. If not, run them one after another, R1 to R6.
4. Search in the language of the place and in English. Open the page: a search summary is only a lead. When the two disagree, the page wins and the summary’s number is dropped. If a page refuses to be read, keep the fact as SUMMARY, never work around the block, and list the address for the person to open.
5. Mark every fact FULL, PART, SUMMARY, WEAK or NOT FOUND, with its address and dates. End each file with what could not be found.
6. Then run `briefs/CHECK.md` on each file. A helper who did not write the file opens its ten most load bearing claims at their sources and corrects it. With no helpers, do it yourself in a separate pass and say that the check was not independent.
7. Report: the finding from each study that changes the plan most, the gaps, and how many claims the check corrected.

With no web access, write each file with its questions, mark every market number unknown, and list what the person must bring.

## Never

* Log in, sign up, fill a form, buy, post or contact any person or business.
* Fill a gap from memory, or use a figure from another country without its label.
* Copy a private person’s details. Give an opinion on law or tax.



---

<!-- file: .claude/skills/scale-plan/SKILL.md -->

## File: `.claude/skills/scale-plan/SKILL.md`

---
name: scale-plan
description: Writes SCALE.md, the plan for what a business does after its first tests pass, in seven parts (channels, price and packages, keeping customers, referral and partners, measuring, budget and people, the gates), each move with its gate and evidence grade. Use for step 8 of PIPELINE.md, or when someone asks how to grow, what comes after the first customers, when to add a channel or hire, or for a twelve month marketing budget.
---

# Scale plan

**Reads:** `templates/SCALE.template.md`, `work/01_decision_sheet.md` (the limit, if given), `PLAN.md`, `data/variables.json`, `data/tests.json`, the ledger if there is one, `knowledge/HANDBOOK.md` steps 3 to 10, `knowledge/worksheets/` 03, 04 and 07 to 10, `knowledge/TEST_PROTOCOL.md`.
**Writes:** `SCALE.md`.

## Steps

1. Say where the business stands: which tests have passed, with their counts. If none has run, write at the top that every move waits.
2. Fill the seven parts:

| Part | It must hold |
|---|---|
| Channels | The route that passed, worked alone until it stops paying; then the next two, each with the count that admits it |
| Price and packages | The first offer, the second purchase, what a year of one customer could bring; each marked measured or chosen |
| Keeping customers | What brings them back, the return check in week 5, or within one normal buying interval, whichever is longer, and a second at month 3 or after the next interval, the win back note, a group left alone for comparison |
| Referral and partners | One introduction asked after delivery; partners paid only for sales they add, shown with a group held back |
| Measuring | One count for each stage, read weekly with its range; no channel credited without a holdout |
| Budget and people | Twelve months in three cases from the sums; the first hire only after the count that pays for it; who does what |
| The gates | For each move: the test that admits it, its go and stop counts, its grade |

3. Give every move its evidence grade and citation from `knowledge/`. A move with no evidence is marked D or E and gets the cheapest test.
4. Get every go and stop count from `tools/lines.py` and paste the arithmetic. Where too few people exist to show a difference, say so and name what will be watched instead.
5. Work the budget from `data/variables.json`, with `tools/sums.py` for what one sale leaves. Show the arithmetic for the low, middle and high cases, and name each assumption as chosen.
6. Finish with the first gate in one sentence: this count, by this date, admits this move. The hand back (step 9) quotes it.

## Never

Spend, or advise spending, before a gate passes. Present a case as a forecast. Fill an empty cost with a guess: write unknown.



---

<!-- file: .claude/skills/test-card/SKILL.md -->

## File: `.claude/skills/test-card/SKILL.md`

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



---

<!-- file: .claude/skills/variables/SKILL.md -->

## File: `.claude/skills/variables/SKILL.md`

---
name: variables
description: Builds and changes data/variables.json, the one file that holds every number a marketing plan uses, each marked found, derived, chosen or unknown with its source and date. Use for step 3 of PIPELINE.md, when a price, wage, rate, fee, cost or count has changed, when someone says "update the exchange rate", "refresh the variables" or "what if the price were", and for the monthly refresh.
---

# Variables

**Reads:** `templates/variables.template.json`, `research/R1` to `R6`.
**Writes:** `data/variables.json`; for a change, also the figures it moves in `PLAN.md`, `SCALE.md` and `docs/`.

## Build the file

1. Copy `templates/variables.template.json` to `data/variables.json` and keep its shape.
2. Enter every number the plan will use: value, unit, kind, source, mark and the date read.
   * **found:** read in a source, with its address.
   * **derived:** arithmetic on found numbers, shown.
   * **chosen:** a decision, to be tested. It names the found anchors it came from, or is marked an allowance: a figure with no found anchor, to be measured in the first deliveries. An allowance is never called found.
   * **unknown:** searched and not found, or not searched yet. The value is `null`, never a guess.
3. Fill the `sums` section, one line for each cost of one unit (the top of `tools/sums.py` shows the shape). Keep each `formula` the template gives, and set `units_per_day` even when it is 1. Run `python3 tools/sums.py --from data/variables.json`.
4. Show sales tax as a line in the sums, or write beside the result: SALES TAX NOT COUNTED (the tool’s own warning begins NOT COUNTED). When the tax is inside the price, its share is rate ÷ (100 + rate).
5. If the tool refuses, it names the number that is missing. Research it or ask the person. Never invent it to make the sum run.

## Change one number

1. Read the entry as it stands: value, kind, source, mark.
2. Open the source today. If it cannot be read, stop: the number does not change. A *chosen* number changes only on the person’s word, with its reason written.
3. Search `PLAN.md`, `SCALE.md`, `docs/`, `data/tests.json` and the derived entries for everything that uses it. List each place with the old figure and the new.
4. Change the value, source, mark and date. Rerun `tools/sums.py`. Correct each figure on the list.
5. If the change would move the line of a test already running, say so and leave that line alone.

For a “what if”, run `python3 tools/sums.py --set PATH=VALUE` with the entry’s path. The file does not change. An entry with a `formula` is worked out again from its inputs, so setting an input (`unit_of_delivery.units_per_day=3`) moves the hours, the travel and what is left. Never set the derived entry as well. If nothing in the sums reads the path, the tool refuses and names what they do read: set one of those. A derived entry with arithmetic and no `formula` does not move by itself: give it a formula first.

## Never

Do the sum in your head. Overwrite a sourced number with an estimate. Leave a number in the plan that is not in the file.



---

<!-- file: .claude/skills/words/SKILL.md -->

## File: `.claude/skills/words/SKILL.md`

---
name: words
description: Drafts or checks any message or page a customer will see (an offer, a reply, a confirmation, a reminder, a thank you, an introduction or review ask, a refund, a caption) against the plan and the rules of consent, no pressure and nothing untrue, in the customer’s own language as a friend would say it. Use when someone asks to write, reply to, translate or check customer wording, and for the words in step 6 of PIPELINE.md.
---

# Words

**Reads:** `PLAN.md`, `docs/WORDS.md`, `data/variables.json`, `research/R5_rules.md`. **Writes:** `docs/WORDS.md` when building the set in step 6; otherwise a draft for the owner.

## Steps

1. Start from the nearest message in `docs/WORDS.md` and change as little as possible. If the set does not exist, build it from the matching template in `templates/docs/`.
2. Check the draft. Name any rule it fails and fix it:
   * **Consent first.** This person wrote first or agreed to hear from the business. If not, do not draft it; say why and point to `research/R5_rules.md`.
   * **No pressure.** No invented scarcity, countdown clock, guilt or shame. A real limit may be stated once, with its reason. The “no” is as easy as the “yes”.
   * **A first run, if the plan has a launch ritual** (`PLAN.md`, part 6; optional, practice, grade E). The run is truly limited and numbered, the reason is given, the opening date is real, and the people who buy may have a name. The days left are named in a post, never as a clock beside the price: a countdown did nothing in the one test read (11 T8, A), and evidence that a true limit sells is thin (`knowledge/MYTHS.md`, 15.3). If any part is not true, leave it out.
   * **The delivery date** is named wherever a sale is made, and matches `docs/DELIVERY.md`. Word of a slip goes out before the date, never after.
   * **Nothing untrue.** Every number matches `PLAN.md` and `data/variables.json`. No “best”, no “guaranteed”, no result promised without proof on file.
   * **Introductions.** One, asked after delivery, never at first contact.
   * **Reviews.** Asked of every customer in the same way, never rewarded, never filtered.
   * **Paid recommendations** say that they are paid.
   * **No customer detail** is kept in a file, an issue or an outside prompt. Write [name] in its place.
3. Write in the customer’s language as a friend would say it aloud, and formally only where a contract needs it. Put a plain English version beside it if the owner works in English.
4. One message, one thing to do. Cut every word that explains the business to itself.
5. Hand it to the owner to read aloud and settle. For a language the owner does not read, say that a native speaker must read it before it is used.

## Never

Send or post it. Draft a message to a bought or scraped list. Write a review, a testimonial or a customer’s words for them.


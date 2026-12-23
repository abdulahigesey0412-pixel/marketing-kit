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

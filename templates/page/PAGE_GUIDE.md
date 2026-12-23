# How to make the page

This guide turns any finished plan into one page a phone can read. It was distilled from the closet concierge page, kept here as `example.html`, which passed two independent reviews. Copy the method, not the look: a page about bread should not resemble a page about wardrobes.

| File | What it is for |
|---|---|
| `example.html` | The finished example. Start from a copy of it |
| `example_card.html` | The source of its link card, 1200 by 630 |
| `count_reader.js` | The count reader alone, with notes on wiring it |

## Before you draw anything

1. Read `PLAN.md`, `data/variables.json` and `data/tests.json`. The page says what they say and adds no number of its own.
2. Write one line naming the **world** of the business: the tools, materials and places its customers would recognise. Take the colour and the drawings from there.
3. Choose the one object to draw in the opening: the product, or the result the customer is left holding.

## The sections, in order

Names in code are the classes and ids to look for in `example.html`.

**1. The opening** (`.hero`). One field of a single saturated colour, edge to edge, carrying the sentence from the plan as the page’s only `h1`. Beside it, or below it on a phone, a drawn picture of the product or its result. Then two or three lines saying what this page is, and the status line: “Written [date]. Nothing here has been tested yet.”

**2. The offer** (`.hangtag`). Exactly what a customer would see: the promise, what happens, the whole price, any deposit and how it comes back, the one thing to do. If customers speak another language, show it beside the English, with `lang` set, and `dir="rtl"` where the script runs right to left. A speaker of that language reads it before anyone else does. Below, one note says which numbers are chosen and from which anchors.

**3. One unit of delivery, to scale** (`.tape`). Include it where time matters: a visit, a lesson, a batch, a delivery round. Draw it so that equal lengths mean equal minutes, and mark the part that needs the customer. State the scale in words. If time does not matter to this product, leave the section out.

**4. What the research found** (`.ledger`). Ruled rows, the figure first and large, then one or two sentences, then the study it came from. Include a row for the law, described and not judged, and end with what was **not found**.

**5. The sums** (`table`, `.tool`). One unit of sale, line by line, ending in what is left. Say below the table what is not included. Then a small calculator with three or four inputs. Its script holds its own copy of the costs (in the example: redrawing 1.871, taxi 70, kit 136.7, and the insurance share), so replace each one from `data/variables.json`. At its starting values it must give the same answer as the table.

**6. The first thirty days** (`.days`). Three or four rows, each a dated stretch and the few things done in it. The first row is this week, and it begins with whatever must be settled before anyone is served.

**7. The tests** (`.tests`). One row for each test: its name, its date, who is asked, then the go, stop and between counts. Write the words “Go”, “Stop” and what to do between, so that colour is never the only signal. End with the count reader (`count_reader.js`), which turns a count into a range.

**8. How customers are found** (`ol.route`). A numbered list in the order the routes will be tried, each with its evidence. Add what may not be done, such as messaging people who never agreed to it.

**9. The no list** (`.nolist`). What the plan leaves out on purpose, each with its reason in one line.

**10. A brief to copy** (`#copy`, `#brief`). The whole plan as plain text that another person can paste into Claude: the idea, the offer, the sums, the tests, the rules, the no list, and what to replace in another city. Let people read it before they copy it. If copying is refused, select the text for them.

Close with a footer that names the sources and the date, says the pictures are drawings, and says the page gives no legal or tax advice.

After the opening, one line of links to the sections (`.toc`) lets a reader jump. That is all the navigation the page needs.

## The rules, and why

**Structure**

- **No small label above a heading.** The heading should do the work. A label repeats it, and has become the mark of a page nobody edited. Write headings that state the finding: “five a month cover one assistant”, not “Unit economics”.
- **No grids of identical cards as page structure.** They give every item the same weight, so nothing leads. Use rows with rules, a list, a table or a drawing, whichever the content asks for. The offer may be a card because the real one is a single object.
- **No nested cards.** A box inside a box adds edges and takes width, which a phone cannot spare.

**Honesty**

- **Drawings that are plainly drawings.** Never use invented photographs, testimonials, logos or results. A business that has served nobody has none, and one false picture costs the true numbers their trust.
- **A status line in the opening that says plainly nothing has been tested.** A finished looking page is easily read as a running business. Once a test has a result, the line gives its count and date.
- **Every chosen number labelled chosen.** A reader must be able to tell a decision from a finding, because only the decision is theirs to change.
- **Sample buttons drawn as samples.** Give them a dashed outline and the word “sample”, and do not make them links. A button that looks live and does nothing breaks trust, and one that works takes orders before the plan is ready.
- **Whole currency units in tables.** Small coins suggest an accuracy the research does not have, and they make columns slow to compare on a phone. Rates may keep their decimals in the note below. Check that the rounded lines still add up, or say that they are rounded.

**Colour**

- **One committed colour, taken from the subject’s own world.** The example’s yellow is a tailor’s measuring tape, so it fills the opening and returns where something is measured and on the one button. A colour with a source is remembered; a colour from a palette site is not. Everything else is ink and a quiet ground. Go, stop and between keep their own muted colours, used only for that.
- **Light and dark themes from tokens defined once.** Give each colour a name at the top of the page, set its light and dark values there, and use only the name below. Then a change cannot reach one theme and miss the other. The dark values sit in two blocks, one for the device’s setting and one for a manual choice, and the two must match. Colours inside a drawing may be fixed.

**Reading and touch**

- **Text contrast at least 4.5 to 1 in both themes.** Phones are read in daylight. Measure the soft grey, the text on the saturated field and the go, stop and between colours, since these fail first.
- **Every interactive target at least 44 px,** in height and in width, because thumbs are wide. Links in a row of navigation need padding to reach it.
- **A visible focus ring in both themes.** People who use a keyboard need to see where they are. The ring needs a different colour in the dark, and another check on the saturated field, where a ring of the same colour would vanish.
- **Nothing scrolls sideways at 375 px** except a wide table inside its own scrolling box. A page that slides under the thumb feels broken.

**Motion**

- **One authored motion that respects reduced motion.** The example lays the garments into the album over about two seconds, because that is what the service does. One meaningful movement is noticed; many are noise. Put it inside `@media (prefers-reduced-motion:no-preference)`, since movement makes some people unwell.
- **The page complete at rest.** Nothing waits for a scroll, a hover or a script to become visible. Otherwise screenshots, printing and slow phones show gaps.

## Typography

Use two faces: a **display** face with character for headings and figures, and a quiet **body** face for reading. If the customer reads another script, choose a real face for that script, made for it, and never let the browser substitute one. The example pairs Alexandria, which has both Arabic and Latin, with Hanken Grotesk. Any considered pair will do. Avoid the common defaults, because a face seen everywhere makes the page look like everything else.

- Body text at 16 px or more, lines no longer than about 66 characters.
- Figures of equal width (`font-variant-numeric:tabular-nums`) so columns line up.
- Tight letter spacing suits large Latin headings only. Set it to zero for Arabic and other joined scripts, and give them taller lines.
- Load only the weights you use, and name fallbacks, so that the page still reads with no network.

## Size

Keep the page under 200 KB, in one file, so that link previews load and a weak connection is enough. Draw in SVG and reuse shapes with `<symbol>` and `<use>`. The example is about 41 KB, not counting its fonts.

The last script in `example.html` keeps what a reader has typed when an artifact is updated. It does nothing elsewhere. Leave it as it is, or remove it from a local file.

## The link card

The card is the picture that appears when the link is sent. Make it 1200 by 630, in the same field colour, with the sentence and the product drawing. Keep the words large, since it is often seen the width of a thumb.

1. Copy `example_card.html` and change the sentence, the drawing, the colour and the line at the foot.
2. Take its picture with a headless browser. With Chrome, where `chrome` stands for the program’s path on your computer:

```sh
chrome --headless --hide-scrollbars --force-device-scale-factor=1 \
  --window-size=1200,630 --virtual-time-budget=5000 \
  --screenshot=/full/path/card.png "file:///full/path/card.html"
```

3. Open the picture. Check its size, that the fonts loaded and that nothing is cut off.
4. Add these to the page’s `<head>`:

```html
<meta property="og:type" content="website">
<meta property="og:title" content="THE SENTENCE">
<meta property="og:description" content="ONE LINE ON WHAT THIS PAGE IS">
<meta property="og:url" content="https://ADDRESS/">
<meta property="og:image" content="https://ADDRESS/card.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="WHAT THE CARD SHOWS">
<meta name="twitter:card" content="summary_large_image">
```

The picture’s address must be complete and open to anyone, so a card works only for a public page. For a private artifact or a local file, send the card as a picture beside the link or the file.

## Publishing

Publish first as a private artifact, or save it as a local file. Make it public only on the owner’s word, given for this page. Before a public copy goes out, remove any private repository address, any name that is not the owner’s to share, and anything the owner has not settled. Add `<meta name="robots" content="noindex">` if it is meant only for people who are sent the link; this asks search engines not to list it, and does not make it private.

## The checklist

Answer each with yes or no, with the page open at 375 px. Every answer must be yes before anyone sees it.

1. Can a stranger say what this is, who it is for and where, from the first screen alone?
2. Does the opening say plainly what has and has not been tested?
3. Does every number match `data/variables.json`, and every test count match `data/tests.json`, including those in the script and the brief?
4. Is every chosen number labelled chosen?
5. Does the calculator, at its starting values, give the same answer as the table?
6. Do tables use whole currency units, and do their lines add up?
7. Is the offer shown exactly as a customer would see it, in the customer’s language, and read by someone who speaks it?
8. Is every picture plainly a drawing, with no invented photograph, testimonial or result?
9. Are the sample buttons plainly samples?
10. Is the page free of small labels above headings, grids of identical cards and nested cards?
11. Is there one committed colour, and can you say where in the subject’s world it came from?
12. In light and in dark, is all text at least 4.5 to 1 and the focus ring visible everywhere, including on the saturated field?
13. Is every interactive target at least 44 px, with nothing sliding sideways?
14. With motion reduced, and before any scroll, is the whole page there?
15. Is the page under 200 KB, free of every trace of the example’s business and of anyone’s private details, and still private unless the owner has said otherwise?

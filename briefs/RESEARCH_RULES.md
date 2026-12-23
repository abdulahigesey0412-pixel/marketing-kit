# Rules for every researcher

Read this whole page before you open your brief. It applies to all six studies (R1 to R6) and to the check (`CHECK.md`). Fill the slots below from `work/01_decision_sheet.md` before you begin.

**The idea:** {IDEA}
**The place:** {PLACE}
**Where it starts first:** {FIRST_AREA}
**Your output file:** {OUTPUT}

Distilled from the rules the first run used (Cairo, 22 December 2026; `examples/closet-concierge/`). They worked; keep them.

---

## 1. What counts as evidence

1. **Written evidence only.** Use web search and page reading. A fact is something you read on a page you can name. Your own memory of a market, a typical figure or a likely price is not evidence.
2. **Open the page.** A search engine’s summary is a lead, not a reading. If you could only see the summary, say so with the mark SUMMARY.
3. **Prefer the source to the story about it.** A law’s text over a firm’s summary of it; a company’s own price page over a blog that quotes it; a statistics office table over a news report of the table.
4. **Prefer recent figures.** Say the year of every figure. If prices in the place move fast (high inflation, a falling currency), say how old each figure is and do not mix years without saying so.

## 2. Where to look

1. **Search in the place’s own language and in English.** Many local businesses, groups, laws and prices exist only in the local language. If the place has more than one common language, search in each. Write your search words in the file’s gaps section if a language returned nothing.
2. **Local first.** Local news sites, company sites, government and statistics offices, job boards, classified sites, app stores for that country, business directories, local review sites.
3. **Social pages as far as they open without logging in.** Instagram, Facebook, LinkedIn, TikTok and similar often refuse. If a page refuses, note that it exists and that its contents could not be read, then move on.
4. **When an ordinary page refuses to be read** (an error, a block, a timeout), keep the fact as SUMMARY if a search summary showed it, otherwise NOT FOUND. Never work around the block. List the address in the gaps section under “For you to open in a browser”, with the fact to look for.
5. **Foreign sources for the method, never as local fact.** A figure from another country is useful only if it is labelled with its country, for example “US figure, not local”.

## 3. What you never do

1. **No logins, sign ups, forms, purchases, downloads behind a wall, posts, comments or messages.** No contact with any person or business by any route, even to ask a price.
2. **No guessing.** If a number is not found, write NOT FOUND. Never fill a gap with a typical figure, a rule of thumb or a number from another country unless it is clearly labelled as such and kept apart.
3. **No legal or tax opinion.** Describe what a source says the rule is. The question for a lawyer or an accountant is the output, not your view.
4. **No private data.** Do not copy a private person’s name, phone number, address or picture into your file. Business names, public prices and public statements by businesses are fine.
5. **No long quotes.** At most one short phrase from any one source, in quotation marks. Report everything else in your own words.

## 4. How to mark every fact

Every fact in your file carries its **address** (the full web address you read), the **date on the page** (or “undated”), the **date you read it**, and one of these marks.

| Mark | Meaning |
|---|---|
| **FULL** | You read the page itself and the fact is on it |
| **PART** | You read the page, but the fact was partly missing, the page was cut off, or it was a redirect or a stub |
| **SUMMARY** | You saw only a search engine’s summary of the page |
| **WEAK** | The source is a vendor praising itself, an aggregator, a report seller’s teaser, a forum post or an anecdote |
| **NOT FOUND** | You searched for it and did not find it. Say what you searched |

**When a search summary and the opened page disagree, the page wins** and the summary’s number is dropped.

A fact can carry two marks, for example “FULL, WEAK” (you read the page, but it is a vendor’s own claim).

## 5. Money

1. **Every price in the local currency, as published, with its date.** Write the unit (a visit, an hour, a month, a piece, a seat), **who pays**, and **for how many or how much**. A session paid by an employer for twenty people is never compared with a unit paid by one customer.
2. **Every conversion states its rate and the rate’s source and date**, once at the top of your file, for example “1 USD = 53.81 EGP, XE mid market, 22 Dec 2026, [address]”. Mark converted figures as your arithmetic (for example with “≈”).
3. **The currency’s movement.** If the currency has moved more than a few percent in a year, or inflation is high, R3 records it; every other study simply dates its figures.
4. **Your own arithmetic is shown.** Write the sum, not just the answer: “51,678 ÷ 4.03 = about 12,800 (my arithmetic)”.

## 6. When the web search allowance runs out

Search tools often have a limit for a session. If searches stop working:

1. **Keep going by opening addresses directly.** Company sites, government pages and statistics tables you already know of can still be read.
2. **Say so at the top of your file**, with roughly when it happened (“the search allowance ran out after about 50 searches”).
3. **List what you did not search** in the gaps section, so a later run can pick it up.
4. **Do not fill the missing parts from memory.**

## 7. How to write the file

1. Plain Markdown. Tables where there are several items to compare. A short **plain reading** under each table: what it means, in one or two sentences, for someone who is not a marketer.
2. **Start with the short answer**: a table of your brief’s main questions, each with a one line answer and its mark.
3. Plain English, short sentences. No dashes used as punctuation, no exclamation marks, curly quotes in prose.
4. Put at the top: the date, the rate used for any conversion, and whether the search allowance ran out.
5. **End with “What I could not find or verify”**, a numbered list. A study that found everything did not look hard enough; a study with an honest gap list is worth more than one without.
6. Then the **final report under 200 words** that your brief asks for. That report is what the person running the pipeline reads first.

## 8. Run quietly

Run any shell command under `nice -n 19` where the shell allows it. Do not start other helpers unless the person running the pipeline asked you to.

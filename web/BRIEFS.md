# The research briefs, in one file

The rules of evidence, the six briefs and the check brief of the marketing kit, joined for a Claude that reads the kit by link. Each section is one file of `briefs/`.



---

<!-- file: briefs/RESEARCH_RULES.md -->

## File: `briefs/RESEARCH_RULES.md`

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



---

<!-- file: briefs/R1_rivals.md -->

## File: `briefs/R1_rivals.md`

*Before you start: fill {IDEA}, {PLACE}, {FIRST_AREA} and {OUTPUT} from `work/01_decision_sheet.md`, then read `briefs/RESEARCH_RULES.md` whole.*

# R1. Who already does any part of this here, and what do they charge?

**The idea:** {IDEA}
**The place:** {PLACE}, starting in {FIRST_AREA}
**Write to:** {OUTPUT} (normally `research/R1_rivals.md`)

## Why this study matters

A newcomer is always compared with something. Sometimes it is a direct rival; more often it is a business that does part of the job, a cheaper way of doing it yourself, or doing nothing. This study finds all of them, names them, and says what they charge, so that the price in the plan has local anchors and the offer has a clear difference. In the first run (a closet concierge in Cairo) this study found the only local business selling a similar thing, inside a bundle at a published price; that one finding set the whole price.

## What to find

Search in the place’s own language and in English. Cover each group below, {FIRST_AREA} first, then the wider {PLACE}.

### 1. Direct rivals

Businesses that sell the same thing, or nearly, to the same kind of buyer in {PLACE}. For each:

| Field | What to record |
|---|---|
| Name and address of their main page | as published |
| What exactly they sell | in their own words, briefly; what is included and what is not |
| Price | in the local currency, the unit (an hour, an item, a month, a project), the date on the page; “not published” if so |
| Who pays, and for how many | the user, an employer, a building, a parent, a school; for one person, one item, a group or a day |
| Where they operate | areas served, delivery range, online only or in person |
| How customers reach them | website booking, a messaging app, phone, a marketplace, a shop, a sales team, introductions |
| Signs of how busy they are | public follower or review counts, app downloads and ratings, number of branches or staff, job adverts, years trading, press coverage. Record what you saw and its date; never estimate sales |
| Who is behind it | founder or company, when started, any funding reported |

### 2. Partial rivals

Businesses that do one part of the job, or the same job for a different buyer, or a nearby job the buyer might use instead. Think widely: for a tutoring service, homework apps and school clubs; for a bakery, supermarkets and home bakers selling on social media; for an app, spreadsheets and free tools; for a consultancy, freelancers and the client’s own staff. Record the same fields.

### 3. The way people do it now without paying

How does the buyer handle this today with no business involved: doing it themselves, family, household staff, a free tool, not at all? Find any written description of this (articles, forums, surveys). This is often the real rival.

### 4. Foreign players reaching into the place

International brands, apps or online services that sell into {PLACE}. Are they available there (app store listing, delivery to the country, local currency pricing)? Any local language version?

### 5. What customers say

Public reviews, ratings, forum threads and press comments about the businesses above. What do customers praise, what do they complain of, and what reasons do they give for not buying? Record counts where they exist (for example “4.6 from 243 ratings”). If reviews sit behind a login, say they exist and could not be read.

### 6. The three a newcomer would be compared with

From all of the above, name the **three** a buyer in {FIRST_AREA} would most likely compare the idea with. For each, one line: what it is, its price, and why a buyer would think of it.

### 7. Who could be a partner

Businesses that serve the same buyers without competing: they sell before, after or beside this product. For each: name, what they sell, how they could refer or bundle, and any published partner or referral programme. Do not contact them.

## Output shape

1. The short answer table (the questions below, one line each, with marks).
2. One section for each of the seven groups, with tables.
3. A table of **every price found**, in one place, local currency, unit, who pays, for how many or how much, date, mark. Never set a session paid by an employer beside a unit paid by a customer as if they were the same price; where the sum can be shown, work out the price for one unit, otherwise keep them in separate tables.
4. “What I could not find or verify”.
5. The final report.

## Questions to answer plainly

1. Does anyone in {PLACE} sell this exact thing today? Name them and the price.
2. Who sells part of it, and what do they charge?
3. What does the buyer do today instead of paying anyone?
4. Which three would a buyer compare the idea with, and at what prices?
5. What do customers of these businesses praise and complain of?
6. Which businesses could be partners rather than rivals?
7. What is the clearest gap: something buyers want that no one here offers, or offers only inside a bundle, or only at a price far from the others?

## Final report under 200 words

End the file with a report of under 200 words: the three closest rivals with their prices, the clearest gap, the strongest partner lead, and the most important thing you could not find.



---

<!-- file: briefs/R2_buyers.md -->

## File: `briefs/R2_buyers.md`

*Before you start: fill {IDEA}, {PLACE}, {FIRST_AREA} and {OUTPUT} from `work/01_decision_sheet.md`, then read `briefs/RESEARCH_RULES.md` whole.*

# R2. Who are the buyers, how many, where, and at which moments do they want it?

**The idea:** {IDEA}
**The place:** {PLACE}, starting in {FIRST_AREA}
**Write to:** {OUTPUT} (normally `research/R2_buyers.md`)

## Why this study matters

A plan built on an imagined customer fails quietly. This study counts real people (or real firms) from censuses, statistics offices and surveys **before** describing anyone. A persona comes last, if at all, and only from what was counted. In the first run (Cairo) this study could count households in the first area from the census, could not find how many of them were affluent, and said so; that honest gap became the reason the plan starts with conversations and a hand carried offer instead of advertising.

## Who the buyer is

First decide from the decision sheet whether the buyer is a **household or person** (consumers) or a **firm or institution** (businesses, schools, clinics, offices). Follow the matching column below; some ideas need both.

| | Consumers | Firms |
|---|---|---|
| Count from | the national census, the statistics office, household surveys, income and spending surveys | business registers, economic censuses, chambers of commerce, trade associations, licensing bodies, industry directories |
| Size by | households or people in the right age, income or life stage | firms in the right sector and size band (staff, turnover) |
| Spending from | household spending surveys by category | industry reports, procurement records, published budgets |

## What to find

### 1. How many, counted

1. The population, households (or firms) of {FIRST_AREA}, then of {PLACE}, with the year and source.
2. Any figure that narrows it to the right buyers: income bands, age, household type, sector, size band, licence type. Record each with its source.
3. If a figure exists only for a wider area (the country, the region), record it **labelled as such** and do not apply it to {FIRST_AREA} without saying so.

### 2. Where they live or work

Which districts, streets, compounds, business parks, campuses or online spaces hold the most of these buyers? Use proxies only with a label: rents or property prices, school fees, club memberships, office rents. Name the institutions they belong to: schools, clubs, associations, chambers, places of worship, professional bodies.

### 3. What they spend on this kind of thing

1. Spending on the category (for example clothing, education, food away from home, software, professional services), from a survey with its year.
2. What they already pay for nearby things (R3 covers prices in detail; here, the share of budget and how often).
3. If only an old figure exists in a place with fast inflation, say how old it is.

### 4. The moments that make them want it

The events that push a buyer to act now: a season, a holiday, a move, a birth, an exam, a wedding, a new job, a tax deadline, a new rule, a budget year, a hire, an inspection. For each moment, find written evidence that it happens in {PLACE} and, if you can, how often (for example births a year, weddings by month, firms registered a year). A moment without a count is a lead, not proof; mark it so.

### 5. The norms and trust issues that could stop them

What in the culture, the law or the habits of {PLACE} could make a buyer say no even if they want it? Examples: who may enter a home, whether a woman expects a woman, paying in advance, sharing data, buying from a newcomer, paying a foreign firm, needing an approved supplier, needing three quotes. Find written evidence (studies, press, firms’ own policies). If none is found, say so: a missing norm is the first question for the interviews.

### 6. The bottom up count

Build the count step by step, from the whole population down to the buyers who could be reached in the first months. **Every step is either sourced or marked a gap.** No step is filled with a guess.

| Step | Figure | How it was got | Mark |
|---|---|---|---|
| A. People or firms in {FIRST_AREA} | | source | sourced |
| B. Households or firms of the right kind | | A × a sourced share, or a direct count | sourced, derived or **gap** |
| C. Of those, with the moment in the last year | | | |
| D. Of those, able to pay at the price range from R1 and R3 | | | |
| E. Of those, reachable through a route R4 can name | | | |

*Example, replace:* in the first run the census gave about 51,678 people in the first area’s census units; divided by the national household size of 4.03 that is about 12,800 households (derived). The share of them that are affluent was **not found**, so steps C to E stayed gaps.

## Output shape

1. The short answer table.
2. Sections 1 to 6 above, with tables and plain readings.
3. A short description of the buyer, written **last**, using only what was counted and found. Mark anything that is a judgement.
4. “What I could not find or verify”.
5. The final report.

## Questions to answer plainly

1. Is the buyer a person, a household or a firm, and which kind exactly?
2. How many are there in {FIRST_AREA} and in {PLACE}, by the best count found?
3. Where do they live or work, and which institutions do they belong to?
4. What do they spend on this kind of thing now?
5. Which moments make them want it, and how often does each happen?
6. Which norms or trust issues could stop them?
7. How far does the bottom up count get before a gap, and what is the gap?

## Final report under 200 words

End the file with a report of under 200 words: the best count of buyers in {FIRST_AREA}, the strongest moment, the biggest trust issue, and where the bottom up count stops.



---

<!-- file: briefs/R3_costs.md -->

## File: `briefs/R3_costs.md`

*Before you start: fill {IDEA}, {PLACE}, {FIRST_AREA} and {OUTPUT} from `work/01_decision_sheet.md`, then read `briefs/RESEARCH_RULES.md` whole.*

# R3. What does it cost to deliver here, and what do people already pay for things like it?

**The idea:** {IDEA}
**The place:** {PLACE}, starting in {FIRST_AREA}
**Write to:** {OUTPUT} (normally `research/R3_costs.md`)

## Why this study matters

The price can only be chosen once two things are known: what one unit costs to deliver, and what buyers already pay for comparable things. This study finds every number for both, in the local currency, and **leaves the price blank**. In the first run (Cairo) it showed that labour was cheap and the delivery cost about a quarter of the eventual price, which turned the plan’s question from “can we afford it” into “will they want it and trust us”.

## First, define one unit

Write in one line what **one unit of delivery** is for this idea, from the decision sheet. Examples: one visit of 100 items; one cake; one hour of tutoring; one month of one customer on the app; one consulting project of a set size; one order shipped. Everything below is costed for that unit. If the time a unit takes is not known locally, find the best published figure from anywhere, label its country, and mark it to be timed in the first deliveries.

## What to find

### 1. The currency and its movement

1. Today’s rate against the US dollar (and any currency in which you will pay suppliers), with source and date. Prefer the central bank; if it refuses reading, use a press report of it and say so.
2. The movement over the last one and two years, and the latest inflation figure, with dates.
3. Whether a local card can pay foreign services, and any limits or fees, if the idea needs foreign software or suppliers.

### 2. Wages for whoever does the work

1. The legal minimum wage, with its date and any announced rise.
2. Published pay for people who could do this work: job adverts, salary surveys, platform rates for freelancers. Record the range and the unit (month, hour, task).
3. Turn each into an hourly figure, showing the arithmetic. Use the normal weekly hours of {PLACE} and the number of salary payments a year there (12, 13, 14 or another), each with its source: monthly pay × payments a year ÷ (weekly hours × 52). Never copy a divisor from another country or from the example.
4. Employer costs on top of pay (social insurance and similar), as a source describes them. Leave the rules themselves to R5.
5. Choose and state **three wage levels** (low, middle, high) from what was found, each with its source.

### 3. Materials and stock

For a product or a food business: every ingredient or component, with local prices per unit from retailers or wholesalers, with dates. For a service: anything used up in delivery. For an app: none, usually; say so.

### 4. Travel, delivery or shipping

The cost of reaching the customer or getting the product to them: official taxi tariffs, ride app fares, fuel prices, courier and postal rates, delivery app commissions. Show the arithmetic for a typical trip within {FIRST_AREA} and to one or two other likely areas. If a distance is assumed, label it an assumption.

### 5. Tools and equipment

Every item needed to deliver, with local retail prices and dates, and a cheaper option where one exists. Spread the total over a stated number of units (for example 50) and show the arithmetic.

### 6. Software and outside services

Any software, platform, hosting, model or service paid per unit or per month, with the provider’s public price page, the date, and whether it is available in {PLACE}. Convert at the rate in section 1.

### 7. Taking payment

Every way buyers in {PLACE} commonly pay (bank transfer, instant payment systems, mobile wallets, cards through a gateway, cash, invoices on terms) and the fee to the seller for each, with source and date. Note which international processors do **not** operate there.

**Sales tax.** Record the rate of sales tax or VAT that a source gives for this kind of product or service, whether consumer prices in {PLACE} are shown with the tax included, and the date. When it is inside the price, its share of the price is rate ÷ (100 + rate). Whether this business must charge it belongs to R5 and the accountant.

### 8. What comparable things cost the customer

The prices buyers in {PLACE} already pay for things they might compare with this, even loosely: rivals from R1, nearby services or products, an hour of a comparable professional, the same thing abroad (labelled with its country and converted). Give each its unit, **who pays** and **for how many or how much**. A session paid by an employer is never compared with a unit paid by a customer: show the sum that brings both to one unit and still name the payer, or keep them apart. Say whether each price includes sales tax.

### 9. The arithmetic of one unit

Build the cost of one unit at **low, middle and high** cost, as a table, every cell showing its sum.

| Line | Low | Middle | High |
|---|---|---|---|
| Labour (hours × wage) | | | |
| Employer costs on labour | | | |
| Materials | | | |
| Travel or shipping | | | |
| Software and outside services | | | |
| Tools, spread over N units | | | |
| Payment fee (as a share of the price, written as a formula in P) | | | |
| Sales tax inside the price (rate ÷ (100 + rate), written as a formula in P; if unknown, write SALES TAX NOT COUNTED) | | | |
| **Total cost to deliver** | | | |
| **Client price** | **(blank)** | **(blank)** | **(blank)** |

Then list what is **not included** (for example paid travel time, the owner’s time, tax on profit). If the sales tax line is empty, say so here in capitals.

*Example, replace:* in the first run one visit of 100 items in the first area cost EGP 436.6, 552.0 and 1,348.0 at the three wage levels (labour, a taxi round trip and image processing), before adding the kit spread over 50 visits.

## Output shape

1. The short answer table.
2. Sections 1 to 9 with tables and plain readings.
3. A table of what comparable things cost, with the idea’s own price left blank.
4. “What I could not find or verify”.
5. The final report.

## Questions to answer plainly

1. What is one unit, and how long does it take (found locally, or found abroad and labelled)?
2. What does one unit cost to deliver at low, middle and high cost?
3. Which single line is the largest cost?
4. What do buyers already pay for the closest comparable things?
5. Which ways of taking payment exist, and what does each cost the seller? What is the sales tax rate, and do consumer prices include it?
6. How fast is the currency moving, and how old are the figures?

## Final report under 200 words

End the file with a report of under 200 words: the unit, the cost to deliver at three levels, the largest cost line, the three most useful price anchors, and the most important cost not found.



---

<!-- file: briefs/R4_routes.md -->

## File: `briefs/R4_routes.md`

*Before you start: fill {IDEA}, {PLACE}, {FIRST_AREA} and {OUTPUT} from `work/01_decision_sheet.md`, then read `briefs/RESEARCH_RULES.md` whole.*

# R4. How do businesses like this find their first customers here, and which exact routes exist?

**The idea:** {IDEA}
**The place:** {PLACE}, starting in {FIRST_AREA}
**Write to:** {OUTPUT} (normally `research/R4_routes.md`)

## Why this study matters

“Use social media” is not a route. A route is a named group, a named fair, a named person or a named page, with its cost and its rules. This study finds out how similar businesses in {PLACE} really got their first customers, then lists the exact places where these buyers gather, so that the first thirty days start from what has worked. In the first run (Cairo) the two local home service firms with documented beginnings both started with friends, friends of friends and referrals, with the founder close to every early customer. That finding put the founder’s own circle first in the plan and left advertising for later.

## What to find

Search in the place’s own language and in English. Cover {FIRST_AREA} first, then the wider {PLACE}. If the buyers are firms, read “groups” as trade associations, chambers, professional networks and supplier lists.

### 1. How businesses of this kind found their first customers

Do this section first: it carries the most weight. Look for founder interviews, local business press, podcasts with written notes, and company histories. Take the closest kind of business in {PLACE}; if there are few, widen to nearby kinds sold to the same buyers, then to similar cities, labelled.

| Field | What to record |
|---|---|
| Business and kind | the name, what it sells, to whom |
| What brought the first customers | in the founder’s or the reporter’s account; keep “first customers” apart from “later growth” |
| What the founder did by hand | visits, calls, free first jobs, following up with customers who did not return |
| Numbers and dates | customers, orders, staff, prices, as published |
| When paid advertising began, if ever | and what they say it did |
| Source and mark | address, date, mark |

Successful firms are the ones that get written about. Look also for firms of this kind that closed, and record what they say about finding customers.

### 2. The groups where these buyers gather

Online groups, messaging groups, email lists, forums, professional networks. For each: its exact name, who it is for, the member count **with its date**, what members ask each other there, its rules on promotion in its own words, and the source. Many will be closed. If so, say the group exists and that its rules could not be read; do not join.

### 3. The institutions, places and events

Schools, clubs, places of worship, community centres, associations, chambers, universities, shared offices, markets, bazaars, trade fairs, shops and studios that serve the same buyers.

| Field | What to record |
|---|---|
| Name and where it is | and how close to {FIRST_AREA} |
| What it offers a small business | a table, a stand, a notice board, a newsletter, a talk, a member discount, a supplier list |
| Dates | the next ones, as published |
| Cost to take part | in the local currency, or “not published” |
| Rules | who may take part, whether a member must sponsor, what may be sold |
| Public contact route | the business contact as published; do not use it |

### 4. The media these buyers read

Local magazines, newsletters, radio, podcasts, trade press and city guides. For each: whether it has featured businesses of this kind, how it says it chooses stories, and its published advertising rate. Keep unpaid features and paid ones apart.

### 5. The platforms, by real usage figures for the place

1. Users of each main platform in {PLACE}, with the year, the source, and the split by age and sex where given. Say whether the figure is **people**, **accounts** or **advertising reach**; these are not the same thing.
2. Messaging apps: how many use them, and whether people there use them to reach businesses.
3. Search: any evidence that people in {PLACE} search for this thing. For apps and online products, the app stores and marketplaces that operate there.
4. Which seller features (catalogues, payments, booking, advertising) the platform’s own pages say are available in {PLACE}.

A national figure is not a figure for {FIRST_AREA}. Label it.

### 6. Small creators and paid promotion

Creators or local voices these buyers follow: public account names, subject, follower count with its date. Published rates for a post, a story or a video, for accounts under about 100,000 followers. **A rate from a model or an agency’s estimate is marked WEAK**, even if it looks exact. Record any published advertising cost for {PLACE} the same way. If no measured rate exists, write NOT FOUND: the plan will then ask two or three creators for their price.

### 7. The rules on promotion and on messages people did not ask for

Describe, never judge. R5 covers the law in full; here, only what touches the routes above:

1. Advertising rules: misleading claims, price claims, comparisons, and any licence or approval needed to advertise.
2. Paid recommendations: whether a creator must label them, and how.
3. Messages by email, text, messaging app or phone to people who did not ask: what consent is required, whether firms are treated differently from private people, who enforces it.
4. Leaflets, posters and calling at doors, if the idea might use them.
5. The platforms’ own rules on bulk messages, group posts and rewarded reviews.

Where two sources disagree, record both and pass the question to R5.

### 8. The ten most promising routes to the first twenty customers

Order them by **how well the evidence supports each**, not by how attractive they sound.

| # | Route (named exactly) | Evidence behind it | Cost found | What must be asked or arranged |
|---|---|---|---|---|

Use this order of strength: a documented first customer story in {PLACE} for this kind of business; the same for a nearby kind; an institution or group whose page was read and that shows these buyers gathering; platform usage figures; a listing alone. Under the table, say in three sentences which routes rest on which kind of evidence.

**No response rate, conversion rate or expected number of customers may appear unless a source measured it for this route in {PLACE}.** If none did, write: “No rates exist in the sources for these routes, so none is given.” The tests will measure them. If fewer than ten routes have any evidence, list fewer.

*Example, replace:* in the first run route 1 was the founders’ own circle and their friends’ friends (two documented local stories); route 3 was a community centre with a weekly market whose page could be read but whose table fee was not published, so the plan’s first task there was one question about the fee.

## Output shape

1. The short answer table.
2. Sections 1 to 7, with tables and plain readings.
3. Section 8, the ranked routes.
4. “What I could not find or verify”.
5. The final report.

## Questions to answer plainly

1. How did businesses of this kind in {PLACE} get their first customers, in their own account?
2. Which named groups and institutions hold the most of these buyers, and may a business promote itself there?
3. What does each route cost, and which costs are not published?
4. Which platforms do these buyers use, by a figure for {PLACE}?
5. Is there any measured rate for small creators here?
6. What do the sources say about messaging people who did not ask?
7. Which three routes have the best evidence, and what single question must be asked before each can start?

## Final report under 200 words

End the file with a report of under 200 words: how similar businesses found their first customers, the three best supported routes with their costs, the rule on messages people did not ask for as the sources describe it, and the most important thing you could not find.



---

<!-- file: briefs/R5_rules.md -->

## File: `briefs/R5_rules.md`

*Before you start: fill {IDEA}, {PLACE}, {FIRST_AREA} and {OUTPUT} from `work/01_decision_sheet.md`, then read `briefs/RESEARCH_RULES.md` whole.*

# R5. Which rules touch it, and what must a lawyer and an accountant answer first?

**The idea:** {IDEA}
**The place:** {PLACE}, starting in {FIRST_AREA}
**Write to:** {OUTPUT} (normally `research/R5_rules.md`)

## Why this study matters

A rule found late can undo a price, a message or a whole way of working. This study **describes** the rules that touch the business and turns them into a short, ordered list of questions for a lawyer and an accountant. It gives no opinion on what is allowed. In the first run (Cairo) it found a data protection law that may touch photographs taken in a customer’s home, and two sources that disagreed about the turnover at which sales tax registration begins. Neither was settled in the file; both became questions, and the plan was shaped so that it did not depend on the answers.

## How to write each rule

Every rule is recorded with the same six fields.

| Field | What to record |
|---|---|
| Name and number | the law or regulation, its number and year, and the article |
| What it says | one or two lines, in plain words, close to the text |
| Who enforces it | the authority, by name |
| Source and date | the address, the date of the page, and the date the rule took effect |
| What was read | **LAW TEXT** (the law itself; say if it is a translation), **OFFICIAL** (a page of the authority), **FIRM** (a law or accounting firm’s summary) or **OTHER** (a vendor, news or careers site) |
| Mark | FULL, PART, SUMMARY, WEAK or NOT FOUND, from the research rules |

1. **Never write “you may”, “you must”, “this is legal” or “this does not apply to you”.** Write “the law says”, “the authority’s page says”, “the firm’s summary says”.
2. Read the law itself where it can be opened, then the authority’s page, then a firm’s summary. Check that it has not been amended or replaced, and say how you checked.
3. **Where sources disagree, record both, write “conflict unresolved”, and make it a question.**
4. A rule you did not search for is a gap, not proof that no rule exists. Say which topics were not searched.
5. If {PLACE} has several layers (national, state or province, city, or a wider union), say which layer each rule belongs to.
6. If the business will sell into other countries, say so, cover {PLACE} first, and list the others as questions.

## What to find

Cover all nine. If one plainly does not touch the idea, say so in one line with the reason, and move on.

### 1. Starting to trade

The legal forms open to a very small firm (trading alone, a company of one person, a company with partners); for each, the minimum capital, published fees, time, and who may own it, including people who are not citizens. Registration, a business address, working from home, and any general licence. What the sources say about testing with a few customers before registering, if anything.

### 2. Tax and invoices

Income or profit tax for a very small firm and any simplified regime, with its limits and conditions; sales tax or value added tax, its rate, its registration threshold and whether this kind of product or service is named as taxed or exempt; invoices and receipts, including electronic ones; tax on services bought from abroad; records to be kept. Every threshold and rate with its date.

### 3. The people who do the work

Employees, part time workers and freelancers: how the sources separate them, and what they say happens if someone is wrongly called a freelancer. Written contracts, probation, hours, leave, minimum wage, ending a contract. Social insurance or pension contributions and their rates. Background checks: who may ask for one, who must apply, the fee. Work permits. Rules for family members or volunteers who help.

### 4. Loss, damage, injury and insurance

What the sources say a business owes when a customer’s property is lost or damaged, when someone is hurt, or when a product or advice is faulty; whether a contract may limit that; faulty product rules for goods. Insurance that is compulsory, and insurance that is sold for this kind of business, with published premiums if any.

### 5. Personal data and services abroad

The data protection law and its regulations: what counts as personal data and as sensitive data, consent, notices, registration or licences, breach notices, fees, penalties, and dates by which firms must comply. Children’s data. Photographs and recordings of people or private places. **Sending data to services in another country**, including software, hosting and artificial intelligence services: what the law says about it. Marketing messages: the consent the law describes, with R4’s findings.

### 6. Selling to customers

For consumers: information owed before a sale, prices and whether they must include tax, the language of terms, receipts, refunds, the right to change one’s mind, selling online or at a distance, selling at the door, deposits, subscriptions and automatic renewal, misleading advertising, reviews and paid recommendations. **For each right, say whether the source covers services as well as goods.** For firms as customers: written terms, late payment rules, public procurement, approved supplier rules.

### 7. Taking payment

What the sources say about collecting business money into a personal account, cash limits, card and wallet providers, holding customers’ money or deposits, storing card details, and paying suppliers abroad.

### 8. Names, trademarks and images

Registering a business name and a trademark: the office, the fee, the time, whether first use or registration counts. The public register, searched for the proposed name if a public search opens without signing up. Showing other firms’ names or logos, using customers’ pictures, and what the sources say about images made with artificial intelligence.

**The rights check.** *Practice, from one brand audit (grade E: one case).* Go through what the business already shows, or means to show, and record what is seen. A doubt becomes a question; it is never settled here.

| Look for | Record |
|---|---|
| Licensed characters, team or film names, another firm’s pattern or mark, on a product, a pack or a post | where it appears, and whether a written licence is on file |
| Stock patterns, pictures, music or typefaces, above all any still carrying a watermark | the source, and whether the licence bought covers this use |
| The name: the business name, the web address and handles, and the trade mark register | what was searched, where, on which day, and what was found. **This comes before any design work on a name** |
| Every person in a picture, children above all | whether a written consent is on file, and for which uses |
| Pictures made by an image model that show a product which does not exist | where they are shown, and whether they are labelled as concept |
| Internal jokes, working titles and file names showing in anything public | where; the owner takes them out, and no lawyer is needed |

### 9. Anything special to the trade or the place

The licence, inspection, qualification or standard that belongs to **this** trade: food, health, childcare, teaching, beauty, transport, building, travel, finance, legal work, alcohol, goods for children, electrical goods, imports, events. Local rules on street trading, signs, noise, premises. Religious or customary rules with legal force. Platform rules, if the idea depends on an app store or a marketplace.

## The questions for a lawyer and for an accountant

This list is the real output. Each question names the rule it comes from, asks one thing, and can be answered in a sentence or two. Give two lists, lawyer and accountant, under each of four headings:

| When | What belongs here |
|---|---|
| **A. Before the first customer** | anything that could make even a free or trial delivery a problem: licences, consent, data, damage; the name, before any design work on it; any borrowed character, pattern or picture, and consent for every person shown, before anything is public; liability and insurance, wherever the work can hurt someone or damage property; and, before the price is shown to anyone, whether sales tax applies and must be inside it |
| **B. Before the first paid sale** | the legal form, tax registration, receipts, terms, refunds, taking payment |
| **C. Before the first hire** | employee or freelancer, contributions, contracts, checks, liability for what a worker does |
| **D. Before growing** | thresholds that change the tax, trademark, wider insurance, data officer or licences, other cities or countries, licensing the method |

Mark with a star the **three questions** that could change the price, the offer or the way of working. Put conflicts between sources near the top of their heading.

*Example, replace:* “Is the registration threshold for value added tax 500,000, as one guide says, or was it cut to 250,000, as a news site reports? (Accountant, B; from the value added tax law, Article 16.)”

## Output shape

1. The short answer table, with the line “This file describes rules. It gives no legal or tax opinion.”
2. Sections 1 to 9, with tables and plain readings that say what each rule **touches** in this business, not what it allows.
3. A table of **every number a rule carries** (thresholds, rates, fees, days, dates), for `data/variables.json`.
4. The questions, A to D.
5. “What I could not find or verify”, including every topic not searched.
6. The final report.

## Questions to answer plainly

1. Which rule touches this business most closely, and what does it say?
2. Which licence or registration do the sources name for this trade, if any?
3. Which thresholds would the business meet first as it grows?
4. What do the sources say about data sent to services abroad?
5. What do they say a customer is owed when something goes wrong or they change their mind?
6. Where do the sources disagree?
7. Which three questions must be answered first?

## Final report under 200 words

End the file with a report of under 200 words: the rule that touches the business most, the three starred questions and who answers each, the conflicts left unresolved, and the most important topic not found or not searched.



---

<!-- file: briefs/R6_best_and_analogues.md -->

## File: `briefs/R6_best_and_analogues.md`

*Before you start: fill {IDEA}, {PLACE}, {FIRST_AREA} and {OUTPUT} from `work/01_decision_sheet.md`, then read `briefs/RESEARCH_RULES.md` whole.*

# R6. Who does this best anywhere, step by step, and what do look alike businesses in similar markets show?

**The idea:** {IDEA}
**The place:** {PLACE}, starting in {FIRST_AREA}
**Write to:** {OUTPUT} (normally `research/R6_best_and_analogues.md`)

## Why this study matters

Someone, somewhere, has probably already learned the hard parts. This study takes the best existing version apart until its delivery can be written as a recipe, then looks at similar businesses in markets closer to {PLACE}, then at the free tools that could replace the idea or help it. In the first run (Cairo) it gave the plan its unit of work (100 items in about five hours, from a US firm), its nearest priced look alike (in Dubai), and the one existing app whose terms plainly welcomed professionals. It also showed that no customer’s own account of the US firm’s home visit could be found, which kept the plan from leaning on its reputation.

## What to find

### 1. Choose the best one, and say why

Name up to three candidates anywhere in the world and choose **one** to study in depth. “Best” means the clearest evidence of customers paying and returning, and enough published to learn from; it does not mean the most famous or the best funded. Say in two lines why you chose it. If no firm does the whole job, choose the best at the hardest part and say so.

### 2. The best one in depth

| Topic | What to record |
|---|---|
| What it sells | every offer, what is included and what is not, in its own words, briefly |
| Prices | each price, unit, currency and date; what changed over time if older pages show it |
| Who is behind it | founders and their earlier work, when it started, funding, team size |
| Who does the work | employees or freelancers; the job advert’s duties and requirements; **what it pays them**, with the source of the figure |
| How it delivers | every step the customer sees and every step behind it, with times |
| Its terms | liability for loss or damage, cancellation, refunds, who owns the data or pictures, use of artificial intelligence, what the customer is made responsible for, what is not mentioned at all |
| What customers and journalists say | in their own words, one short phrase from each at most; praise and complaint; whether the writer paid, was given it free, or earns a commission |
| How it markets | channels, partners, referral scheme, what the founders say worked, public counts with dates |
| What went wrong | what the **founders themselves** say they got wrong, stopped or would do differently |

Help pages, terms, job adverts, app store listings and founder interviews hold more than the home page does. Its own claims about itself are marked WEAK as well as FULL. Look for the number behind a boast; if there is none, say so.

### 3. Look alike businesses in markets like the place

First say in one or two lines what makes a market **like** {PLACE} for this idea (income, culture, density, climate, language, household help, how people pay). Then find five to ten businesses in such markets that sell the same thing or do the same job.

| Name and city | What it sells | Price in its **local currency**, unit, date | Converted (my arithmetic) | How it differs from the idea | How it finds customers, if stated | Source and mark |
|---|---|---|---|---|---|---|

Search in the languages of those markets. Include at least one that closed or changed its model, if one can be found, and what was said about why.

### 4. Free or funded tools: a threat, a help, or both

Software, apps, templates, marketplaces and artificial intelligence services that do any part of the job, free or with investors’ money behind them. For each:

1. Is it available in {PLACE}, in the local language, and at what price there?
2. What does it do well enough that a customer might not pay for the idea?
3. **What do its terms say about commercial or professional use?** Quote the deciding phrase (one short phrase), with the date of the terms and the clause.
4. Does it have a plan for professionals who act for clients? What are its limits?
5. Who owns what is put in and what comes out? Can the customer take it away when they leave?
6. What does it do with customers’ data and pictures?

If the terms cannot be read, write “terms not read” and do not list the tool as usable. A tool that is popular is not for that reason allowed.

For a physical product or a shop, read “tools” as anything free or subsidised that competes or helps: a large retailer’s free version, a public scheme, a shared kitchen or workshop, a marketplace’s seller tools.

### 5. What a person or a business adds that the software does not

From customers, workers and journalists, not from sellers alone: the hours saved, judgement, trust, taste, being there, being answerable. If no one has written a comparison of the two, say NOT FOUND. If the evidence says software does the job well enough, say that plainly: it is the most useful thing this study can find.

### 6. How such firms earn after the first sale

Repeat purchases, refills, upkeep, subscriptions, larger packages, add ons, referrals paid by partners, commission, licences, training others. For each: an example firm, its price, and any published figure on how many customers buy again. If no one publishes one, say so.

## The plain answers

End with these five, each resting on facts already in the file.

**(a) The recipe.** The best one’s delivery as numbered steps from first contact to the second sale. **Every step has its source.** A step no source describes is written “NOT FOUND”; it is never filled in by common sense.

| Step | What happens | Time, if stated | Source | Mark |
|---|---|---|---|---|

**(b) What the best charges and pays at each step, and the margin that implies.** Give a margin only where both the price and the pay were found, and show the sum. Label it “my arithmetic, not stated by the firm” and list what it leaves out (travel, booking, software, tax). If either figure is missing, the margin is NOT FOUND.

**(c) Which existing tool its terms appear to allow on day one**, for paid work for customers, with the phrase quoted, the cost in {PLACE}, the limits, and what a customer should be told about it. If none qualifies, say so. Pass the terms to R5 as a question: this file reports words, it does not rule on them.

**(d) The three most instructive analogues**, and the one thing each teaches. At least one from section 3.

**(e) The mistakes**, as a table: the mistake, who said it, the source. Keep the founders’ own words apart from your reading of their terms or prices.

*Example, replace:* in the first run the best firm charged 295 US dollars for up to 100 items in five hours. One job advert, seen only in a search summary, gave 35 to 50 dollars an hour. The sum: 295 less 175 to 250 of labour leaves 45 to 120 dollars before travel, booking and software (derived, resting on a SUMMARY figure, not stated by the firm).

## Output shape

1. The short answer table.
2. Sections 1 to 6, with tables and plain readings.
3. The plain answers (a) to (e).
4. “What I could not find or verify”.
5. The final report.

## Questions to answer plainly

1. Who does this best, and what is the evidence that customers pay and return?
2. What are the steps of its delivery, and which steps are not published?
3. What does it charge, what does it pay its people, and what does that leave?
4. What do look alike businesses in markets like {PLACE} charge, in local currency?
5. Which tool is the greatest threat, and which could be used from day one under its own terms?
6. What does a person add that the software does not?
7. What do these firms sell after the first sale, and what do they say they got wrong?

## Final report under 200 words

End the file with a report of under 200 words: the best firm and its price, the margin if both figures were found, the most instructive look alike business with its price, the tool its terms appear to allow on day one, the most useful mistake, and the most important thing you could not find.



---

<!-- file: briefs/CHECK.md -->

## File: `briefs/CHECK.md`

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


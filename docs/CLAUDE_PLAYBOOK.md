# How the kit uses each capability of Claude

Claude does the reading, the sums, the drafting and the checking. You do the conversations, the sending, the deliveries and the deciding. The rules in `CLAUDE.md` hold for every capability below.

You need none of these in particular. The kit uses what your Claude has and says in one line what was weaker without the rest. Names and menus change, and some features depend on your plan. If what you see does not match this page, ask Claude: “How do I do this in the version I have?”

## At a glance

| Capability | What it does in the kit | Say | It must never touch |
|---|---|---|---|
| 1. Claude Code or Cowork in the folder | Runs the whole pipeline, writes the files, runs the calculators | “Run the marketing kit. My idea: … My place: …” | Customer details; anything public |
| 2. The fourteen skills | Fixed routines, called by name | “Use the count skill: test 3, shown 25, acted 3.” | A line after its result is known |
| 3. Helpers (subagents) | Six studies at once; checks by someone who did not write the work | “Run the six studies in parallel, then have each one checked.” | Sending, posting, merging |
| 4. Web search and reading | Every market fact, with its address and date | “Search in the language of my place as well as English.” | Logins, forms, purchases |
| 5. Vision | Reads a photograph of the product or a rival’s page | “What would a stranger say this is, in five seconds?” | A customer’s private picture |
| 6. Artifacts | The plan as one page for a phone | “Use the `plan-page` skill.” | Sharing without your word |
| 7. Projects on claude.ai | The kit as lasting knowledge, on the phone too | “Answer from the project files only.” | Customer details in a chat |
| 8. Claude in Chrome | Reads rivals’ public pages that need a real browser | “Read this price page and tell me what changed since R1.” | Messaging, posting, booking, signing in |
| 9. Scheduled tasks | The weekly count; the monthly refresh | “Every Monday, read the counts and draft one decision.” | Sending; changing a line |
| 10. The GitHub Action | Answers in issues and pull requests | “`@claude` does this change any number without a source?” | Merging; a public repository |
| 11. Connectors | Search, Drive, calendar and GitHub, where you have them | “Which connectors do you have here, and what is weaker without the others?” | Anything beyond the job you named |

---

## 1. Claude Code or Cowork in the folder

**What it does.** Claude works inside the kit’s folder. It reads `CLAUDE.md`, runs `PIPELINE.md` from step 0 to step 9, writes your work into `work/`, `research/`, `data/`, `docs/`, `PLAN.md` and `SCALE.md`, and runs the three calculators in `tools/`. This is the strongest way to use the kit.

**Say:**
* “Run the marketing kit. My idea: … My place: …”
* “What are the three things to do this week?”
* “Check every number in PLAN.md against data/variables.json and list what disagrees.”

**Never.** A customer’s name, phone, address or picture in any file. Your own work written into `templates/`, `knowledge/` or `examples/`.

## 2. The fourteen skills

**What they do.** A skill is a short written routine in `.claude/skills/`. Claude loads it when you name it or when your request matches its description.

| Skill | Use it for |
|---|---|
| `marketing-plan` | The whole run, from one sentence to the scale plan |
| `research-market` | The six studies and their check |
| `variables` | The one file of numbers, and any change to it |
| `test-card` | A test written before it runs |
| `count` | The day’s counts, read as go, stop or neither |
| `words` | Anything a customer will read |
| `plan-page` | The plan as a page for a phone |
| `scale-plan` | What happens after a test passes |
| `brand-audit` | What a running business shows the world: pictures, posts, colours, type, rights, taste |
| `marketing-audit` | The marketing of a running business, scored against the evidence |
| `marketing-ideas` | New ideas, screened and graded |
| `identity-brief` | A brief for a name, logo or packaging |
| `marketing-lens` | Any marketing question, with its evidence |
| `jobs-lens` | The edit: one person, one sentence, one screen |

**Say:** “Use the `test-card` skill for the message check.” “Use the `marketing-audit` skill. Here is what we do now.” “Use the `brand-audit` skill on this folder of posts.”

In a chat with no folder, skills can be added from the skills page of your Claude settings where your plan offers it. `START_HERE.md` names the file to upload.

**Never.** A skill never sends, never softens a result and never moves a line.

## 3. Helpers

**What they do.** Where Claude can start helpers, each takes one narrow job with a fresh memory and hands back only its result. The kit uses them twice:

* **Six researchers,** one for each brief in `briefs/`, at the same time.
* **Checkers,** who open the most load bearing claims of a study they did not write and correct it. With no helpers, the same Claude checks in a separate pass and says plainly that the check was not independent.

**Say:**
* “Run the six studies in parallel, one helper for each brief.”
* “Send a helper that has not seen PLAN.md being written to check it against the research.”

A helper knows only what it is told, so each gets its filled brief and `briefs/RESEARCH_RULES.md`. Helpers use up your plan’s allowance faster; “one after another” works too.

**Never.** Send, post, buy or merge. Check their own work.

## 4. Web search and reading

**What it does.** Finds and opens the pages behind every market number: rivals’ prices, wages, population counts, rules. Each fact is marked by how it was read.

**Say:** “Open the page itself. If you only saw the search summary, mark it SUMMARY. If the two disagree, the page wins.”

Without it, every market number has to come from you and stays *unknown* until it has a source.

**Never.** Log in, sign up, fill a form, buy or contact anyone. Send your private figures or a customer’s details to a site in a search or an address.

## 5. Vision

**What it does.** Claude can look at a photograph or a screenshot you give it and say what it sees. Here it reads your product or packaging as a stranger might, a rival’s page, menu or shelf label, or your own page on a phone.

**Say:**
* “Here is my product. Say what it is, who it seems to be for, and what is unclear.”
* “Here is a rival’s price list, photographed today. Add the prices to R1 with the date.”

Claude’s first look does not replace the message check with real people. It can misread small print and colour, so check any number it reads.

**Never.** A customer’s private picture, home, face or document, unless that customer has consented and a lawyer has cleared it.

## 6. Artifacts

**What it does.** Where your Claude can make one, an artifact is a page that opens from a link. The `plan-page` skill turns the plan into one page a phone can read. Without artifacts, the same page is a file you open yourself.

**Say:** “Use the `plan-page` skill. Keep every number as it is in PLAN.md.”

**Never.** A customer’s details, or anything you would not want seen if the link travelled. You decide who sees it.

## 7. Projects on claude.ai

**What it does.** A Project keeps files and instructions, so every chat in it begins with the same knowledge.

**Set it up once:**
1. Make a Project and name it after the business.
2. Add `PIPELINE.md`, the files in `knowledge/`, `briefs/` and `templates/`, and your own `PLAN.md` and `data/variables.json` when they exist. If space is short, begin with `PIPELINE.md`, `KNOWLEDGE.md`, `TEST_PROTOCOL.md`, `INDEX.md` and `MYTHS.md`.
3. Paste `CLAUDE.md` into the Project’s instructions.

**Say:** “Run the pipeline from the project files. My idea: … My place: …” Later: “Answer from the project files only.”

When `PLAN.md` or the variables change, replace the copy in the Project. An old copy gives old numbers.

**Never.** Paste a customer’s name, number or picture into a chat.

## 8. Claude in Chrome

**What it does.** Claude in your own browser, where you have the extension. The kit uses it only to read rivals’ public pages that will not open any other way.

**Say:** “Read this page. Compare it with research/R1_rivals.md. Report any change in price or offer with today’s date. Click nothing that sends, books, buys or signs in.”

If a page refuses, leave it and never work around the block. Keep the fact as SUMMARY if a search summary showed it, otherwise mark it NOT FOUND, and list the address to open yourself.

**Never.** Message anyone, post, follow, fill a form, book, buy or pose as a customer. The browser holds your own sign ins, so keep it to the pages you name.

## 9. Scheduled tasks

**What they do.** Where your Claude can run a request on a schedule, the kit has two uses:

* **The weekly count.** Claude reads the ledger against the written lines and drafts one decision for you.
* **The monthly refresh.** Claude opens the sources of the numbers that move, such as an exchange rate, a wage or a rival’s price, and lists what changed and what it moves in the plan. You approve the change.

**Say:**
* “Every Monday at nine, run tools/ledger.py, read each test against its line and draft one decision. Send nothing.”
* “On the first of each month, use the variables skill to check the numbers that move. Show me the changes before you make them.”

If you use GitHub, `.github/workflows/weekly_count.yml` opens a weekly issue with the counts and needs no Claude.

**Never.** Send a message, spend, or change a line while nobody is watching.

## 10. The GitHub Action

**What it does.** `.github/workflows/claude.yml` lets Claude answer when someone writes `@claude` in an issue or a pull request. It does nothing until you add your own API key as a repository secret. Use of that key is billed to you. The file says which of its settings were not confirmed: read it before you switch it on.

**Say, in an issue:**
* “`@claude` read this week’s counts against data/tests.json and say go, stop or neither.”
* “`@claude` does this pull request change any number without a source?”

**Never.** Merge. Run in a public repository that holds your plan. Paste the key into a chat or a file: add it yourself in the repository’s settings.

## 11. Connectors

**What they do.** A connector links your Claude account to another service you use.

**Connectors belong to each person’s own account and cannot be shipped inside a kit.** Whoever you send this to must connect their own. The kit uses whatever is connected and says what was weaker without the rest.

| Connector | What the kit does with it | Without it |
|---|---|---|
| Search | The six studies | Market numbers come from you, marked *unknown* until sourced |
| Drive | Reads a file you name; keeps a copy of the plan if you ask | You add the files yourself |
| Calendar | Adds test dates and the day each is judged | The dates stay in `data/tests.json` |
| GitHub | A private repository, one issue for each test | The folder holds the same cards |

**Say:**
* “Put the date each test is judged in my calendar, with no customer’s name.”
* “Make a private repository from this folder and open one issue for each test.”

**Never.** Read more than the job needs. Send, share or make public without your words naming it. Put a customer’s name, phone or address in an event, an issue or a shared file.

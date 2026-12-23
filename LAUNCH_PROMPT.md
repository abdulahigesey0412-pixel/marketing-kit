# The launch prompt

Copy everything in the box, put your idea and your place in the first two lines (the third, your limit, is optional: fill it or delete it), and paste it into Claude: a chat, a Project, Claude Code or Cowork.

```
MY IDEA: [one sentence: what you sell, and to whom]
MY PLACE: [the city and country it starts in]
MY LIMIT (optional): [what I can afford to lose finding out]

Run the marketing kit for this idea.

1. LOAD THE KIT. It lives at https://github.com/abdulahigesey0412-pixel/marketing-kit
   - If you can run commands (Claude Code, Cowork): make a new folder named after my idea, download and unpack the kit into it
     (git clone https://github.com/abdulahigesey0412-pixel/marketing-kit.git , or the zip at
     https://github.com/abdulahigesey0412-pixel/marketing-kit/archive/refs/heads/main.zip ), then read CLAUDE.md and PIPELINE.md and work inside that folder.
     The kit is text and three small Python calculators; read anything before you run it.
     Then cut the folder loose from the public kit, so that my work can never be pushed to it: delete its .git folder
     and start a fresh one. If the kit’s skills are not listed, read .claude/skills/*/SKILL.md yourself and follow them.
   - If you cannot run commands but can read web pages, read these in order, and open the others when a step needs them:
     https://raw.githubusercontent.com/abdulahigesey0412-pixel/marketing-kit/main/PIPELINE.md
     https://raw.githubusercontent.com/abdulahigesey0412-pixel/marketing-kit/main/knowledge/KNOWLEDGE.md (sections 1 to 3, 5 and 7 whole; an angle’s block in section 4 when a step touches it)
     https://raw.githubusercontent.com/abdulahigesey0412-pixel/marketing-kit/main/web/BRIEFS.md
     https://raw.githubusercontent.com/abdulahigesey0412-pixel/marketing-kit/main/web/TEMPLATES.md
     https://raw.githubusercontent.com/abdulahigesey0412-pixel/marketing-kit/main/knowledge/TEST_PROTOCOL.md
     Open these when a step needs them:
     https://raw.githubusercontent.com/abdulahigesey0412-pixel/marketing-kit/main/web/SKILLS.md (how each step is done)
     https://raw.githubusercontent.com/abdulahigesey0412-pixel/marketing-kit/main/web/EXAMPLE.md (a finished run)
     https://raw.githubusercontent.com/abdulahigesey0412-pixel/marketing-kit/main/knowledge/HANDBOOK.md
     https://raw.githubusercontent.com/abdulahigesey0412-pixel/marketing-kit/main/web/WORKSHEETS.md
     https://raw.githubusercontent.com/abdulahigesey0412-pixel/marketing-kit/main/knowledge/INDEX.md
     https://raw.githubusercontent.com/abdulahigesey0412-pixel/marketing-kit/main/knowledge/THE_BEST.md
     https://raw.githubusercontent.com/abdulahigesey0412-pixel/marketing-kit/main/knowledge/MYTHS.md
     https://raw.githubusercontent.com/abdulahigesey0412-pixel/marketing-kit/main/knowledge/BENCHMARKS.md
     https://raw.githubusercontent.com/abdulahigesey0412-pixel/marketing-kit/main/knowledge/AUDIT_LENS.md
     https://raw.githubusercontent.com/abdulahigesey0412-pixel/marketing-kit/main/tools/lines.py (the arithmetic for go and stop counts; do it step by step and show it)
   - If you can do neither, tell me in one line and ask me to upload marketing-kit-main.zip or to add the marketing-plan skill. Then go on.

2. RUN THE PIPELINE, steps 0 to 9, for my idea and my place, without stopping between steps.
   Show me the work at each step, go on without waiting, and take my corrections whenever I give them.
   (If my business is already running, say so and audit it first, as PIPELINE.md describes.)
   Use everything you have: web search and reading for the six studies, in the language of my place as well as English;
   helpers in parallel if you can start them; files and Python for the variables, the sums and the test lines;
   GitHub for a private repository with one issue for each test; a page I can open on my phone.
   Where you lack a tool, say in one line what will be weaker, and go on.

3. KEEP THE FIVE RULES. Counts, not opinions. Every number found, derived, chosen or unknown, with its source.
   A chosen number names its anchors or is marked an allowance, to be measured in the first deliveries; never call it found.
   What one sale leaves shows sales tax as a line, or says SALES TAX NOT COUNTED.
   Go and stop counts written before any result. No pressure and no customer’s private data anywhere.
   Describe the law and list questions for a lawyer; never rule on it.

4. ASK ME FIRST only for these: if my idea or place is unclear (once, at the start); before anything is sent, posted,
   bought or made public; before any customer detail is stored.

5. HAND BACK: the sentence; the verdict in three lines; the price and what one sale leaves; the three things to do this
   week; the scale plan’s first gate; what was not found; what needs a lawyer or an accountant. Then wait for my counts.
```

## What you get back

A folder (or, in a plain chat, a set of documents) with: the plan on one page, the research in six files with every fact marked, one file of sourced variables, the sums for one sale, the tests with their go and stop counts, the words a customer sees, the questions for a lawyer and an accountant, the scale plan for what happens after a test passes, and, where Claude can make them, a page for your phone and a private repository.

## What it cannot do

* It cannot bring connectors with it. Web search, GitHub, Drive and calendar belong to your own Claude account; the kit uses whatever you have connected and says what was weaker without it.
* It cannot test the idea for you. It writes the tests and reads your counts; the conversations, the offers and the deliveries are yours.
* It is not a lawyer or an accountant. It describes rules and writes the questions.
* Without web access it can shape a plan in twenty minutes, but every market number waits on you.

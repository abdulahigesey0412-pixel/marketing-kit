# Start here

**One prompt, your idea, and Claude builds the marketing plan: researched, costed, and ready to test.**

This kit holds everything Claude needs to do that: a checked marketing knowledge base, the method, six research briefs, the templates, three small calculators, and the skills that tie them together.

## Three ways to plug it in

| Where you use Claude | What to do |
|---|---|
| **Claude Code or Cowork** (Claude can run commands) | Open [`LAUNCH_PROMPT.md`](LAUNCH_PROMPT.md), copy the box, add your idea and place (and, if you like, what you can afford to lose finding out), paste. Claude downloads the kit and runs it. Or clone this repository, open the folder with Claude and say: “Run the marketing kit. My idea: … My place: …” If Claude does not list the skills, start a new session in the folder. |
| **A Claude chat with web access** | The same prompt. Claude reads the kit’s files by link and runs the pipeline in the chat |
| **A Claude Project, or the skills page** | For a Project: download the kit as a zip (the green Code button, then Download ZIP), unpack it, and add its files as project knowledge. For skills: upload `dist/marketing-plan-skill.zip` on your skills page (claude.ai/customize/skills); code execution has to be switched on for its calculators to run. Then say: “Run the marketing plan skill. My idea: … My place: …” |

## Before you paste

1. Turn on web search (and web reading, if your Claude lists it apart). The six studies depend on it; without it every market number waits on you.
2. If you want the private repository and the issues, connect GitHub, or have the `gh` tool signed in where Claude Code runs.
3. If you use the skill file, switch on code execution so the calculators can run.
4. Nothing else is needed. Drive and calendar are used only if you ask.

## What happens

1. Claude reads the knowledge base and tells you in three lines what it can and cannot do in your setup.
2. It writes your idea as one sentence, who pays, who must say yes first, and the three beliefs most likely to be wrong. It shows you each step and goes on; correct it whenever you like.
3. It runs six studies of your market: rivals, buyers, costs, routes to customers, rules, and the best version anywhere. Every fact is marked by how it was read.
4. It puts every number in one file, each marked found, derived, chosen or unknown. A chosen number with nothing found behind it is marked an allowance, to be measured in your first deliveries.
5. It writes the plan: the offer on one screen, the sums for one sale, the first thirty days, and what was left out on purpose.
6. It writes the tests, each with the count that means go and the count that means stop.
7. It writes the words a customer sees, how one sale is delivered and by which date, how the pictures are taken, and the questions for a lawyer and an accountant.
8. Where it can, it builds a page for your phone and a private repository with one issue for each test.
9. It writes the scale plan: what the business does after a test passes, each move with its own gate.
10. It hands back: the sentence; the verdict in three lines; the price and what one sale leaves; the three things to do this week; the scale plan’s first gate; what was not found; what needs a lawyer or an accountant.

If the business is already running, Claude audits it first: what it shows the world, then its marketing.

Then you run the tests, tell Claude the counts, and it reads them without softening.

## What is inside

| Folder | What it holds |
|---|---|
| [`PIPELINE.md`](PIPELINE.md) | The method |
| [`knowledge/`](knowledge/) | The knowledge base: 25 laws, the 30 best techniques, 49 problems with what to try, the handbook and worksheets, the test protocol, an audit lens, an idea engine, famous beliefs checked, benchmarks, a glossary |
| [`briefs/`](briefs/) | The rules of evidence, six research briefs and the check brief |
| [`templates/`](templates/) | The decision sheet, the plan, the variables, the tests, the scale plan, the documents, the page |
| [`tools/`](tools/) | Calculators for go and stop counts, for what one sale leaves, and for the ledger of counts |
| [`examples/closet-concierge/`](examples/closet-concierge/) | A worked example: the first plan the pipeline produced |
| [`.claude/skills/`](.claude/skills/) | Fourteen skills Claude can be asked for by name |
| [`docs/CLAUDE_PLAYBOOK.md`](docs/CLAUDE_PLAYBOOK.md) | How each capability of Claude is used |

## What to know before you rely on it

* The knowledge base is general evidence, graded by how sure it is. Of 917 claims opened at their sources, 639 were confirmed, 198 were overstated and corrected, 35 were wrong and removed or fixed, and 45 could not be checked.
* A plan from this kit is a plan to test, not a result. Nothing in it is true of your market until your own counts say so.
* Connectors (web search, GitHub, Drive, calendar) belong to your own Claude account and cannot be shipped in a kit. The kit uses what you have and says what was weaker without it.
* A citation such as (22 T2, A) names the field, the technique and the grade in the full study. `knowledge/SOURCES.md` lists the techniques and the studies behind each field.
* It describes laws and gives no legal or tax advice.

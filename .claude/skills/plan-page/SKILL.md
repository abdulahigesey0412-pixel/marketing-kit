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

# The tools

Three small calculators, one script for GitHub, and their tests. They need only Python 3, with nothing to install, and the calculators never go on the internet. Run every command from the top folder of the kit.

Every go and stop count is a decision rule written before the result, not a finding.

## 1. `lines.py`: the go and stop counts

It works out the interval behind each line of a test (the method is in `knowledge/TEST_PROTOCOL.md`).

| Command | What it answers |
|---|---|
| `python3 tools/lines.py interval X N` | Where the true rate probably lies, for X of N |
| `python3 tools/lines.py go N FLOOR` | The smallest count of N that clears FLOOR percent |
| `python3 tools/lines.py stop N FLOOR` | The largest count of N that shows the rate is below FLOOR percent |
| `python3 tools/lines.py zero N` | What 0 of N can and cannot show |
| `python3 tools/lines.py read X N --go G --stop S` | GO, STOP or NEITHER for a result against its written line |
| `python3 tools/lines.py two X1 N1 X2 N2` | Two versions compared |

Add `--json` to any of them for output a program can read.

```text
$ python3 tools/lines.py go 300 2
Go line at a 2.0 percent floor with 300 people: 12 of 300.
12 of 300
p~ = (12 + 2) / (300 + 4) = 14 / 304 = 0.0461
half width = 1.96 x sqrt(0.0461 x 0.9539 / 304) = 0.0236
interval: 2.2 to 7.0 percent
In plain words: the true rate is probably above 2.2 percent and below 7.0 percent.
One fewer, 11 of 300, gives a lower bound of 2.00 percent, which does not clear 2.0 by a tenth of a point.
A decision rule chosen by the study, not a finding.
```

```text
$ python3 tools/lines.py read 9 100 --go 10 --stop 4
Written line: go at 10 of 100, stop at 4 or fewer.
Result: 9 of 100. Reading: NEITHER.
p~ = (9 + 2) / (100 + 4) = 11 / 104 = 0.1058
half width = 1.96 x sqrt(0.1058 x 0.8942 / 104) = 0.0591
interval: 4.7 to 16.5 percent
In plain words: the true rate is probably above 4.7 percent and below 16.5 percent.
Between the lines: change one thing and rerun with fresh people.
A decision rule chosen by the study, not a finding.
```

## 2. `sums.py`: what one sale leaves

It has no money figures of its own. It reads the `sums` section of `data/variables.json`, which names the price and each cost line. `templates/variables.template.json` has the section ready to fill.

| A cost line gives | What it means |
|---|---|
| `"amount": X` | A fixed sum for each unit |
| `"amount": X, "per": N` | X ÷ N: a cost of the day or the batch, shared by the units in it |
| `"quantity": Q, "rate": R` | Q × R. Either may be a list, whose parts are multiplied |
| `"percent_of_price": P` | P percent of the price, such as a card fee |
| `"percent_of_price": P, "inside_price": true` | A sales tax already inside the price: price × P ÷ (100 + P) |
| `"plus_percent": S` | Added to any of these: S percent on top, such as an employer’s insurance |
| `"if_unknown": "warn"` | Added to any of these: while the value is unknown, leave the line out and say so at the end |

`"inside_price": false` is the same as leaving the key out: price × P ÷ 100. If the customer pays the tax on top of the price you wrote, it is not your cost, so leave the line out.

Each value is a number or a dotted path into the same file, such as `wages.middle`. If the path ends on an entry with a `value`, that value is used and its source is printed. Give each line a `label`, a `kind` and a `source`; the source may be left out only when a value it reads carries its own.

This is the closet concierge example that comes with the kit:

```text
$ python3 tools/sums.py --from examples/closet-concierge/data/variables.json
What one unit leaves: one visit of 100 pieces in Maadi, the careful middle case
Price: EGP 4,000.00, from price.visit_up_to_100_items_egp (chosen)

Costs for one unit:
  Labour, with the employer's social insurance: 5.333 x 55.29 x (1 + 18.75 / 100) = EGP 350.15
      derived. Source: R3 2.3 and section 8 (wage and hours); R5 section 2 (18.75 percent)
      value from visit.hours_on_site_100_items (derived; R3 section 8)
      value from wages_egp_per_hour.middle (derived; R3 2.3)
      value from wages_egp_per_hour.employer_social_insurance_percent (found; research/cairo/R5_rules_egypt.md section 2: employer 18.75 percent, employee 11 percent of monthly gross salary, capped at EGP 16,700 a month (Social Insurance Law 148 of 2019, via Chambers 2026))
  Taxi, round trip within Maadi: EGP 70.00
      derived. Source: R3 3.3
      value from travel_egp.round_trip_within_maadi (derived; R3 3.3)
  Redrawing, three attempts a piece: 100 x 3 x 1.87 = EGP 561.00
      derived. Source: R3 6.3 (price of one attempt); the three attempts are chosen
      value from visit.items_in_base_visit (found; R6 1.2: Indyx's unit; OpenCloset Dubai also prices 100 items)
      value from image_model.attempts_planned (chosen; a cautious allowance; to be replaced by the count from the five timed visits)
      value from image_model.egp_per_item_one_attempt (derived; R3 6.3)
  Kit, spread over 50 visits: EGP 136.70
      derived. Source: R3 8.3 and section 5
      value from equipment.kit_egp_per_visit_over_50_visits (derived; R3 8.3 and section 5 (Egyptian retailers' 2026 prices spread over 50 visits))

Total cost: EGP 1,117.85
Left: EGP 4,000.00 - EGP 1,117.85 = EGP 2,882.15 (72.1 percent of the price)
Break even price: EGP 1,117.85 (below it, each unit sold loses money).
Every figure comes from the file; check each against its source before relying on the sum.
```

Change a value to see what happens. The file itself is not changed.

```text
$ python3 tools/sums.py --from examples/closet-concierge/data/variables.json --set price.visit_up_to_100_items_egp=3000 --set wages_egp_per_hour.middle=80 | tail -6
Total cost: EGP 1,274.34
Left: EGP 3,000.00 - EGP 1,274.34 = EGP 1,725.66 (57.5 percent of the price)
Break even price: EGP 1,274.34 (below it, each unit sold loses money).
What if, not in the file: price.visit_up_to_100_items_egp=3000.
What if, not in the file: wages_egp_per_hour.middle=80.
Every other figure comes from the file; check each against its source before relying on the sum.
```

### Work done in batches, and values that are computed

When many units share one day, most of the answer depends on how full the day is. So let the tool work out what depends on the day. An entry in `data/variables.json` may carry a `formula`: an `op`, which is `+`, `-`, `*` or `/`, and `args`, a list of two or more numbers or paths. An arg may itself be an `op` with `args`. The formula is always used in place of a stored `value`, and a warning tells you when the two differ by more than a rounding.

A figure you had to choose with no found anchor is an allowance. Mark its entry `"kind": "chosen", "allowance": true`, and the report lists it under “To measure”.

Here is a small file for bikes repaired at offices, eight on a day. The figures only show the shape.

```json
{
  "price": {"first_offer": {"value": 30, "kind": "chosen", "source": "the anchors in R1"}},
  "day": {
    "bikes": {"value": 8, "kind": "chosen", "source": "R3 9"},
    "fixed_minutes": {"value": 60, "kind": "chosen", "allowance": true, "source": "no anchor found"},
    "travel": {"value": 12, "kind": "derived", "source": "R3 4", "formula": {"op": "*", "args": [30, "travel.per_km"]}}
  },
  "travel": {"per_km": {"value": 0.4, "kind": "found", "source": "R3 4"}},
  "work": {
    "minutes": {"value": 40, "kind": "chosen", "source": "R3 9"},
    "hours": {
      "value": 0.7917, "kind": "derived", "source": "R3 9",
      "formula": {"op": "/", "args": [
        {"op": "+", "args": ["work.minutes", {"op": "/", "args": ["day.fixed_minutes", "day.bikes"]}]},
        60]}
    }
  },
  "wages": {
    "middle": {"value": 9.03, "kind": "derived", "source": "R3 2"},
    "employer_percent": {"value": 23.75, "kind": "found", "source": "R3 2"}
  },
  "tax": {"sales_tax_percent": {"value": null, "kind": "unknown", "source": null}},
  "sums": {
    "unit": "one bike, on a day of several",
    "currency": "EUR",
    "price": "price.first_offer",
    "lines": [
      {"label": "Labour", "kind": "derived", "quantity": "work.hours", "rate": "wages.middle", "plus_percent": "wages.employer_percent"},
      {"label": "Travel", "kind": "derived", "amount": "day.travel", "per": "day.bikes"},
      {"label": "Sales tax inside the price", "kind": "found", "percent_of_price": "tax.sales_tax_percent", "inside_price": true, "if_unknown": "warn"}
    ]
  }
}
```

```text
$ python3 tools/sums.py --from data/variables.json
What one unit leaves: one bike, on a day of several
Price: EUR 30.00, from price.first_offer (chosen; the anchors in R1)

Costs for one unit:
  Labour (allowance): 0.791667 x 9.03 x (1 + 23.75 / 100) = EUR 8.85
      derived. Source: see the values below
      value from work.hours (derived; R3 9), computed: (40 + (60 / 8)) / 60 = 0.791667
      value from work.minutes (chosen; R3 9)
      value from day.fixed_minutes (chosen; allowance; no anchor found)
      value from day.bikes (chosen; R3 9)
      value from wages.middle (derived; R3 2)
      value from wages.employer_percent (found; R3 2)
  Travel: 12 / 8 = EUR 1.50
      derived. Source: see the values below
      value from day.travel (derived; R3 4), computed: 30 x 0.4 = 12
      value from travel.per_km (found; R3 4)
      value from day.bikes (chosen; R3 9)

Total cost: EUR 10.35
Left: EUR 30.00 - EUR 10.35 = EUR 19.65 (65.5 percent of the price)
Break even price: EUR 10.35 (below it, each unit sold loses money).
To measure (allowances, with no found anchor, to be measured in the first deliveries):
  Labour: day.fixed_minutes = 60
Every figure comes from the file; check each against its source before relying on the sum.
NOT COUNTED: Sales tax inside the price is unknown, so what is left is overstated
```

**What if only three bikes come?** The hours and the travel for each bike both change, because both read `day.bikes`.

```text
$ python3 tools/sums.py --from data/variables.json --set day.bikes=3 | grep -E "Labour|Travel|computed|Left|What if|NOT"
  Labour (allowance): 1 x 9.03 x (1 + 23.75 / 100) = EUR 11.17
      value from work.hours (derived; R3 9), computed: (40 + (60 / 3)) / 60 = 1
  Travel: 12 / 3 = EUR 4.00
      value from day.travel (derived; R3 4), computed: 30 x 0.4 = 12
Left: EUR 30.00 - EUR 15.17 = EUR 14.83 (49.4 percent of the price)
  Labour: day.fixed_minutes = 60
What if, not in the file: day.bikes=3.
NOT COUNTED: Sales tax inside the price is unknown, so what is left is overstated
```

Once the tax rate is known, the line counts and the warning goes.

```text
$ python3 tools/sums.py --from data/variables.json --set tax.sales_tax_percent=23 | grep -E "Sales tax|Left|NOT"
  Sales tax inside the price: EUR 30.00 x 23 / (100 + 23) = EUR 5.61
Left: EUR 30.00 - EUR 15.96 = EUR 14.04 (46.8 percent of the price)
```

### What it refuses

A what if on a path that no line reads would print the old answer as if it were new, so it stops and names what the sums do read. Here `travel.per_km` is no longer read, because the first change replaced the day’s whole travel.

```text
$ python3 tools/sums.py --from data/variables.json --set day.travel=20 --set travel.per_km=1
refused: --set travel.per_km: nothing in the sums reads this path, so the answer would not change. The price reads price.first_offer; Labour reads wages.employer_percent, work.hours, work.minutes, day.fixed_minutes, day.bikes, wages.middle; Travel reads day.travel, day.bikes; Sales tax inside the price reads tax.sales_tax_percent. Set one of those, or give the entry that depends on travel.per_km a formula that reads it.
```

If a value is null or marked unknown, the tool stops and names it, unless its line says `"if_unknown": "warn"`. It never guesses.

```text
$ python3 tools/sums.py --from examples/closet-concierge/data/variables.json --set travel_egp.round_trip_within_maadi=unknown
refused: travel_egp.round_trip_within_maadi is null or unknown in the file: research it, or give it with --set. No number has a default.
```

It also refuses formulas that go round in a circle, a `per` of zero or less, and a price of zero or less.

Add `--json` for output a program can read. It also holds the lists `not_counted`, `allowances` and `warnings`.

## 3. `ledger.py`: the running counts

`data/ledger.csv` holds one row for each batch counted: date, test, arm, shown, acted, note. The test column holds a line id from your own `data/tests.json`. Arm is `main`, or a version name when two versions run side by side.

**The ledger never holds a customer’s details.** The note says which route or change the batch used, never who. The tool refuses a phone number or an @ sign. It cannot recognise a name or a street, so keep those out yourself.

| Command | What it does |
|---|---|
| `python3 tools/ledger.py` | Prints the count, interval and reading for every line |
| `python3 tools/ledger.py --check` | Checks every row, and exits with an error on a bad one |
| `python3 tools/ledger.py add DATE TEST ARM SHOWN ACTED "NOTE"` | Checks one row and adds it |
| `python3 tools/ledger.py --json` | The counts as JSON |

* **GO:** the go count is reached.
* **STOP:** everyone planned has been shown, and the count is at or under the stop count.
* **NEITHER:** everyone planned has been shown, and the count is between the two.
* **IN PROGRESS:** not everyone has been shown yet.

A count for a line with no written go count is refused, because the line comes first. The runs below use a copy of `templates/tests.template.json`.

```text
$ python3 tools/ledger.py add 2027-01-04 3 main 60 7 "first batch by hand"
Added: 2027-01-04,3,main,60,7,first batch by hand
```

```text
$ python3 tools/ledger.py add 2027-01-11 2 main 10 3 "call 0100 123 4567"
refused: the note looks like it contains a phone number; no personal data in the ledger
```

```text
$ python3 tools/ledger.py --check
Ledger checked: 1 rows, no problems.
```

```text
$ python3 tools/ledger.py | sed -n '/^Test 3/,/^$/p'
Test 3, Hand carried offer: replies naming a next step, such as [a date, an order, a call]
  Line: go at 10 of 100; stop at 4 or fewer.
  Arm main: 7 of 60 (interval 5.5 to 22.6 percent). IN PROGRESS: 60 of 100 shown; 3 more actions needed for go, 40 people left to show.
```

In a fresh kit, before `data/tests.json` exists, the check still passes on an empty ledger:

```text
$ python3 tools/ledger.py --check
Ledger checked: 0 rows, no problems.
No tests are written yet: data/tests.json is missing or empty.
```

## 4. `setup_github.sh`: labels, milestones and one issue for each test

Run `bash tools/setup_github.sh` once, after your own private repository exists and has been pushed. It needs `gh`, signed in. It takes the milestones from the thirty day table in `PLAN.md`, or makes four plain weeks if there is none. It skips whatever already exists and stops if the repository is public.

## 5. The tests of the tools

```text
$ python3 -m unittest discover -s tools -p 'test_*.py'
............s....................................................
----------------------------------------------------------------------
Ran 65 tests in 0.301s

OK (skipped=1)
```

GitHub runs these and the ledger check on every push (`.github/workflows/ci.yml`).

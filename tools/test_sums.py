"""Checks for tools/sums.py: the worked closet example, refusals, --set and --json."""

import contextlib
import copy
import io
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import sums  # noqa: E402

TEMPLATE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                        "templates", "variables.template.json")

CLOSET = {
    "price": {"visit": {"value": 4000, "unit": "EGP", "kind": "chosen", "source": "the anchors in R1"}},
    "visit": {"hours": {"value": 5.333, "kind": "derived", "source": "R6 6"}, "pieces": {"value": 100}},
    "wages": {"middle": {"value": 55.29, "kind": "derived", "source": "R3 2.3"},
              "insurance_percent": {"value": 18.75, "kind": "found", "source": "R5"}},
    "travel": {"taxi": {"value": 70, "kind": "derived", "source": "R3 3.3"}},
    "image": {"attempts": 3, "each": {"value": 1.871, "kind": "derived", "source": "R3 6.3"}},
    "kit": {"value": 136.7, "kind": "derived", "source": "R3 8.3"},
    "sums": {
        "unit": "one visit of 100 pieces", "currency": "EGP", "price": "price.visit",
        "lines": [
            {"label": "Labour", "kind": "derived", "source": "R3 2.3", "quantity": "visit.hours",
             "rate": "wages.middle", "plus_percent": "wages.insurance_percent"},
            {"label": "Taxi", "kind": "derived", "source": "R3 3.3", "amount": "travel.taxi"},
            {"label": "Redrawing", "kind": "derived", "source": "R3 6.3",
             "quantity": ["visit.pieces", "image.attempts"], "rate": "image.each"},
            {"label": "Kit", "kind": "derived", "amount": "kit"},
        ],
    },
}


class Case(unittest.TestCase):
    def setUp(self):
        self.raw = copy.deepcopy(CLOSET)

    def run_tool(self, *args):
        """Returns (exit code or message, printed text)."""
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "variables.json")
            text = json.dumps(self.raw)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
            out, code = io.StringIO(), 0
            with contextlib.redirect_stdout(out):
                try:
                    sums.main(["--from", path] + list(args))
                except SystemExit as exc:
                    code = exc.code
            with open(path, encoding="utf-8") as fh:
                self.assertEqual(fh.read(), text, "the file must never change")
        return code, out.getvalue()

    def refused(self, *words, args=()):
        code, out = self.run_tool(*args)
        self.assertEqual(out, "")
        self.assertIn("refused", str(code))
        for word in words:
            self.assertIn(word, str(code))


class Closet(Case):
    def test_left_and_break_even(self):
        res = sums.compute(self.raw)
        self.assertAlmostEqual(res["left"], 2882, delta=1)
        self.assertAlmostEqual(res["left_percent"], 72.0, delta=0.1)
        self.assertAlmostEqual(res["total_cost"] + res["left"], 4000)
        self.assertAlmostEqual(res["break_even_price"], res["total_cost"])

    def test_text_shows_arithmetic_and_source(self):
        code, out = self.run_tool()
        self.assertEqual(code, 0)
        for text in ("5.333 x 55.29 x (1 + 18.75 / 100) = EGP 350.15", "100 x 3 x 1.871 = EGP 561.30",
                     "Source: R3 6.3", "Total cost:", "Break even price:"):
            self.assertIn(text, out)

    def test_json(self):
        code, out = self.run_tool("--json")
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertAlmostEqual(data["left"], 2882, delta=1)
        self.assertEqual([l["label"] for l in data["lines"]], ["Labour", "Taxi", "Redrawing", "Kit"])


class Shapes(Case):
    def test_percent_of_price_and_break_even(self):
        self.raw["sums"]["lines"] = [
            {"label": "Cost", "amount": 60, "source": "a quote"},
            {"label": "Fee", "percent_of_price": 10, "plus_percent": 20, "source": "the fee page"}]
        self.raw["sums"]["price"] = 100
        res = sums.compute(self.raw)
        self.assertAlmostEqual(res["left"], 28)
        self.raw["sums"]["price"] = res["break_even_price"]
        self.assertAlmostEqual(sums.compute(self.raw)["left"], 0)

    def test_no_break_even_when_fees_take_it_all(self):
        self.raw["sums"]["lines"] = [{"label": "Fee", "percent_of_price": 100, "source": "x"}]
        self.assertIsNone(sums.compute(self.raw)["break_even_price"])
        self.assertIn("Break even price: none", self.run_tool()[1])

    def test_formula_object_and_list_path(self):
        self.raw["sums"]["lines"] = [
            {"label": "A", "formula": {"quantity": 2, "rate": "travel.taxi"}},
            {"label": "B", "amount": "sums.extra.1", "source": "x"}]
        self.raw["sums"]["extra"] = [1, 5]
        self.assertAlmostEqual(sums.compute(self.raw)["total_cost"], 145)

    def test_two_costs_in_one_line_is_an_error(self):
        self.raw["sums"]["lines"][1]["percent_of_price"] = 3
        self.assertIn("more than one cost", str(self.run_tool()[0]))


class Refusals(Case):
    def test_null_value(self):
        self.raw["wages"]["middle"]["value"] = None
        self.refused("wages.middle")

    def test_absent_value(self):
        del self.raw["travel"]["taxi"]
        self.refused("travel.taxi")

    def test_marked_unknown_even_with_a_figure(self):
        self.raw["wages"]["middle"]["kind"] = "unknown"
        self.refused("wages.middle", "unknown")
        self.raw["sums"]["lines"][0]["rate"] = "wages.middle.value"
        self.refused("wages.middle", "unknown")

    def test_the_word_unknown(self):
        self.raw["image"]["attempts"] = "unknown"
        self.refused("image.attempts")

    def test_unknown_line(self):
        self.raw["sums"]["lines"][1]["kind"] = "unknown"
        self.refused("Taxi")

    def test_no_source_anywhere(self):
        self.raw["sums"]["lines"][1] = {"label": "Taxi", "amount": 70}
        self.refused("Taxi", "no source")

    def test_missing_section_price_and_currency(self):
        for key in ("price", "currency", "lines"):
            with self.subTest(key=key):
                self.raw = copy.deepcopy(CLOSET)
                del self.raw["sums"][key]
                self.refused("sums." + key)
        self.raw = {}
        self.refused("sums")

    def test_price_must_be_above_zero(self):
        self.raw["price"]["visit"]["value"] = 0
        self.assertIn("above zero", str(self.run_tool()[0]))


class WhatIf(Case):
    def test_set_with_and_without_value(self):
        for path in ("price.visit", "price.visit.value", "sums.price"):
            with self.subTest(path=path):
                code, out = self.run_tool("--set", path + "=3500", "--json")
                self.assertEqual(code, 0)
                self.assertAlmostEqual(json.loads(out)["left"], 2382, delta=1)

    def test_repeated_and_named_in_the_report(self):
        code, out = self.run_tool("--set", "travel.taxi=0", "--set", "image.attempts=1")
        self.assertEqual(code, 0)
        self.assertIn("What if, not in the file: travel.taxi=0.", out)
        self.assertIn("100 x 1 x 1.871", out)

    def test_set_fills_an_unknown(self):
        self.raw["travel"]["taxi"] = {"value": None, "kind": "unknown", "source": None}
        self.refused("travel.taxi")
        code, out = self.run_tool("--set", "travel.taxi=70", "--json")
        self.assertEqual(code, 0)
        self.assertAlmostEqual(json.loads(out)["left"], 2882, delta=1)

    def test_set_to_null_is_refused(self):
        self.refused("travel.taxi", args=("--set", "travel.taxi=null"))

    def test_bad_sets(self):
        for item in ("travel.taxi", "travel.taxi=cheap", "travel.taxi=nan", "travel=5", "travel.bus=5"):
            with self.subTest(item=item):
                self.assertNotEqual(self.run_tool("--set", item)[0], 0)


BIKES = {
    "price": {"first_offer": {"value": 30, "kind": "chosen", "source": "the anchors in R1"}},
    "day": {"bikes": {"value": 8, "kind": "chosen", "source": "R3 9"},
            "fixed_minutes": {"value": 60, "kind": "chosen", "allowance": True, "source": "no anchor found"},
            "travel": {"kind": "derived", "source": "R3 4", "formula": {"op": "*", "args": [30, "travel.per_km"]}}},
    "work": {"minutes": {"value": 40, "kind": "chosen", "source": "R3 9"},
             "hours": {"value": 0.7917, "kind": "derived", "source": "R3 9", "formula": {
                 "op": "/", "args": [{"op": "+", "args": ["work.minutes", {
                     "op": "/", "args": ["day.fixed_minutes", "day.bikes"]}]}, 60]}}},
    "travel": {"per_km": {"value": 0.4, "kind": "found", "source": "R3 4"}},
    "wage": {"value": 9.03, "kind": "derived", "source": "R3 2"},
    "tax": {"value": None, "kind": "unknown", "source": None},
    "note": {"value": 5, "kind": "found", "source": "read by nothing"},
    "sums": {"unit": "one bike", "currency": "EUR", "price": "price.first_offer", "lines": [
        {"label": "Labour", "kind": "derived", "quantity": "work.hours", "rate": "wage", "plus_percent": 23.75},
        {"label": "Travel", "kind": "derived", "amount": "day.travel", "per": "day.bikes"},
        {"label": "Sales tax", "kind": "found", "percent_of_price": "tax", "inside_price": True,
         "if_unknown": "warn"}]},
}


class Batch(Case):
    def setUp(self):
        self.raw = copy.deepcopy(BIKES)

    def result(self, *sets):
        args = [a for s in sets for a in ("--set", s)]
        code, out = self.run_tool("--json", *args)
        self.assertEqual(code, 0)
        return json.loads(out)

    def test_set_flows_through_formula_and_per(self):
        res = self.result()
        self.assertAlmostEqual(res["lines"][0]["amount"], 47.5 / 60 * 9.03 * 1.2375)
        self.assertAlmostEqual(res["lines"][1]["amount"], 1.5)
        res = self.result("day.bikes=3")
        self.assertAlmostEqual(res["lines"][0]["amount"], 1.0 * 9.03 * 1.2375)
        self.assertAlmostEqual(res["lines"][1]["amount"], 4)
        self.assertEqual(res["warnings"], [])
        self.assertAlmostEqual(self.result("travel.per_km.value=0.8")["lines"][1]["amount"], 3)

    def test_arithmetic_is_shown(self):
        out = self.run_tool()[1]
        self.assertIn("computed: (40 + (60 / 8)) / 60 = 0.791667", out)
        self.assertIn("Travel: 12 / 8 = EUR 1.50", out)
        self.assertNotIn("WARNING", out)

    def test_set_on_a_computed_value_wins_and_its_inputs_are_then_unread(self):
        for path in ("work.hours", "work.hours.value", "day.travel", "day.travel.value"):
            self.result(path + "=2")
        self.assertAlmostEqual(self.result("work.hours=2")["lines"][0]["amount"], 2 * 9.03 * 1.2375)
        self.refused("work.minutes", args=("--set", "work.hours=2", "--set", "work.minutes=50"))

    def test_set_on_a_number_written_in_place(self):
        self.assertAlmostEqual(self.result("sums.lines.1.per=4")["lines"][1]["amount"], 3)
        self.assertAlmostEqual(self.result("day.travel.formula.args.0=60")["lines"][1]["amount"], 3)

    def test_set_on_an_unread_path(self):
        self.refused("--set note", "Labour reads work.hours", "The price reads price.first_offer",
                     args=("--set", "note.value=9"))

    def test_stored_value_that_disagrees(self):
        self.raw["work"]["hours"]["value"] = 0.9
        self.assertIn("work.hours stores 0.9 but its formula gives 0.791667", self.result()["warnings"][0])
        self.assertAlmostEqual(self.result()["lines"][0]["amount"], 47.5 / 60 * 9.03 * 1.2375)
        self.raw["work"]["hours"]["value"] = None
        self.assertEqual(self.result()["warnings"], [])

    def test_circular_formula(self):
        self.raw["travel"]["per_km"]["formula"] = {"op": "/", "args": ["day.travel", 30]}
        self.refused("circular formula", "day.travel -> travel.per_km -> day.travel")

    def test_bad_formulas(self):
        for f in ({"op": "^", "args": [1, 2]}, {"op": "+", "args": [1]}, {"op": "/", "args": [1, 0]}, "3 x 4",
                  {"op": "+", "args": [1, "no.such"]}, {"op": "+", "args": [1, None]}):
            with self.subTest(f=f):
                self.raw["day"]["travel"]["formula"] = f
                self.refused("day.travel" if "no.such" not in str(f) else "no.such")

    def test_tax_inside_and_outside_the_price(self):
        res = self.result("tax=23")
        self.assertAlmostEqual(res["lines"][2]["amount"], 30 * 23 / 123)
        self.assertEqual(res["lines"][2]["arithmetic"], "EUR 30.00 x 23 / (100 + 23) = EUR 5.61")
        self.assertEqual(res["not_counted"], [])
        again = self.result("tax=23", "price.first_offer=%r" % res["break_even_price"])
        self.assertAlmostEqual(again["left"], 0)
        self.raw["sums"]["lines"][2]["inside_price"] = False
        self.assertAlmostEqual(self.result("tax=23")["lines"][2]["amount"], 6.9)

    def test_warn_if_unknown(self):
        code, out = self.run_tool()
        self.assertEqual(code, 0)
        self.assertEqual(out.splitlines()[-1],
                         "NOT COUNTED: Sales tax is unknown, so what is left is overstated")
        self.assertEqual(self.result()["not_counted"], ["Sales tax"])
        self.raw["sums"]["lines"][2]["kind"] = "unknown"
        self.assertEqual(self.result("tax=23")["not_counted"], ["Sales tax"])
        del self.raw["sums"]["lines"][2]["if_unknown"]
        self.refused("Sales tax")
        del self.raw["sums"]["lines"][2]["kind"]
        self.refused("tax")

    def test_warn_does_not_hide_a_wrong_path(self):
        self.raw["sums"]["lines"][2]["percent_of_price"] = "taxes"
        self.refused("taxes")

    def test_per_must_be_above_zero(self):
        for n in ("0", "-2"):
            self.refused("Travel", "above zero", args=("--set", "sums.lines.1.per=" + n))
        self.refused("day.bikes", args=("--set", "day.bikes=unknown"))

    def test_keys_that_would_be_ignored(self):
        for key, bad in (("per", 2), ("inside_price", True), ("if_unknown", "skip")):
            with self.subTest(key=key):
                self.raw = copy.deepcopy(BIKES)
                self.raw["sums"]["lines"][0][key] = bad
                self.refused("Labour", key)

    def test_allowances(self):
        out = self.run_tool()[1]
        self.assertIn("  Labour (allowance): ", out)
        self.assertIn("day.fixed_minutes (chosen; allowance; no anchor found)", out)
        self.assertIn("To measure", out)
        self.assertIn("  Labour: day.fixed_minutes = 60\n", out)
        self.assertNotIn("Travel (allowance)", out)
        self.assertEqual(self.result()["allowances"], [{"label": "Labour", "path": "day.fixed_minutes", "value": 60}])
        self.raw["day"]["fixed_minutes"]["kind"] = "found"
        res = self.result()
        self.assertEqual(res["allowances"], [])
        self.assertIn("day.fixed_minutes", res["warnings"][0])


EXAMPLE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "examples", "closet-concierge", "data", "variables.json")


@unittest.skipUnless(os.path.exists(EXAMPLE), "the closet example is not there")
class ShippedExample(unittest.TestCase):
    def test_left(self):
        with open(EXAMPLE, encoding="utf-8") as fh:
            self.assertAlmostEqual(sums.compute(json.load(fh))["left"], 2882, delta=1)


@unittest.skipUnless(os.path.exists(TEMPLATE), "templates/variables.template.json is not there")
class Template(Case):
    def setUp(self):
        with open(TEMPLATE, encoding="utf-8") as fh:
            self.raw = json.load(fh)

    def test_blank_is_refused_and_filled_runs(self):
        self.refused("null or unknown")
        for name, group in self.raw.items():
            for entry in group.values() if name != "sums" else []:
                if isinstance(entry, dict) and "value" in entry and entry["value"] is None:
                    entry.update(value=2, kind="found")
        code, out = self.run_tool("--json")
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertEqual(len(data["lines"]) + len(data["not_counted"]), len(self.raw["sums"]["lines"]))


if __name__ == "__main__":
    unittest.main()

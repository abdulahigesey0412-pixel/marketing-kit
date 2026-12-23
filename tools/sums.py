#!/usr/bin/env python3
"""What one unit sold leaves, for any business.

There are NO built in money figures. Every number comes from one sourced file,
data/variables.json, read with --from. A section named "sums" in that file says
what one unit is, what it sells for and what it costs, line by line:

    "sums": {
      "unit": "one visit of 100 pieces",
      "currency": "EGP",
      "price": "price.first_offer",
      "lines": [
        {"label": "Labour", "kind": "derived", "source": "R3 2.3",
         "quantity": "visit.hours", "rate": "wages.middle",
         "plus_percent": "wages.employer_cost_percent"},
        {"label": "Taxi, both ways", "amount": "travel.round_trip",
         "kind": "derived", "source": "R3 3.3"},
        {"label": "Redrawing", "quantity": [100, "image.attempts"],
         "rate": "image.cost_per_item", "kind": "derived", "source": "R3 6.3"},
        {"label": "Card fee", "percent_of_price": "payment.fee_percent",
         "kind": "found", "source": "R3 7"}
      ]
    }

Each line is one of:
    "amount": X                       a fixed sum for each unit
    "amount": X, "per": N             X / N (a day's travel over the units in a day)
    "quantity": Q, "rate": R          Q x R (also written "formula": {"quantity": Q, "rate": R})
    "percent_of_price": P             P percent of the price (a card fee, a commission)
    "percent_of_price": P, "inside_price": true
                                      a tax already inside the price: price x P / (100 + P)
and may add "plus_percent": S, which adds S percent on top (an employer's
insurance share, a tax on a cost). Q and R may be lists; their parts are multiplied.
A line may also carry "if_unknown": "warn": while its value is null or unknown
the line is left out, and the report ends with NOT COUNTED and its label.

Every value is either a number or a dotted path into the same file
("wages.middle", "sums.lines.0.amount"). A path that ends on an object with a
"value" key yields that value, and its "source" is printed beside it. A value
that is null, the word "unknown", or marked "kind": "unknown" stops the tool,
which names it: no number is ever guessed. A line's "source" may be left out only
when a value it reads carries a source of its own.

An entry may be computed. Its formula is used in place of any stored value, so
a change to an input flows through, and a stored value that disagrees is reported:
    "hours_per_unit": {"kind": "derived", "source": "R3 9",
      "formula": {"op": "/", "args": [{"op": "+", "args": [40, "day.fixed_minutes_each"]}, 60]}}
The op is + - * or /, worked from left to right; each arg is a number, a path or
another {"op", "args"}.

An entry with "kind": "chosen" and "allowance": true is a figure with no found
anchor. It is marked in the report and listed at the end under "To measure".

    python3 tools/sums.py --from data/variables.json
    python3 tools/sums.py --from data/variables.json --set price.first_offer=3500
    python3 tools/sums.py --from data/variables.json --json

--set PATH=VALUE changes one value for a what if (the file is not changed); it
may be repeated. A path that no line and no price reads, directly or through a
formula, is refused, since changing it would change nothing. The break even price
is the price at which nothing is left: the fixed lines divided by (1 minus the
percent of price lines).

Standard library only. No network.
"""

import argparse
import copy
import json
import math
import sys
from decimal import Decimal


class Missing(ValueError):
    """A value the sum needs is null, unknown or absent."""


class Unknown(Missing):
    """The value is there, but null or marked unknown. "if_unknown": "warn" lets a line go on past this."""


class Refused(ValueError):
    """The file or the command asks for something that would mislead or cannot be worked out."""


def money(x, cur):
    return "%s %s" % (cur, format(round(x, 2), ",.2f"))


def num(x):
    """Show a number without trailing zeros: 5.333, 55.29, 100."""
    return format(x, ",.6f").rstrip("0").rstrip(".")


def _step(node, part, path):
    if isinstance(node, dict):
        if part not in node:
            raise Missing("%s: no such entry in the file (stopped at %r)" % (path, part))
        return node[part]
    if isinstance(node, list):
        if part.isdigit() and int(part) < len(node):
            return node[int(part)]
    raise Missing("%s: no such entry in the file (stopped at %r)" % (path, part))


def is_unknown(x):
    return x is None or (isinstance(x, str) and x.strip().lower() == "unknown")


def is_number(x):
    return not isinstance(x, bool) and isinstance(x, (int, float)) and math.isfinite(x)


def marked(entry, kind):
    return str(entry.get("kind", "")).strip().lower() == kind


def is_allowance(entry):
    return entry.get("allowance") is True and (marked(entry, "chosen") or marked(entry, "what if"))


def find(raw, path):
    """Return (tidy path, what is there). "wages.middle.value" is read as "wages.middle", so its mark still counts."""
    parts = path.split(".")
    node = raw
    for i, part in enumerate(parts):
        if i and i == len(parts) - 1 and part == "value" and isinstance(node, dict) \
                and ("value" in node or "formula" in node):
            return ".".join(parts[:-1]), node
        node = _step(node, part, path)
    return path, node


OPS = {"+": " + ", "-": " - ", "*": " x ", "/": " / "}


def check_formula(f, where):
    if not isinstance(f, dict) or f.get("op") not in list(OPS):
        raise Refused("%s: a formula needs \"op\", one of + - * /, and \"args\"" % where)
    if not isinstance(f.get("args"), list) or len(f["args"]) < 2:
        raise Refused("%s: a formula needs \"args\", a list of two or more numbers or paths" % where)


class Reader:
    """Reads and computes values from the file, and remembers what it met on the way."""

    def __init__(self, raw, set_paths=()):
        self.raw = raw
        self.set_paths = set(set_paths)
        self.warnings = []

    # What a spec reads, worked out before any value is needed.

    def reads(self, spec, where):
        """Every place a spec reads, in order, through formulas. Refuses absent paths and circles."""
        seen = []
        self._walk(spec, where, seen, [])
        return seen

    def _walk(self, spec, where, seen, stack):
        if where not in seen:
            seen.append(where)
        if isinstance(spec, list):
            for i, part in enumerate(spec):
                self._walk(part, "%s.%d" % (where, i), seen, stack)
        elif isinstance(spec, dict):
            if "formula" in spec:
                self._walk_formula(spec["formula"], where + ".formula", seen, stack)
            elif "op" in spec:
                self._walk_formula(spec, where, seen, stack)
            elif "value" in spec:
                self._walk(spec["value"], where, seen, stack)
        elif isinstance(spec, str) and not is_unknown(spec):
            path, node = find(self.raw, spec)
            if path in stack:
                raise Refused("circular formula: %s" % " -> ".join(stack[stack.index(path):] + [path]))
            if path in seen:
                return
            seen.append(path)
            if isinstance(node, dict) and "formula" in node:
                self._walk_formula(node["formula"], path + ".formula", seen, stack + [path])

    def _walk_formula(self, f, where, seen, stack):
        check_formula(f, where)
        for i, arg in enumerate(f["args"]):
            self._walk(arg, "%s.args.%d" % (where, i), seen, stack)

    # The values themselves.

    def warn(self, text):
        if text not in self.warnings:
            self.warnings.append(text)

    def formula(self, f, where):
        """Returns (number, arithmetic, notes, sourced)."""
        check_formula(f, where)
        total, shown, notes, sourced = None, [], [], False
        for i, arg in enumerate(f["args"]):
            nested = isinstance(arg, dict) and "op" in arg
            if nested:
                v, text, n, s = self.formula(arg, "%s.args.%d" % (where, i))
                text = "(%s)" % text
            else:
                v, n, s = self.value(arg, "%s.args.%d" % (where, i))
                text = num(v)
            shown.append(text)
            notes.extend(n)
            sourced = sourced or s
            if total is None:
                total = v
            elif f["op"] == "+":
                total += v
            elif f["op"] == "-":
                total -= v
            elif f["op"] == "*":
                total *= v
            elif v == 0:
                raise Refused("%s divides by zero (%s)" % (where, OPS["/"].join(shown)))
            else:
                total /= v
        if not math.isfinite(total):
            raise Refused("%s does not give a finite number" % where)
        return total, OPS[f["op"]].join(shown), notes, sourced

    def entry(self, node, path):
        """Read an object with a "value" or a "formula". Returns (number, notes, sourced)."""
        bits = [str(b) for b in (node.get("kind"), "allowance" if is_allowance(node) else None,
                                 node.get("source")) if b]
        note = "%s (%s)" % (path, "; ".join(bits)) if bits else path
        if node.get("allowance") and not is_allowance(node):
            self.warn("%s is marked as an allowance but its kind is not chosen, so it is not listed to measure" % path)
        if "formula" in node:
            v, text, notes, sourced = self.formula(node["formula"], path)
            if marked(node, "unknown"):
                self.warn("%s is marked unknown but its formula could be worked out; the computed %s is used"
                          % (path, num(v)))
            self.compare(node.get("value"), v, path)
            return v, ["%s, computed: %s = %s" % (note, text, num(v))] + notes, sourced or bool(node.get("source"))
        if marked(node, "unknown"):
            raise Unknown("%s is marked unknown in the file (%s)" % (path, node.get("source") or "no source given"))
        if "value" not in node:
            raise Missing("%s is an object with no value" % path)
        return self.plain(node["value"], path), [note], bool(node.get("source"))

    def compare(self, stored, computed, path):
        """Warn when a stored value differs from the computed one by more than its own rounding."""
        if not is_number(stored) or self.set_paths & set(self.reads(path, "")):
            return  # nothing stored, or a what if is meant to change it
        half_last_place = 0.5 * 10.0 ** Decimal(repr(stored)).normalize().as_tuple().exponent
        if isinstance(stored, int) or stored == int(stored):
            half_last_place = 0.5
        if abs(stored - computed) > half_last_place + 1e-9 * max(1.0, abs(computed)):
            self.warn("%s stores %s but its formula gives %s; the computed figure is used, so correct the stored one"
                      % (path, num(stored), num(computed)))

    def plain(self, x, path):
        if is_unknown(x):
            raise Unknown("%s is null or unknown in the file: research it, or give it with --set" % path)
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            raise Missing("%s is not one number (it is %r); point at a single figure" % (path, x))
        if not math.isfinite(x):
            raise Missing("%s is not a finite number" % path)
        return float(x)

    def value(self, spec, where):
        """Read a number, a dotted path or an object. Returns (number, notes, sourced)."""
        if is_unknown(spec):
            raise Unknown("%s is null or unknown: research it, or give it with --set" % where)
        if isinstance(spec, str):
            path, node = find(self.raw, spec)
            if isinstance(node, dict):
                return self.entry(node, path)
            return self.plain(node, path), [path], False
        if isinstance(spec, dict) and "op" in spec:
            v, text, notes, sourced = self.formula(spec, where)
            return v, ["%s = %s" % (text, num(v))] + notes, sourced
        if isinstance(spec, dict) and "formula" in spec:
            return self.entry(spec, where)
        if isinstance(spec, dict) and "value" in spec:
            if marked(spec, "unknown"):
                raise Unknown("%s is marked unknown: research it, or give it with --set" % where)
            v, notes, sourced = self.value(spec["value"], where)
            if spec.get("source"):
                notes, sourced = notes + [str(spec["source"])], True
            return v, notes, sourced
        if not is_number(spec):
            raise Missing("%s: cannot read %r as a number or a path" % (where, spec))
        return float(spec), [], False

    def factors(self, spec, where):
        """Multiply one spec or a list of them. Returns (product, factors shown, notes, sourced)."""
        parts = spec if isinstance(spec, list) else [spec]
        if not parts:
            raise Missing("%s is an empty list" % where)
        total, shown, notes, sourced = 1.0, [], [], False
        for part in parts:
            v, n, s = self.value(part, where)
            shown.append(num(v))
            total *= v
            notes.extend(n)
            sourced = sourced or s
        return total, shown, notes, sourced


def apply_sets(raw, sets):
    """Returns (a changed copy of the file, the tidy paths that were set)."""
    raw, changed = copy.deepcopy(raw), []
    for item in sets or []:
        if "=" not in item:
            raise ValueError("--set needs PATH=VALUE, got %r" % item)
        path, text = item.split("=", 1)
        path, text = path.strip(), text.strip()
        if text.lower() in ("null", "none", "unknown"):
            new = None
        else:
            try:
                new = float(text)
            except ValueError:
                raise ValueError("--set %s: %r is not a number" % (path, text))
            if not math.isfinite(new):
                raise ValueError("--set %s: %r is not a finite number" % (path, text))
        path = find(raw, path)[0]  # PATH.value means the same as PATH
        changed.append(path)
        parts = path.split(".")
        node = raw
        for part in parts[:-1]:
            node = _step(node, part, path)
        last = parts[-1]
        target = _step(node, last, path)
        if isinstance(target, dict):
            if "value" not in target and "formula" not in target:
                raise ValueError("--set %s: this is a group of entries, not one value" % path)
            target["value"] = new
            target.pop("formula", None)  # the figure given takes the place of the computed one
            # An entry marked unknown now has a figure, so its old mark must go too.
            target["kind"] = "what if"
            target["source"] = "set on the command line for a what if"
        elif isinstance(target, list):
            raise ValueError("--set %s: this is a list, not one value" % path)
        else:
            node[int(last) if isinstance(node, list) else last] = new
    return raw, changed


def line_specs(line, where):
    """Every value a line holds, as (the value, where it is written)."""
    found = [(line[k], "%s.%s" % (where, k)) for k in ("amount", "per", "percent_of_price", "plus_percent")
             if k in line]
    inner = line.get("formula") if isinstance(line.get("formula"), dict) else None
    place = where + ".formula" if inner is not None else where
    inner = inner if inner is not None else line
    return found + [(inner[k], "%s.%s" % (place, k)) for k in ("quantity", "rate") if k in inner]


def check_sets(set_paths, readers):
    """Refuse a what if on a path that nothing reads: it would print the old answer as if it were new."""
    for path in set_paths:
        if any(path in paths for _, paths in readers):
            continue
        listed = []
        for label, paths in readers:
            named = [p for p in paths if not p.startswith("sums.") and ".formula.args." not in p]
            listed.append("%s reads %s" % (label, ", ".join(named) or "only numbers written in sums"))
        raise Refused("--set %s: nothing in the sums reads this path, so the answer would not change. %s. "
                      "Set one of those, or give the entry that depends on %s a formula that reads it"
                      % (path, "; ".join(listed), path))


def line_cost(reader, line, where, price, cur):
    """Returns (amount, percent share of the price, arithmetic, notes)."""
    if marked(line, "unknown"):
        raise Unknown("%s is marked unknown: research it before the sum can run" % where)
    formula = line.get("formula") if isinstance(line.get("formula"), dict) else line
    share = 0.0
    if "percent_of_price" in line:
        pct, notes, sourced = reader.value(line["percent_of_price"], where + " percent_of_price")
        if line.get("inside_price"):
            if pct < 0:
                raise Refused("%s: a tax inside the price must be zero or more (got %s percent)" % (where, num(pct)))
            share = 100 * pct / (100 + pct)
            arith = "%s x %s / (100 + %s)" % (money(price, cur), num(pct), num(pct))
        else:
            share = pct
            arith = "%s percent of %s" % (num(pct), money(price, cur))
        base = price * share / 100
    elif "amount" in line:
        base, notes, sourced = reader.value(line["amount"], where + " amount")
        arith = money(base, cur)
        if "per" in line:
            per, pn, _ = reader.value(line["per"], where + " per")
            if per <= 0:
                raise Refused("%s: \"per\" must be above zero (got %s)" % (where, num(per)))
            arith = "%s / %s" % (num(base), num(per))
            base, notes = base / per, notes + pn
    else:
        q, qs, qn, q_sourced = reader.factors(formula["quantity"], where + " quantity")
        r, rs, rn, r_sourced = reader.factors(formula["rate"], where + " rate")
        base, notes, sourced = q * r, qn + rn, q_sourced or r_sourced
        arith = " x ".join(qs + rs)
    if not line.get("source") and not sourced:
        raise Missing("%s has no source: every line names where its number came from" % where)
    amount = base
    if "plus_percent" in line:
        plus, pn, _ = reader.value(line["plus_percent"], where + " plus_percent")
        notes = notes + pn
        amount = base * (1 + plus / 100)
        arith = "%s x (1 + %s / 100)" % ("(%s)" % arith if "percent_of_price" in line or "per" in line else arith,
                                         num(plus))
        share = share * (1 + plus / 100)
    if arith != money(amount, cur):
        arith += " = %s" % money(amount, cur)
    return amount, share, arith, list(dict.fromkeys(notes))


def check_shape(line, where):
    """Refuse a line that gives no cost, two costs, or a key that would be ignored."""
    formula = line.get("formula") if isinstance(line.get("formula"), dict) else line
    shapes = [k for k in ("amount", "percent_of_price") if k in line]
    if "quantity" in formula or "rate" in formula:
        shapes.append("quantity with rate")
    if len(shapes) > 1:
        raise ValueError("%s gives more than one cost (%s); split it into separate lines"
                         % (where, ", ".join(shapes)))
    if not shapes or (shapes == ["quantity with rate"] and not ("quantity" in formula and "rate" in formula)):
        raise Missing("%s needs \"amount\", \"quantity\" with \"rate\", or \"percent_of_price\"" % where)
    if "per" in line and "amount" not in line:
        raise Refused("%s: \"per\" goes only with \"amount\"" % where)
    if "inside_price" in line and ("percent_of_price" not in line or not isinstance(line["inside_price"], bool)):
        raise Refused("%s: \"inside_price\" is true or false and goes only with \"percent_of_price\"" % where)
    if line.get("if_unknown") not in (None, "warn"):
        raise Refused("%s: \"if_unknown\" can only be \"warn\"" % where)


def compute(raw, set_paths=()):
    if not isinstance(raw, dict) or not isinstance(raw.get("sums"), dict):
        raise Missing("the file has no \"sums\" section; see the top of tools/sums.py for its shape")
    s = raw["sums"]
    cur = s.get("currency")
    if not isinstance(cur, str) or not cur.strip():
        raise Missing("sums.currency is missing: write the currency, for example \"EGP\" or \"USD\"")
    if "price" not in s:
        raise Missing("sums.price is missing")
    lines = s.get("lines")
    if not isinstance(lines, list) or not lines:
        raise Missing("sums.lines is missing or empty")

    # First the shape: what each line reads, before any value is needed.
    reader = Reader(raw, set_paths)
    readers, places = [("The price", reader.reads(s["price"], "sums.price"))], []
    for i, line in enumerate(lines):
        where = "sums.lines.%d" % i
        if not isinstance(line, dict):
            raise Missing("%s is not an object" % where)
        label = str(line.get("label") or where)
        named = "%s (%s)" % (where, label)
        check_shape(line, named)
        paths = []
        for spec, place in line_specs(line, where):
            paths.extend(p for p in reader.reads(spec, place) if p not in paths)
        readers.append((label, paths))
        places.append((line, label, named))
    check_sets(set_paths, readers)

    # Then the sum.
    price, price_notes, _ = reader.value(s["price"], "sums.price")
    if price <= 0:
        raise ValueError("the price must be above zero (got %s)" % num(price))
    out, not_counted, fixed, pct_total = [], [], 0.0, 0.0
    allowances = []

    def note_allowances(label, paths, line=None):
        mine = []
        if line is not None and is_allowance(line):
            mine.append({"label": label, "path": None, "value": None})
        for path in paths:
            node = find(raw, path)[1]
            if isinstance(node, dict) and is_allowance(node):
                try:
                    v = reader.value(path, path)[0]
                except Unknown:
                    v = None
                mine.append({"label": label, "path": path, "value": v})
        allowances.extend(mine)
        return mine

    note_allowances(*readers[0])
    for (line, label, named), (_, paths) in zip(places, readers[1:]):
        mine = note_allowances(label, paths, line)
        try:
            amount, share, arith, notes = line_cost(reader, line, named, price, cur)
        except Unknown:
            if line.get("if_unknown") != "warn":
                raise
            not_counted.append(label)
            continue
        if share:
            pct_total += share
        else:
            fixed += amount
        out.append({"label": label, "amount": amount, "arithmetic": arith,
                    "kind": line.get("kind") or "not marked", "source": line.get("source") or "see the values below",
                    "values_from": notes, "allowance": bool(mine)})

    total = sum(l["amount"] for l in out)
    left = price - total
    break_even = fixed / (1 - pct_total / 100) if pct_total < 100 else None
    return {
        "unit": s.get("unit") or "one unit",
        "currency": cur,
        "price": price,
        "price_from": price_notes or ["a number written in sums.price"],
        "lines": out,
        "total_cost": total,
        "left": left,
        "left_percent": left / price * 100,
        "break_even_price": break_even,
        "not_counted": not_counted,
        "allowances": allowances,
        "warnings": reader.warnings,
    }


def report(res):
    cur = res["currency"]
    out = ["What one unit leaves: %s" % res["unit"],
           "Price: %s, from %s" % (money(res["price"], cur), "; ".join(res["price_from"])),
           "", "Costs for one unit:"]
    for l in res["lines"]:
        out.append("  %s%s: %s" % (l["label"], " (allowance)" if l["allowance"] else "", l["arithmetic"]))
        out.append("      %s. Source: %s" % (l["kind"], l["source"]))
        for n in l["values_from"]:
            out.append("      value from %s" % n)
    out.append("")
    out.append("Total cost: %s" % money(res["total_cost"], cur))
    out.append("Left: %s - %s = %s (%s percent of the price)"
               % (money(res["price"], cur), money(res["total_cost"], cur), money(res["left"], cur),
                  "%.1f" % res["left_percent"]))
    if res["break_even_price"] is None:
        out.append("Break even price: none; the percent of price lines take the whole price.")
    else:
        out.append("Break even price: %s (below it, each unit sold loses money)." % money(res["break_even_price"], cur))
    chosen = [l["label"] for l in res["lines"] if str(l["kind"]).lower() == "chosen"]
    if chosen:
        out.append("Chosen, not found (to be tested): " + ", ".join(chosen) + ".")
    if res["allowances"]:
        out.append("To measure (allowances, with no found anchor, to be measured in the first deliveries):")
        for a in res["allowances"]:
            figure = " = %s" % num(a["value"]) if a["value"] is not None else ""
            out.append("  %s%s" % (a["label"], ": %s%s" % (a["path"], figure) if a["path"] else ""))
    for item in res.get("what_if", []):
        out.append("What if, not in the file: %s." % item)
    out.append("Every other figure comes from the file;" if res.get("what_if") else "Every figure comes from the file;")
    out[-1] += (" check each against its source before relying on the sum.")
    out.extend("WARNING: %s." % w for w in res["warnings"])
    out.extend("NOT COUNTED: %s is unknown, so what is left is overstated" % label for label in res["not_counted"])
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description="What one unit sold leaves, from the sums section of data/variables.json.")
    p.add_argument("--from", dest="from_file", default="data/variables.json",
                   help="the variables file (default data/variables.json)")
    p.add_argument("--set", action="append", metavar="PATH=VALUE",
                   help="change one value for a what if; may be repeated; the file is not changed")
    p.add_argument("--json", action="store_true", help="print JSON instead of plain text")
    args = p.parse_args(argv)
    try:
        with open(args.from_file, encoding="utf-8") as fh:
            raw = json.load(fh)
        raw, set_paths = apply_sets(raw, args.set)
        res = compute(raw, set_paths)
        res["what_if"] = [item.strip() for item in args.set or []]
    except Missing as exc:
        sys.exit("refused: %s. No number has a default." % exc)
    except Refused as exc:
        sys.exit("refused: %s." % exc)
    except (ValueError, OSError) as exc:
        sys.exit("error: %s" % exc)
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print("\n".join(report(res)))


if __name__ == "__main__":
    main()

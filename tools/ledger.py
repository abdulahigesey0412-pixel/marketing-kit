#!/usr/bin/env python3
"""The ledger reader: running counts for every test, read against its written line.

Reads data/ledger.csv (date, test, arm, shown, acted, note) and data/tests.json
(your tests and their go and stop counts) and prints, for each line, the
running count, its interval and its reading: GO, STOP, NEITHER or IN PROGRESS.

The ledger never holds personal data. A note with a phone number or an @ sign is
refused. A batch for a line whose go count is not written yet is refused too: the
line comes before the result. Before data/tests.json exists there is nothing to
read against, so an empty ledger passes and any row is a problem.

    python3 tools/ledger.py              print the counts
    python3 tools/ledger.py --check      only check the ledger; exit 1 on any bad row
    python3 tools/ledger.py --json       the counts as JSON
    python3 tools/ledger.py add 2027-01-04 3 main 25 3 "first batch by hand"
                                         check one row and append it

Standard library only. No network.
"""

import argparse
import csv
import datetime
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import lines  # noqa: E402

HEADER = ["date", "test", "arm", "shown", "acted", "note"]
PHONE = re.compile(r"\+?\d[\d\s().\-]{5,}\d")


def note_problem(note):
    if "@" in note:
        return "the note contains an @ sign (an email or a handle); no personal data in the ledger"
    for m in PHONE.finditer(note):
        if len(re.sub(r"\D", "", m.group())) >= 7:
            return "the note looks like it contains a phone number; no personal data in the ledger"
    return None


def load_tests(path):
    if not os.path.exists(path):
        return {"tests": []}, {}
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    if not isinstance(data, dict) or not isinstance(data.get("tests"), list):
        raise ValueError("%s has no list named tests" % path)
    index = {}
    for test in data["tests"]:
        for line in test.get("lines", []):
            if "id" not in line:
                raise ValueError("a line of the test %r in %s has no id" % (test.get("name"), path))
            line["id"] = str(line["id"])
            if line["id"] in index:
                raise ValueError("the line id %r appears twice in %s" % (line["id"], path))
            index[line["id"]] = dict(line, test_name=test.get("name", ""))
    return data, index


def is_count(x):
    return isinstance(x, int) and not isinstance(x, bool) and x >= 0


def line_written(line):
    """A line can be read only when its planned number and its go count are both written."""
    n, go, stop = line.get("n_planned"), line.get("go"), line.get("stop")
    return is_count(n) and n > 0 and is_count(go) and (stop is None or is_count(stop))


def read_rows(path):
    with open(path, encoding="utf-8", newline="") as fh:
        kept = [(i, ln) for i, ln in enumerate(fh, start=1) if ln.strip() and not ln.lstrip().startswith("#")]
    if not kept:
        return None, [], ["no header row found"]
    header_line_no, header_line = kept[0]
    header = next(csv.reader([header_line]))
    errors = []
    if [h.strip() for h in header] != HEADER:
        errors.append("line %d: header must be %s" % (header_line_no, ",".join(HEADER)))
    rows = []
    for line_no, text in kept[1:]:
        fields = next(csv.reader(io.StringIO(text)))
        rows.append((line_no, fields))
    return header, rows, errors


def check_row(fields, index):
    if len(fields) != len(HEADER):
        return None, "expected %d columns, found %d" % (len(HEADER), len(fields))
    row = dict(zip(HEADER, [f.strip() for f in fields]))
    try:
        datetime.date.fromisoformat(row["date"])
    except ValueError:
        return None, "date must be written YYYY-MM-DD (got %r)" % row["date"]
    if not index:
        return None, "no tests are written yet; make data/tests.json before counting anything"
    if row["test"] not in index:
        return None, "unknown test %r; use a line id from data/tests.json" % row["test"]
    if not line_written(index[row["test"]]):
        return None, "test %s has no written line yet; write its planned number and go count first" % row["test"]
    if not row["arm"]:
        return None, "arm is empty; write main if there is one version"
    try:
        row["shown"] = int(row["shown"])
        row["acted"] = int(row["acted"])
    except ValueError:
        return None, "shown and acted must be whole numbers"
    if row["shown"] < 0 or row["acted"] < 0:
        return None, "shown and acted cannot be negative"
    if row["acted"] > row["shown"]:
        return None, "acted (%d) is more than shown (%d)" % (row["acted"], row["shown"])
    problem = note_problem(row["note"])
    if not problem and note_problem(row["arm"]):
        problem = note_problem(row["arm"]).replace("the note", "the arm")
    if not problem and ("\n" in row["note"] or "\r" in row["note"]):
        problem = "the note must be one line"
    if problem:
        return None, problem
    return row, None


def collect(ledger_path, tests_path):
    data, index = load_tests(tests_path)
    header, rows, errors = read_rows(ledger_path)
    good = []
    for line_no, fields in rows:
        row, problem = check_row(fields, index)
        if problem:
            errors.append("line %d: %s" % (line_no, problem))
        else:
            good.append(row)
    return data, index, good, errors


def reading_for(line, shown, acted):
    n, go, stop = line["n_planned"], line["go"], line.get("stop")
    if acted >= go:
        verdict = "GO"
        detail = "%d reached the go count of %d" % (acted, go)
        if shown < n:
            detail += " before all %d were shown; more cannot lower it" % n
    elif shown >= n:
        if stop is not None and acted <= stop:
            verdict, detail = "STOP", "%d is at or under the stop count of %d" % (acted, stop)
        else:
            verdict, detail = "NEITHER", "between the lines: change one thing, rerun with fresh people"
        if shown > n:
            detail += " (note: %d shown, more than the %d planned; the line was written for %d)" % (shown, n, n)
    else:
        verdict = "IN PROGRESS"
        need = go - acted
        left = n - shown
        if need > left:
            detail = "%d of %d shown; go can no longer be reached (needs %d more from %d left)" % (shown, n, need, left)
        else:
            detail = "%d of %d shown; %d more actions needed for go, %d people left to show" % (shown, n, need, left)
    if line.get("also_required"):
        detail += "; also required: " + line["also_required"]
    return verdict, detail


def summarise(data, good):
    totals = {}
    for row in good:
        key = (row["test"], row["arm"])
        t = totals.setdefault(key, {"shown": 0, "acted": 0, "rows": 0})
        t["shown"] += row["shown"]
        t["acted"] += row["acted"]
        t["rows"] += 1
    out = []
    for test in data["tests"]:
        for line in test.get("lines", []):
            arms = sorted(a for (tid, a) in totals if tid == line["id"])
            entry = {"id": line["id"], "test": test.get("name", ""), "action": line.get("action", ""),
                     "n_planned": line.get("n_planned"), "go": line.get("go"), "stop": line.get("stop"),
                     "written": line_written(line),
                     "floor_percent": line.get("floor_percent"), "arms": []}
            for arm in arms:
                t = totals[(line["id"], arm)]
                a = {"arm": arm, "shown": t["shown"], "acted": t["acted"], "rows": t["rows"]}
                if t["shown"] > 0:
                    iv = lines.interval(t["acted"], t["shown"])
                    a["lower_pct"], a["upper_pct"] = iv["lower_pct"], iv["upper_pct"]
                a["reading"], a["detail"] = reading_for(line, t["shown"], t["acted"])
                entry["arms"].append(a)
            if len(arms) == 2:
                (x1, n1), (x2, n2) = [(totals[(line["id"], a)]["acted"], totals[(line["id"], a)]["shown"]) for a in arms]
                if n1 and n2:
                    entry["two_arms"] = lines.two_arms(x1, n1, x2, n2)
            out.append(entry)
    return out


def print_text(summary):
    print("Running counts against the written lines")
    print("")
    if not summary:
        print("No tests are written yet: data/tests.json is missing or empty.")
        print("")
    for e in summary:
        if not e["written"]:
            print("Test %s, %s: %s" % (e["id"], e["test"], e["action"]))
            print("  Line: not written yet. Write it before anyone is asked.")
            print("")
            continue
        if e["stop"] is None:
            stop = "no stop line"
        elif e["stop"] == 0:
            stop = "stop at 0"
        else:
            stop = "stop at %d or fewer" % e["stop"]
        print("Test %s, %s: %s" % (e["id"], e["test"], e["action"]))
        print("  Line: go at %d of %d; %s." % (e["go"], e["n_planned"], stop))
        if not e["arms"]:
            print("  No rows yet.")
        for a in e["arms"]:
            if a["shown"]:
                print("  Arm %s: %d of %d (interval %.1f to %.1f percent). %s: %s."
                      % (a["arm"], a["acted"], a["shown"], a["lower_pct"], a["upper_pct"], a["reading"], a["detail"]))
            else:
                print("  Arm %s: nobody shown yet." % a["arm"])
        if "two_arms" in e:
            t = e["two_arms"]
            print("  Two arms: difference %.1f points (Newcombe %.1f to %.1f); two arm rule %s."
                  % (t["difference_points"], t["newcombe_low_points"], t["newcombe_high_points"],
                     "met" if t["two_arm_go"] else "not met"))
        print("")
    print(lines.DISCLAIMER)


def cmd_add(args):
    _, index = load_tests(args.tests)
    fields = [args.date, args.test, args.arm, str(args.shown), str(args.acted), args.note]
    row, problem = check_row(fields, index)
    if problem:
        sys.exit("refused: " + problem)
    header, _, errors = read_rows(args.ledger)
    if errors:
        sys.exit("refused: the ledger itself has a problem: " + "; ".join(errors))
    with open(args.ledger, encoding="utf-8", newline="") as fh:
        ends_clean = fh.read().endswith("\n")
    with open(args.ledger, "a", encoding="utf-8", newline="") as fh:
        if not ends_clean:
            fh.write("\n")
        csv.writer(fh, lineterminator="\n").writerow(fields)
    print("Added: " + ",".join(fields))


def main(argv=None):
    try:
        run(argv)
    except (ValueError, OSError) as exc:
        sys.exit("error: %s" % exc)


def run(argv=None):
    p = argparse.ArgumentParser(description="Running counts for each test against its written line.")
    # The data is the person's own work, so it lives in the folder they are working in, not beside this script
    # (inside an uploaded skill, the script's own folder is the skill, which must never hold anyone's counts).
    p.add_argument("--ledger", default=os.path.join(os.getcwd(), "data", "ledger.csv"))
    p.add_argument("--tests", default=os.path.join(os.getcwd(), "data", "tests.json"))
    p.add_argument("--check", action="store_true", help="check every row; exit 1 on a bad row or a forbidden note")
    p.add_argument("--json", action="store_true", help="print JSON")
    sub = p.add_subparsers(dest="cmd")
    a = sub.add_parser("add", help="check one row and append it to the ledger")
    a.add_argument("date"); a.add_argument("test"); a.add_argument("arm")
    a.add_argument("shown", type=int); a.add_argument("acted", type=int)
    a.add_argument("note", nargs="?", default="")
    args = p.parse_args(argv)

    if not os.path.exists(args.ledger):
        # A first run in a fresh folder: make the ledger with its header, so there is something to read and add to.
        os.makedirs(os.path.dirname(os.path.abspath(args.ledger)), exist_ok=True)
        with open(args.ledger, "w", encoding="utf-8", newline="") as fh:
            fh.write(",".join(HEADER) + "\n")

    if args.cmd == "add":
        cmd_add(args)
        return

    data, index, good, errors = collect(args.ledger, args.tests)
    if errors:
        for e in errors:
            print("ledger problem: " + e, file=sys.stderr)
    if args.check:
        if errors:
            sys.exit(1)
        print("Ledger checked: %d rows, no problems." % len(good))
        if not index:
            print("No tests are written yet: data/tests.json is missing or empty.")
        return
    summary = summarise(data, good)
    if args.json:
        print(json.dumps({"lines": summary, "problems": errors, "note": lines.DISCLAIMER}, indent=2, ensure_ascii=False))
    else:
        print_text(summary)
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()

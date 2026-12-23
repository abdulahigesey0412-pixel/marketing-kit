#!/usr/bin/env python3
"""The line calculator: the arithmetic behind every go, stop and neither line.

It uses the adjusted Wald interval in its "plus four" form, as the test protocol
does:

    p~ = (x + 2) / (n + 4)
    half width = 1.96 * sqrt(p~ * (1 - p~) / (n + 4))
    interval = p~ minus to p~ plus the half width, kept between 0 and 100 percent

and the rule of three for a count of zero: the true rate is probably under 3 / n.

Go when the lower bound clears the floor by at least a tenth of a point (a count
that only equals the floor, or clears it by less than a tenth, takes the next
count up). Stop when the upper bound sits at least a tenth of a point below the
floor (the same margin, mirrored; it reproduces the protocol's "stop at 4 or
fewer of 300" at a 4 percent floor, where 5 of 300 reaches 3.99).

Standard library only. No network. Every line printed is a decision rule chosen
by the study, not a finding.

Examples:
    python3 tools/lines.py interval 12 300
    python3 tools/lines.py go 300 2
    python3 tools/lines.py stop 300 4
    python3 tools/lines.py zero 40
    python3 tools/lines.py read 9 100 --go 10 --stop 4
    python3 tools/lines.py two 40 200 20 200
    python3 tools/lines.py interval 6 12 --json
"""

import argparse
import json
import math
import sys
from decimal import Decimal, ROUND_HALF_UP

Z = 1.96
MARGIN = 0.1  # a tenth of a percentage point
DISCLAIMER = "A decision rule chosen by the study, not a finding."


# ---------------------------------------------------------------- rounding

def r(value, places):
    """Round half up, as people round by hand (74.45 -> 74.5)."""
    q = Decimal(1).scaleb(-places)
    return float(Decimal(repr(round(value, 9))).quantize(q, rounding=ROUND_HALF_UP))


def pct(fraction):
    """A fraction as a percent rounded to one decimal."""
    return r(fraction * 100, 1)


def fmt_p(value):
    """Three decimals, or four when the fourth matters (0.3125)."""
    four = r(value, 4)
    if r(four, 3) == four:
        return "%.3f" % four
    return "%.4f" % four


def fmt_pct(value):
    return "%.1f" % value


# ---------------------------------------------------------------- core sums

def interval(x, n):
    """Adjusted Wald (plus four) interval for x of n. Returns a dict."""
    if n <= 0 or x < 0 or x > n:
        raise ValueError("need 0 <= x <= n and n > 0 (got x=%s, n=%s)" % (x, n))
    p = (x + 2) / (n + 4)
    half = Z * math.sqrt(p * (1 - p) / (n + 4))
    lo = max(0.0, p - half)
    hi = min(1.0, p + half)
    return {
        "x": x, "n": n,
        "p_tilde": p, "half_width": half,
        "lower": lo, "upper": hi,
        "lower_pct": pct(lo), "upper_pct": pct(hi),
        "lower_pct_raw": lo * 100, "upper_pct_raw": hi * 100,
    }


def clears_go(x, n, floor):
    return interval(x, n)["lower_pct_raw"] - floor >= MARGIN - 1e-9


def clears_stop(x, n, floor):
    return floor - interval(x, n)["upper_pct_raw"] >= MARGIN - 1e-9


def go_count(n, floor):
    """Smallest x of n whose lower bound clears floor percent. None if none."""
    for x in range(0, n + 1):
        if clears_go(x, n, floor):
            return x
    return None


def stop_count(n, floor):
    """Largest x of n whose upper bound sits below floor percent. None if none."""
    best = None
    for x in range(0, n + 1):
        if clears_stop(x, n, floor):
            best = x
        else:
            break
    return best


def rule_of_three(n):
    return 3 / n


def read(x, n, go=None, stop=None):
    if go is not None and x >= go:
        return "GO"
    if stop is not None and x <= stop:
        return "STOP"
    return "NEITHER"


def normal_two_sided_p(z):
    return math.erfc(abs(z) / math.sqrt(2))


def wilson(x, n):
    """Wilson score interval, used inside Newcombe's difference interval."""
    p = x / n
    denom = 1 + Z * Z / n
    centre = (p + Z * Z / (2 * n)) / denom
    half = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / denom
    return centre - half, centre + half


def two_arms(x1, n1, x2, n2):
    """Difference of two arms, with the two arm rule (40 actions, twice the rate)."""
    for x, n in ((x1, n1), (x2, n2)):
        if n <= 0 or x < 0 or x > n:
            raise ValueError("need 0 <= x <= n and n > 0 for each arm")
    p1, p2 = x1 / n1, x2 / n2
    diff = p1 - p2
    # Wald difference interval (the protocol's form for groups of thousands)
    se = math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    wald = (diff - Z * se, diff + Z * se)
    # Newcombe (Wilson based) difference interval, for smaller groups
    l1, u1 = wilson(x1, n1)
    l2, u2 = wilson(x2, n2)
    d_lo = diff - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2)
    d_hi = diff + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)
    # Pooled z test
    pooled = (x1 + x2) / (n1 + n2)
    se0 = math.sqrt(pooled * (1 - pooled) * (1 / n1 + 1 / n2)) if 0 < pooled < 1 else 0
    z = diff / se0 if se0 else 0.0
    # Two arm rule
    if p1 >= p2:
        lead, lead_x, lead_p, other_p = "first", x1, p1, p2
    else:
        lead, lead_x, lead_p, other_p = "second", x2, p2, p1
    forty = lead_x >= 40
    twice = lead_p >= 2 * other_p and lead_p > 0
    return {
        "x1": x1, "n1": n1, "x2": x2, "n2": n2,
        "rate1_pct": pct(p1), "rate2_pct": pct(p2),
        "difference_points": r(diff * 100, 1),
        "wald_low_points": r(wald[0] * 100, 1), "wald_high_points": r(wald[1] * 100, 1),
        "newcombe_low_points": r(d_lo * 100, 1), "newcombe_high_points": r(d_hi * 100, 1),
        "pooled_rate_pct": pct(pooled), "z": r(z, 2),
        "p_two_sided": r(normal_two_sided_p(z), 4),
        "leading_arm": lead, "leading_actions": lead_x,
        "leading_has_40": forty, "leading_twice_rate": twice,
        "two_arm_go": forty and twice,
    }


# ---------------------------------------------------------------- text output

def interval_lines(iv):
    x, n = iv["x"], iv["n"]
    return [
        "%d of %d" % (x, n),
        "p~ = (%d + 2) / (%d + 4) = %d / %d = %s" % (x, n, x + 2, n + 4, fmt_p(iv["p_tilde"])),
        "half width = 1.96 x sqrt(%s x %s / %d) = %s"
        % (fmt_p(iv["p_tilde"]), fmt_p(1 - iv["p_tilde"]), n + 4, fmt_p(iv["half_width"])),
        "interval: %s to %s percent" % (fmt_pct(iv["lower_pct"]), fmt_pct(iv["upper_pct"])),
        "In plain words: the true rate is probably above %s percent and below %s percent."
        % (fmt_pct(iv["lower_pct"]), fmt_pct(iv["upper_pct"])),
    ]


def emit(args, data, lines):
    data = dict(data)
    data["note"] = DISCLAIMER
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        for line in lines:
            print(line)
        print(DISCLAIMER)


def cmd_interval(args):
    iv = interval(args.x, args.n)
    lines = interval_lines(iv)
    if args.x == 0:
        lines.append("Rule of three for a zero: under %s percent (3 / %d)."
                     % (fmt_pct(pct(rule_of_three(args.n))), args.n))
    emit(args, {k: v for k, v in iv.items() if not k.endswith("_raw")}, lines)


def cmd_go(args):
    x = go_count(args.n, args.floor)
    if x is None:
        lines = ["No count of %d clears a %s percent floor by a tenth of a point."
                 % (args.n, args.floor)]
        emit(args, {"n": args.n, "floor_pct": args.floor, "go_count": None}, lines)
        return
    iv = interval(x, args.n)
    lines = ["Go line at a %s percent floor with %d people: %d of %d." % (args.floor, args.n, x, args.n)]
    lines += interval_lines(iv)
    if x > 0:
        below = interval(x - 1, args.n)
        lines.append("One fewer, %d of %d, gives a lower bound of %.2f percent, which does not clear %s by a tenth of a point."
                     % (x - 1, args.n, below["lower_pct_raw"], args.floor))
    emit(args, {"n": args.n, "floor_pct": args.floor, "go_count": x,
                "lower_pct": iv["lower_pct"], "upper_pct": iv["upper_pct"]}, lines)


def cmd_stop(args):
    x = stop_count(args.n, args.floor)
    zero_bound = pct(rule_of_three(args.n))
    if x is None:
        z = interval(0, args.n)
        lines = [
            "No count of %d shows a stop at a %s percent floor: even 0 of %d has an upper bound of %s percent."
            % (args.n, args.floor, args.n, fmt_pct(z["upper_pct"])),
            "Rule of three for a zero: under %s percent (3 / %d). A stop here is a judgement, not proof."
            % (fmt_pct(zero_bound), args.n),
        ]
        emit(args, {"n": args.n, "floor_pct": args.floor, "stop_count": None,
                    "zero_upper_pct": z["upper_pct"], "rule_of_three_pct": zero_bound}, lines)
        return
    iv = interval(x, args.n)
    lines = ["Stop line at a %s percent floor with %d people: %d or fewer of %d." % (args.floor, args.n, x, args.n)]
    lines += interval_lines(iv)
    if x + 1 <= args.n:
        above = interval(x + 1, args.n)
        lines.append("One more, %d of %d, gives an upper bound of %.2f percent, not a tenth of a point below %s."
                     % (x + 1, args.n, above["upper_pct_raw"], args.floor))
    lines.append("Rule of three for a zero: under %s percent (3 / %d)." % (fmt_pct(zero_bound), args.n))
    emit(args, {"n": args.n, "floor_pct": args.floor, "stop_count": x,
                "lower_pct": iv["lower_pct"], "upper_pct": iv["upper_pct"],
                "rule_of_three_pct": zero_bound}, lines)


def cmd_zero(args):
    b = pct(rule_of_three(args.n))
    z = interval(0, args.n)
    lines = [
        "0 of %d" % args.n,
        "Rule of three: 3 / %d = %s percent. The true rate is probably under %s percent."
        % (args.n, fmt_pct(b), fmt_pct(b)),
        "Adjusted Wald upper bound for 0 of %d: %s percent." % (args.n, fmt_pct(z["upper_pct"])),
    ]
    emit(args, {"n": args.n, "rule_of_three_pct": b, "adjusted_wald_upper_pct": z["upper_pct"]}, lines)


def cmd_read(args):
    if args.go is None and args.stop is None:
        sys.exit("read needs --go, --stop or both")
    verdict = read(args.x, args.n, args.go, args.stop)
    iv = interval(args.x, args.n)
    line = "Written line: go at %s of %d, stop at %s or fewer." % (
        args.go if args.go is not None else "none", args.n,
        args.stop if args.stop is not None else "none (no stop)")
    lines = [line, "Result: %d of %d. Reading: %s." % (args.x, args.n, verdict)]
    lines += interval_lines(iv)[1:]
    if verdict == "NEITHER":
        lines.append("Between the lines: change one thing and rerun with fresh people.")
    emit(args, {"x": args.x, "n": args.n, "go": args.go, "stop": args.stop, "reading": verdict,
                "lower_pct": iv["lower_pct"], "upper_pct": iv["upper_pct"]}, lines)


def cmd_two(args):
    t = two_arms(args.x1, args.n1, args.x2, args.n2)
    lines = [
        "First arm: %d of %d = %s percent. Second arm: %d of %d = %s percent."
        % (t["x1"], t["n1"], fmt_pct(t["rate1_pct"]), t["x2"], t["n2"], fmt_pct(t["rate2_pct"])),
        "Difference: %s points." % fmt_pct(t["difference_points"]),
        "Difference interval (Wald, for groups of thousands): %s to %s points."
        % (fmt_pct(t["wald_low_points"]), fmt_pct(t["wald_high_points"])),
        "Difference interval (Newcombe, Wilson based, for smaller groups): %s to %s points."
        % (fmt_pct(t["newcombe_low_points"]), fmt_pct(t["newcombe_high_points"])),
        "Pooled rate %s percent; z = %.2f; two sided p about %s."
        % (fmt_pct(t["pooled_rate_pct"]), t["z"], t["p_two_sided"]),
        "Two arm rule: the leading (%s) arm has %d actions (%s 40) and %s twice the other rate."
        % (t["leading_arm"], t["leading_actions"],
           "at least" if t["leading_has_40"] else "fewer than",
           "has at least" if t["leading_twice_rate"] else "does not have"),
    ]
    if t["two_arm_go"]:
        lines.append("Reading: GO for the leading arm.")
    elif not t["leading_has_40"]:
        lines.append("Reading: below 40 in the leading arm, report the counts and decide nothing.")
    else:
        lines.append("Reading: NEITHER. Keep both running.")
    emit(args, t, lines)


def build_parser():
    p = argparse.ArgumentParser(description="Go, stop and neither lines (adjusted Wald, rule of three).")
    p.add_argument("--json", action="store_true", help="print JSON instead of plain text")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, help_text):
        sp = sub.add_parser(name, help=help_text)
        sp.add_argument("--json", action="store_true", default=argparse.SUPPRESS,
                        help="print JSON instead of plain text")
        return sp

    s = add("interval", "the interval for X of N")
    s.add_argument("x", type=int); s.add_argument("n", type=int); s.set_defaults(func=cmd_interval)
    s = add("go", "smallest count of N that clears FLOOR percent")
    s.add_argument("n", type=int); s.add_argument("floor", type=float); s.set_defaults(func=cmd_go)
    s = add("stop", "largest count of N whose upper bound sits below FLOOR percent")
    s.add_argument("n", type=int); s.add_argument("floor", type=float); s.set_defaults(func=cmd_stop)
    s = add("zero", "rule of three for 0 of N")
    s.add_argument("n", type=int); s.set_defaults(func=cmd_zero)
    s = add("read", "read X of N against a written go and stop line")
    s.add_argument("x", type=int); s.add_argument("n", type=int)
    s.add_argument("--go", type=int); s.add_argument("--stop", type=int); s.set_defaults(func=cmd_read)
    s = add("two", "compare two arms: X1 of N1 against X2 of N2")
    for name in ("x1", "n1", "x2", "n2"):
        s.add_argument(name, type=int)
    s.set_defaults(func=cmd_two)
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        args.func(args)
    except ValueError as exc:
        sys.exit("error: %s" % exc)


if __name__ == "__main__":
    main()

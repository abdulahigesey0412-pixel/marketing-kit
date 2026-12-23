#!/usr/bin/env bash
# Run ONCE, by the owner, AFTER your own private repository exists on GitHub and
# has been pushed.
#
#   bash tools/setup_github.sh
#
# It creates the six labels of .github/labels.md, the milestones, and one issue
# for each test in data/tests.json. The milestones come from the thirty day table
# in PLAN.md when it finds one (a table under a heading that names thirty days, or
# one whose first column is headed When); otherwise it makes four plain weeks.
#
# It checks `gh auth status`, refuses to run without a git remote, and refuses a
# public repository, because the issues hold your plan (add --public if you truly
# want them seen). It creates nothing that already exists (labels and milestones
# by name, issues by title) and prints what it did. It never deletes or edits.
#
# Needs: git, gh (GitHub's command line tool), python3. No customer detail is used.

set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

say() { printf '%s\n' "$*"; }
has_line() { grep -Fxq -e "$2" <<< "$1"; }   # has_line LIST LINE

ALLOW_PUBLIC=no
case "${1:-}" in
  "") ;;
  --public) ALLOW_PUBLIC=yes ;;
  *) say "Usage: bash tools/setup_github.sh [--public]"; exit 1 ;;
esac

# 1. Checks ---------------------------------------------------------------

if [ ! -f data/tests.json ]; then
  say "Stopped: data/tests.json does not exist yet. Write the tests first (PIPELINE.md, step 5)."
  exit 1
fi
if ! command -v gh >/dev/null 2>&1; then
  say "Stopped: the gh command is not installed. See https://cli.github.com"
  exit 1
fi
if ! gh auth status >/dev/null 2>&1; then
  say "Stopped: gh is not signed in. Run: gh auth login"
  exit 1
fi
if ! git remote get-url origin >/dev/null 2>&1; then
  say "Stopped: this repository has no remote named origin."
  say "Create it on GitHub first (for example: gh repo create my-plan --private --source . --push), then run this again."
  exit 1
fi
# The repository is read from origin itself, so a copy of the kit can never write to another one.
if ! REPO="$(gh repo view "$(git remote get-url origin)" --json nameWithOwner --jq .nameWithOwner 2>/dev/null)"; then
  say "Stopped: gh cannot see the repository behind origin. Push it first."
  exit 1
fi
VISIBILITY="$(gh repo view "$REPO" --json visibility --jq .visibility)"
say "Repository: $REPO ($VISIBILITY)"
if [ "$VISIBILITY" = "PUBLIC" ] && [ "$ALLOW_PUBLIC" = no ]; then
  say "Stopped: this repository is public, so anyone could read your tests."
  say "If origin still points at the kit you downloaded, create your own private repository first."
  say "To go ahead in public all the same, run: bash tools/setup_github.sh --public"
  exit 1
fi

tmpdir="$(mktemp -d)"
trap 'rm -rf "$tmpdir"' EXIT

# Read both files before creating anything, so a mistake in them stops the run early.

# python3 prints one milestone a line: title<TAB>description
python3 - "$ROOT/PLAN.md" > "$tmpdir/milestones.tsv" <<'PY'
import os, re, sys

def clean(text):
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return " ".join(re.sub(r"[*`]", "", text).split())

def cells(row):
    return [clean(c) for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))]

def find(path):
    if not os.path.exists(path):
        return []
    heading, table, tables = "", [], []
    for raw in open(path, encoding="utf-8").read().splitlines() + [""]:
        if raw.lstrip().startswith("|"):
            table.append(raw)
            continue
        if len(table) > 2:
            tables.append((heading, table))
        table = []
        if raw.startswith("#"):
            heading = raw
    def in_thirty(item):
        return re.search(r"\b(thirty|30)[ -]days?\b", item[0], re.I)
    def by_when(item):
        return cells(item[1][0])[0].lower() == "when"
    chosen = next(filter(in_thirty, tables), None) or next(filter(by_when, tables), None)
    if not chosen:
        return []
    out = []
    for row in chosen[1][2:]:
        got = cells(row)
        words = [c for c in got[1:] if c]
        if got[0]:
            out.append([got[0], words])
        elif out:                      # an empty first cell continues the row above
            out[-1][1].extend(words)
    return out

rows = find(sys.argv[1])
if rows:
    print("Milestones come from the thirty day table in PLAN.md.", file=sys.stderr)
else:
    print("No thirty day table found in PLAN.md: using four plain weeks.", file=sys.stderr)
    rows = [["Week %d" % n, ["Set the due date by hand."]] for n in (1, 2, 3, 4)]
for title, words in rows:
    print("%s\t%s" % (title[:200], " / ".join(words) or title))
PY

# python3 writes one body file per test and prints: title<TAB>bodyfile
python3 - "$ROOT/data/tests.json" "$tmpdir" > "$tmpdir/tests.tsv" <<'PY'
import json, os, sys

with open(sys.argv[1], encoding="utf-8") as fh:
    data = json.load(fh)

def flat(x):
    return "not written yet" if x is None or x == "" else " ".join(str(x).split())

def cell(x):
    return flat(x).replace("|", "\\|")

for i, t in enumerate(data["tests"], start=1):
    title = "Test %s: %s" % (flat(t.get("order", i)), flat(t.get("name")))
    out = ["**Who:** %s" % flat(t.get("who")), ""]
    if t.get("when"):
        out += ["**When:** %s" % flat(t["when"]), ""]
    out += [
           "**Between the lines:** %s" % flat(t.get("between")), "",
           "| Line | Action that costs something | Planned number | Go | Stop | Arithmetic |",
           "|---|---|---|---|---|---|"]
    notes = []
    for ln in t.get("lines", []):
        stop = ln.get("stop")
        stop = "no stop" if stop is None else ("0" if stop == 0 else "%s or fewer" % stop)
        go = "not written yet" if ln.get("go") is None else "%s of %s" % (ln["go"], flat(ln.get("n_planned")))
        out.append("| %s | %s | %s | %s | %s | %s |" % (
            cell(ln.get("id")), cell(ln.get("action")), cell(ln.get("n_planned")), cell(go), cell(stop),
            cell(ln.get("arithmetic"))))
        for key in ("stop_note", "floor_note", "also_required"):
            if ln.get(key):
                notes.append("* %s, %s: %s" % (flat(ln.get("id")), key.replace("_", " "), flat(ln[key])))
    out += [""] + notes + ([""] if notes else [])
    out += ["Every go and stop count is a decision rule written before any result; none is a finding. "
            "Counts go into `data/ledger.csv` under the line id.", "",
            "**No customer detail goes into GitHub: no name, address, phone number, email or photo, ever.**", "",
            "Before the test starts, fill the rest of the card with the Test card form."]
    path = os.path.join(sys.argv[2], "test_%d.md" % i)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("%s\t%s" % (title, path))
PY

created=0
skipped=0

# 2. Labels (keep in step with .github/labels.md) ---------------------------

existing_labels="$(gh label list --repo "$REPO" --limit 500 --json name --jq '.[].name')"

make_label() {
  local name="$1" color="$2" desc="$3"
  if has_line "$existing_labels" "$name"; then
    say "  label exists, skipped: $name"
    skipped=$((skipped + 1))
  else
    gh label create "$name" --repo "$REPO" --color "$color" --description "$desc" >/dev/null
    say "  label created: $name"
    created=$((created + 1))
  fi
}

say "Labels:"
make_label "test"          "1D76DB" "A test card and its result"
make_label "delivery"      "0E8A16" "One delivery report: counts and times only"
make_label "interview"     "5319E7" "One interview note, no names"
make_label "weekly"        "FBCA04" "The weekly count, with one decision"
make_label "decision"      "D93F0B" "A go, stop or change decision, with its count"
make_label "rule question" "BFDADC" "A question about a line, a floor or a number"

# 3. Milestones -------------------------------------------------------------

existing_milestones="$(gh api --paginate "repos/$REPO/milestones?state=all&per_page=100" --jq '.[].title')"

say "Milestones:"
while IFS=$'\t' read -r title desc; do
  if has_line "$existing_milestones" "$title"; then
    say "  milestone exists, skipped: $title"
    skipped=$((skipped + 1))
    continue
  fi
  gh api "repos/$REPO/milestones" -f title="$title" -f description="$desc" >/dev/null </dev/null
  existing_milestones="$existing_milestones"$'\n'"$title"
  say "  milestone created: $title"
  created=$((created + 1))
done < "$tmpdir/milestones.tsv"

# 4. One issue per test (data/tests.json) -----------------------------------

existing_titles="$(gh issue list --repo "$REPO" --state all --limit 1000 --json title --jq '.[].title')"

say "Test issues:"
while IFS=$'\t' read -r title body; do
  if has_line "$existing_titles" "$title"; then
    say "  issue exists, skipped: $title"
    skipped=$((skipped + 1))
    continue
  fi
  url="$(gh issue create --repo "$REPO" --title "$title" --body-file "$body" --label test </dev/null)"
  existing_titles="$existing_titles"$'\n'"$title"
  say "  issue created: $title  $url"
  created=$((created + 1))
done < "$tmpdir/tests.tsv"

say ""
say "Done. Created $created, skipped $skipped that already existed."
say "Left for you: set each milestone's due date, and put each test issue in its milestone."

#!/usr/bin/env python3
"""Assemble the parts of the kit that are made from other parts. Run after any change:
    python3 assemble.py
It writes: README.md (from START_HERE.md); web/BRIEFS.md, TEMPLATES.md, EXAMPLE.md, SKILLS.md and WORKSHEETS.md (single files for a Claude
that can only read web pages); skill-package/marketing-plan/ (the whole kit as one skill folder) and
dist/marketing-plan-skill.zip (the file to upload on Claude's skills page). It changes nothing else."""
import os, shutil, zipfile, json, glob

ROOT = os.path.dirname(os.path.abspath(__file__))
def P(*a): return os.path.join(ROOT, *a)
def read(*a): return open(P(*a), encoding="utf-8").read()
def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)

# 1. README.md is START_HERE.md, so GitHub shows it first.
write(P("README.md"), read("START_HERE.md"))

# 2. Single files for a Claude that reads the kit by link.
def bundle(title, intro, files):
    out = [f"# {title}\n\n{intro}\n"]
    for f in files:
        if os.path.exists(P(f)):
            body = read(f)
            fence = "```json\n" + body + "\n```" if f.endswith(".json") else body
            out.append(f"\n\n---\n\n<!-- file: {f} -->\n\n## File: `{f}`\n\n{fence}")
    return "\n".join(out) + "\n"

briefs = ["briefs/RESEARCH_RULES.md"] + [f"briefs/{n}" for n in
          ["R1_rivals.md", "R2_buyers.md", "R3_costs.md", "R4_routes.md", "R5_rules.md", "R6_best_and_analogues.md", "CHECK.md"]]
write(P("web", "BRIEFS.md"), bundle("The research briefs, in one file",
      "The rules of evidence, the six briefs and the check brief of the marketing kit, joined for a Claude that reads the kit by link. Each section is one file of `briefs/`.", briefs))
templates = ["templates/01_decision_sheet.template.md", "templates/PLAN.template.md", "templates/variables.template.json", "templates/tests.template.json", "templates/SCALE.template.md",
             "templates/docs/WORDS.template.md", "templates/docs/DELIVERY.template.md", "templates/docs/QUESTIONS.template.md",
             "templates/docs/CONSENT.template.md", "templates/docs/PICTURES.template.md",
             "templates/docs/BRAND_AUDIT.template.md", "templates/docs/TASTE_PROFILE.template.md", "templates/page/PAGE_GUIDE.md"]
write(P("web", "TEMPLATES.md"), bundle("The templates, in one file",
      "The decision sheet, the plan, the variables, the tests, the scale plan, the documents and the page guide of the marketing kit, joined for a Claude that reads the kit by link.", templates))
example = ["examples/closet-concierge/README.md", "examples/closet-concierge/PLAN.md", "examples/closet-concierge/data/variables.json",
           "examples/closet-concierge/data/tests.json"]
write(P("web", "EXAMPLE.md"), bundle("The worked example, in one file",
      "The first plan the pipeline produced, with its sourced variables and its tests, joined for a Claude that reads the kit by link.", example))

skills = sorted(os.path.relpath(x, ROOT) for x in glob.glob(P(".claude", "skills", "*", "SKILL.md")))
write(P("web", "SKILLS.md"), bundle("The skills, in one file",
      "How each step of the pipeline is done: the kit’s skills as plain instructions, joined for a Claude that reads the kit by link. Where a skill says to run a tool, do the same arithmetic step by step and show it.", skills))
sheets = sorted(os.path.relpath(x, ROOT) for x in glob.glob(P("knowledge", "worksheets", "*.md")))
write(P("web", "WORKSHEETS.md"), bundle("The worksheets, in one file",
      "The handbook’s worksheets, joined for a Claude that reads the kit by link.", sheets))

# 3. The whole kit as one skill folder. Folder names are kept, so every path in PIPELINE.md works inside the skill.
PKG = P("skill-package", "marketing-plan")
shutil.rmtree(P("skill-package"), ignore_errors=True)
os.makedirs(PKG)
for d in ["knowledge", "briefs", "templates", "examples", "tools"]:
    if os.path.isdir(P(d)):
        shutil.copytree(P(d), os.path.join(PKG, d), ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
shutil.copy(P("PIPELINE.md"), os.path.join(PKG, "PIPELINE.md"))
if os.path.isdir(P(".github")):  # the forms and workflows, under a plain name so an upload keeps them
    shutil.copytree(P(".github"), os.path.join(PKG, "github"))
if os.path.exists(P("tools", "setup_github.sh")):
    shutil.copy(P("tools", "setup_github.sh"), os.path.join(PKG, "tools", "setup_github.sh"))
if os.path.exists(P("docs", "CLAUDE_PLAYBOOK.md")):
    os.makedirs(os.path.join(PKG, "docs"), exist_ok=True)
    shutil.copy(P("docs", "CLAUDE_PLAYBOOK.md"), os.path.join(PKG, "docs", "CLAUDE_PLAYBOOK.md"))
os.makedirs(os.path.join(PKG, "skills"), exist_ok=True)
for s in sorted(glob.glob(P(".claude", "skills", "*", "SKILL.md"))):
    name = os.path.basename(os.path.dirname(s))
    if name != "marketing-plan":
        shutil.copy(s, os.path.join(PKG, "skills", name + ".md"))
write(os.path.join(PKG, "SKILL.md"), read("skill-src", "SKILL.md"))

# 4. The zip to upload. The skill folder sits at the root of the zip.
os.makedirs(P("dist"), exist_ok=True)
zpath = P("dist", "marketing-plan-skill.zip")
if os.path.exists(zpath): os.remove(zpath)
with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
    for base, _, files in os.walk(PKG):
        for f in sorted(files):
            full = os.path.join(base, f)
            z.write(full, os.path.join("marketing-plan", os.path.relpath(full, PKG)))

# 5. Checks.
for f in glob.glob(P("**", "*.json"), recursive=True):
    json.load(open(f, encoding="utf-8"))
missing = [f for f in briefs + templates + example if not os.path.exists(P(f))]
print("assembled; skill zip %.0f KB; %d files in the skill" % (os.path.getsize(zpath) / 1024, sum(len(f) for _, _, f in os.walk(PKG))))
print("missing:", missing or "nothing")

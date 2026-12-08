#!/usr/bin/env python3
"""Re-check data/verdicts.tsv and data/bracket.tsv against the inventory, the list and the drafts.

Every verdict: its row exists, has the verdict's standing and unit, and (if its head names an
answer N) its item ends in ans-N. Rules reading / renumbered / page-reading: the replaced text of
the entry (rendered list, sources/cache/all4a-pre.txt, normalised; see draftans.norm) is found in
the named draft -- in the same-numbered answer for `reading`, anywhere in the draft for
`page-reading`, and for `page-reading` in no other pinned draft. Fragments shorter than 6
normalised characters cannot be searched meaningfully; they are listed as `eye-only`, not failed.
Rule bracket: the row's section has observed rows (excluding bracket rows) on pages strictly
below and above the row's page. Run from the repository root; exit 1 on any problem.
"""
import csv, glob, json, os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draftans import DRAFT, answers, norm

D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
INV = "inventory/errata/all4a-pre.ps.gz"
inv = {}
for p in glob.glob(INV + "/*.tsv"):
    with open(p) as f:
        for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            inv[r["id"]] = r
ver = list(csv.DictReader(open(D + "data/verdicts.tsv"), delimiter="\t", quoting=csv.QUOTE_NONE))
brk = list(csv.DictReader(open(D + "data/bracket.tsv"), delimiter="\t", quoting=csv.QUOTE_NONE))

# the rendered entries, re-paired by entries.py (rows are no longer provisional, so pair all rows)
tmp = tempfile.mkdtemp()
for p in glob.glob(INV + "/*.tsv"):
    with open(p) as f, open(f"{tmp}/{os.path.basename(p)}", "w") as g:
        g.write(f.read().replace("\tobserved\t", "\tprovisional\t"))
subprocess.run([sys.executable, "-I", D + "tools/entries.py", tmp, "sources/cache/all4a-pre.txt",
                f"{tmp}/e.json"], check=True, capture_output=True)
ent = {e["id"]: e for e in json.load(open(f"{tmp}/e.json"))}
ARROW = re.compile(r"\s[y]\s")
def old(body):
    """The longest fragment of the replaced text (before the arrow), normalised: an elision
    ': : :', a bracketed aside, or a 'line N:' label splits the text into fragments."""
    b = " " + body.replace("\n", " ") + " "
    b = re.sub(r"^\s*lines?\s[^:]{0,20}:", " ", b)
    m = ARROW.search(b)
    if not m:
        return ""
    frags = re.split(r":\s?:\s?:|\[|\]|\(see|\(", b[:m.start()])
    return [norm(f) for f in frags if len(norm(f)) >= 6]
def found(o, t):
    """Head or tail (14 normalised characters) of some fragment occurs in t."""
    return any(f[:14] in t or f[-14:] in t for f in o)
TXT = {d: norm(open(f"sources/cache/fasc{d}.txt", encoding="utf-8", errors="replace").read())
       for d in sorted(set(DRAFT.values()))}
ANS = {u: answers(u) for u in DRAFT}

# Read by eye on the page image; the text layer defeats the search: subscripts set on their own
# line (:290), a table whose columns pdftotext interleaves (:307), primes rendered as a separate
# glyph inside an elided passage (:334).
EYE = {"all4a-pre.ps.gz:290", "all4a-pre.ps.gz:307", "all4a-pre.ps.gz:334"}
bad, eye = 0, []
def problem(*a):
    global bad
    print(*a); bad += 1
for v in ver + brk:
    r = inv.get(v["id"])
    if r is None:
        problem(v["id"], "no row"); continue
    if r["standing"] != v["standing"]:
        problem(v["id"], "standing not applied")
    for part in v["changed"].split(";"):
        if "=" in part and r[part.split("=")[0]] != part.split("=", 1)[1]:
            problem(v["id"], "change not applied", part)
    m = re.search(r"answers?\s+(\d+)", r["printed_key"])
    if m and not r["item"].endswith(f"ans-{m.group(1)}"):
        problem(v["id"], "item/answer mismatch", r["item"], r["printed_key"])
    if v["rule"] in ("reading", "renumbered", "page-reading"):
        o = old(ent[v["id"]]["body"])
        if v["id"] in EYE:
            eye.append(v["id"]); continue
        if not o:
            eye.append(v["id"]); continue
        d = v["draft"][2:]
        if v["rule"] == "reading":
            a = [x for x in ANS[r["unit"]] if x[0] == int(m.group(1))]
            if not a or not found(o, norm(a[0][2])):
                problem(v["id"], "reading not found in the same-numbered answer", o)
        else:
            if not found(o, TXT[d]):
                problem(v["id"], "reading not found in", v["draft"], o)
            others = [k for k, t in TXT.items() if k != d and found(o, t)]
            if v["rule"] == "page-reading" and others:
                problem(v["id"], "reading also in", others)
bids = {b["id"] for b in brk}
anch = {}
for r in inv.values():
    if r["standing"] == "observed" and r["id"] not in bids and r["page"].isdigit():
        anch.setdefault(r["unit"], []).append(int(r["page"]))
for p in glob.glob("inventory/errata/err4a.textxt/*.tsv"):
    with open(p) as f:
        for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            if r["standing"] == "observed" and r["page"].isdigit():
                anch.setdefault(r["unit"], []).append(int(r["page"]))
for b in brk:
    r = inv[b["id"]]; p = int(r["page"]); a = anch.get(r["unit"], [])
    if not (any(x < p for x in a) and any(x > p for x in a)):
        problem(b["id"], "bracket does not hold")
print("checked", len(ver), "verdicts and", len(brk), "bracket rows; eye-only:", " ".join(eye) or "none",
      "; problems", bad)
sys.exit(1 if bad else 0)

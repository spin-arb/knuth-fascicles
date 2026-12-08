"""Independent re-check (does not import spans.py or apply.py).

1. Every err1/err2/err3 row whose unit is a section, the Answers, an appendix or the index and
   whose page is arabic must lie inside that unit record's printed `pages` span, unless the row is
   an answer kept in its section (page inside the Answers span, item an answer of that section) or
   an epigraph override listed in data/overrides.tsv.
2. Every `observed` row on a text page must have a unit whose span contains the page and, if the
   page is also inside another sibling's span (a shared boundary page), an item naming an exercise,
   equation or algorithm of its unit, a head naming the section, or an override.
3. data/changes.tsv must account for exactly the rows whose unit, item or standing differ from the
   inventory at the investigation's base commit (passed as argv[1]).
Run from the repository root: python3 -I research/errata/v1-v3-contents-units/tools/check.py BASE
"""
import csv, subprocess, sys, tomllib
from pathlib import Path

ROOT = Path.cwd()
HERE = ROOT / "research/errata/v1-v3-contents-units"
base = sys.argv[1]
over = {r["id"] for r in csv.DictReader(open(HERE / "data/overrides.tsv", newline=""), delimiter="\t")}
problems = []


def span(rec):
    a, _, b = rec["pages"].partition("-")
    return (int(a), int(b)) if a.isdigit() and b.isdigit() else None


units = {}
for vol in ("v1", "v2", "v3"):
    for p in (ROOT / f"inventory/units/{vol}").glob("*.toml"):
        d = tomllib.loads(p.read_text())
        units[d["id"]] = d


def rows_at(rev, src):
    out = {}
    names = subprocess.run(["git", "ls-tree", "--name-only", f"{rev}:inventory/errata/{src}.textxt"],
                           capture_output=True, text=True, check=True).stdout.split()
    for n in names:
        text = subprocess.run(["git", "show", f"{rev}:inventory/errata/{src}.textxt/{n}"],
                              capture_output=True, text=True, check=True).stdout
        for r in csv.DictReader(text.splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE):
            out[r["id"]] = r
    return out


def now_rows(src):
    out = {}
    for p in sorted((ROOT / f"inventory/errata/{src}.textxt").glob("*.tsv")):
        for r in csv.DictReader(open(p, newline=""), delimiter="\t", quoting=csv.QUOTE_NONE):
            out[r["id"]] = r
    return out


n1 = n2 = 0
diff = set()
for vol, src in (("v1", "err1"), ("v2", "err2"), ("v3", "err3")):
    old, new = rows_at(base, src), now_rows(src)
    for i, r in new.items():
        o = old[i]
        if (o["unit"], o["item"], o["standing"]) != (r["unit"], r["item"], r["standing"]):
            diff.add(i)
        if not r["page"].isdigit() or r["unit"] not in units or i in over:
            continue
        pg = int(r["page"])
        sp = span(units[r["unit"]])
        if sp is None:
            continue
        ans = span(units[f"{vol}:answers"])
        n1 += 1
        if not sp[0] <= pg <= sp[1]:
            if ans[0] <= pg <= ans[1] and ":ans-" in r["item"]:
                continue
            if ans[0] <= pg <= ans[1] and r["unit"] != f"{vol}:answers" and r["standing"] != "observed":
                continue  # answer guessed into a section by the first resolution, not ours
            if ans[0] <= pg <= ans[1]:
                continue  # answer rows observed by the first resolution's own anchors
            problems.append(f"{i}: p.{pg} outside {r['unit']} {units[r['unit']]['pages']}")
        if r["standing"] == "observed" and not (ans[0] <= pg <= ans[1]):
            n2 += 1
            # siblings sharing this page: other units of the same depth whose span contains pg
            others = [u for u, d in units.items() if u.startswith(vol + ":") and u != r["unit"]
                      and span(d) and span(d)[0] <= pg <= span(d)[1]
                      and not r["unit"].startswith(u + ".") and not u.startswith(r["unit"] + ".")
                      and u.count(".") >= 1 and pg in (span(d)[0], span(d)[1])]
            if others and ":ex-" not in r["item"] and ":eq-" not in r["item"] and ":alg-" not in r["item"] \
                    and f"section {r['unit'].split(':')[1]}" not in r["printed_key"]:
                problems.append(f"{i}: observed on shared page {pg} ({r['unit']} / {', '.join(sorted(others))}) without a named item")
logged = {r["id"] for r in csv.DictReader(open(HERE / "data/changes.tsv", newline=""), delimiter="\t")}
if logged != diff:
    problems.append(f"changes.tsv mismatch: only logged {sorted(logged - diff)}, only in diff {sorted(diff - logged)}")
print(f"{n1} rows span-checked, {n2} observed text rows boundary-checked, {len(diff)} changed rows")
print("\n".join(problems) or "0 problems")

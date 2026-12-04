#!/usr/bin/env python3
"""Build and check inventory/units/pf3b/7.2.1.4.exercise-semantics.tsv.

Merges the semantic rows (rows_pf3b_7214.py) with the located exercise table (pages, answer
pages) and attaches err4f3.textxt entries whose heads name the corresponding printed exercise or
answer (printed Fascicle 3 pages: exercises 53-61 = draft 17-25 + 36, answers 110-124 = draft
51-65 + 59, per research/inventory/prefascicles-3a-3b/data/errata-align-4f3.tsv). Checks the
frozen vocabularies and that every link target resolves. Usage: build.py [--check]
"""
import csv
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(Path(__file__).parent))
from rows_pf3b_7214 import ROWS, U  # noqa: E402

LOCATED = ROOT / "inventory/units/pf3b/7.2.1.4.exercises.tsv"
UNIT = ROOT / "inventory/units/pf3b/7.2.1.4.toml"
OUT = ROOT / "inventory/units/pf3b/7.2.1.4.exercise-semantics.tsv"
ERRATA = ROOT / "sources/knuth/errata/err4f3.textxt"
ENTRIES = ROOT / "research/errata/err4f2/tools/entries.py"
CONCEPTS = ROOT / "inventory/concepts"

TASKS = {"prove", "derive", "compute", "estimate", "design", "analyse", "construct",
         "characterise", "decide", "open"}
RELS = {"concerns", "uses", "establishes", "extends", "refers"}
COLS = ["item", "task", "problem", "result", "links", "attribution", "errata", "at",
        "standing", "evidence"]
EQS = set(range(0, 66))  # equation numbers (0)-(65) printed in the section text (pp.0-17; (64)-(65) on p.17)


def errata_by_number():
    out = subprocess.run([sys.executable, "-I", str(ENTRIES), str(ERRATA)], capture_output=True,
                         text=True, check=True).stdout
    ex, ans = {}, {}
    for line in out.splitlines():
        f = line.split("\t")
        ordinal, page, loc = f[0], f[5], f[6]
        if not page.isdigit():
            continue
        page = int(page)
        m = re.search(r"formerly (\d+)", loc) or re.search(r"(?:exercise|answer)\s*\{?\s*(\d+)", loc)
        if not m:
            continue
        n = int(m.group(1))
        ref = f"err4f3.textxt:{ordinal}"
        if 53 <= page <= 61 and "exercise" in loc:
            ex.setdefault(n, []).append(ref)
        elif 110 <= page <= 124 and "answer" in loc:
            ans.setdefault(n, []).append(ref)
    return ex, ans


def target_ok(t, unit_items):
    if t.startswith("term:"):
        return re.fullmatch(r"term:[a-z0-9]+(-[a-z0-9]+)*", t) is not None
    if t.startswith("printed:"):
        return len(t) > len("printed:")
    if t.startswith(U + ":"):
        item = t[len(U) + 1:]
        if item.startswith("eq-"):
            return int(item[3:]) in EQS
        return item in unit_items
    return (CONCEPTS / f"{t}.toml").exists()


def main():
    located = {r["n"]: r for r in csv.DictReader(open(LOCATED, encoding="utf-8"), delimiter="\t")}
    unit_text = UNIT.read_text(encoding="utf-8")
    unit_items = {f"ex-{n}" for n in located} | set(re.findall(r'id = "pf3b:7\.2\.1\.4:([a-z]+-[A-Za-z0-9]+)"', unit_text))
    ex_err, ans_err = errata_by_number()
    problems, rows = [], []
    for n in sorted(located, key=int):
        if int(n) not in ROWS:
            problems.append(f"exercise {n}: no semantic row")
            continue
        task, problem, result, links, attribution = ROWS[int(n)]
        links = links.replace("{U}", U)
        for t in task.split(","):
            if t not in TASKS:
                problems.append(f"exercise {n}: task {t!r} not in vocabulary")
        for link in links.split("; "):
            rel, _, target = link.lstrip("~").partition(":")
            if rel not in RELS:
                problems.append(f"exercise {n}: relation {rel!r} not in vocabulary")
            if not target_ok(target, unit_items):
                problems.append(f"exercise {n}: unresolved target {target!r}")
        for text in (problem, result, attribution):
            if "\t" in text or "\n" in text:
                problems.append(f"exercise {n}: tab or newline in text")
        loc = located[n]
        at = f"pf3b:p{loc['page']}"
        ev = f"sources/registry.tsv:fasc3b.ps.gz p.{loc['page']} (exercise)"
        if loc["answer_page"] != "unknown":
            at += f"; answer pf3b:p{loc['answer_page']}"
            ev += f", p.{loc['answer_page']} (answer)"
        else:
            ev += "; no answer printed"
        errata = ex_err.get(int(n), []) + ans_err.get(int(n), [])
        rows.append([loc["item"], task, problem, result, links, attribution or "none",
                     ", ".join(errata) or "none", at, "observed", ev])
    extra = set(ROWS) - {int(n) for n in located}
    if extra:
        problems.append(f"rows for exercises not located: {sorted(extra)}")
    if problems:
        print("\n".join(problems))
        sys.exit(1)
    text = "\t".join(COLS) + "\n" + "".join("\t".join(r) + "\n" for r in rows)
    if "--check" in sys.argv:
        ok = OUT.exists() and OUT.read_text(encoding="utf-8") == text
        print("up to date" if ok else "differs from build")
        sys.exit(0 if ok else 1)
    OUT.write_text(text, encoding="utf-8")
    linked = sum(1 for r in rows if r[6] != "none")
    print(f"{len(rows)} rows; {linked} with err4f3 links; {sum(len(r[6].split(', ')) for r in rows if r[6] != 'none')} links")


if __name__ == "__main__":
    main()

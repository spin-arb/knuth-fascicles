#!/usr/bin/env python3
"""Rewrite the references that pointed at missing concept records (claim missing-concept-records).

1. pf3b 7.2.1.4 exercise-semantics sidecar: every `term:X` link target whose decision in
   data/decisions.tsv is `created` or `merged` becomes the concept id recorded there; relation,
   `~` marker and order are kept. Terms decided `kept` are left as they are.
2. algorithm-7-2-2-1n's relation to the never-recorded `bitwise-operations` points to the existing
   `bitwise-boolean-operations` (whose aliases include 'bitwise operations').
3. ferrers-diagram drops its alias 'Durfee square (largest square subarray)', which is now a record.
4. The trailing '# targets not (yet) recorded as concepts' comments drop the ids now recorded.

Idempotent. Usage: rewrite.py [--write]   (default: report only)
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
INV = Path(__file__).resolve().parents[1]
SIDECAR = ROOT / "inventory/units/pf3b/7.2.1.4.exercise-semantics.tsv"
CONCEPTS = ROOT / "inventory/concepts"


def decisions():
    rows = list(csv.DictReader(open(INV / "data/decisions.tsv"), delimiter="\t"))
    return {r["reference"]: r for r in rows}


def main():
    write = "--write" in sys.argv
    dec = decisions()
    term_map = {k[5:]: r["target"] for k, r in dec.items()
                if k.startswith("term:") and r["decision"] in ("created", "merged")}
    changes = []

    # 1. sidecar
    text = SIDECAR.read_text()

    new = re.sub(r"term:([a-z0-9]+(?:-[a-z0-9]+)*)", lambda m: term_map.get(m.group(1), m.group(0)), text)
    n = sum(1 for _ in re.finditer(r"term:", text)) - sum(1 for _ in re.finditer(r"term:", new))
    changes.append((SIDECAR, text, new, f"{n} term links rewritten"))

    # 2-4. concept records
    # only the ids this claim records (stale comments about other ids are left to their owners)
    recorded = {r["target"] for r in dec.values() if r["decision"] in ("created", "merged")}
    for p in sorted(CONCEPTS.glob("*.toml")):
        old = p.read_text()
        s = old
        if p.stem == "algorithm-7-2-2-1n":
            s = s.replace('to = "bitwise-operations"', 'to = "bitwise-boolean-operations"')
        if p.stem == "ferrers-diagram":
            s = s.replace('aliases = ["Durfee square (largest square subarray)"]', 'aliases = []')

        def fix(m):
            parts = [x.strip() for x in m.group(1).split(",")]
            keep = []
            for x in parts:
                head = x.split(" ")[0]
                tid = head[5:] if head.startswith("term:") else head
                if tid in recorded or tid == "bitwise-operations" or term_map.get(tid) in recorded:
                    continue
                keep.append(x)
            if not keep:
                return "# targets not (yet) recorded as concepts: none"
            return "# targets not (yet) recorded as concepts: " + ", ".join(keep)
        s = re.sub(r"^# targets not \(yet\) recorded as concepts: (.*)$", fix, s, flags=re.M)
        if s != old:
            changes.append((p, old, s, "references updated"))
    for p, old, new, what in changes:
        if old != new:
            print(f"{p.relative_to(ROOT)}: {what}")
            if write:
                p.write_text(new)


if __name__ == "__main__":
    main()

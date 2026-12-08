"""Apply the frozen location rule (LOG.md) to err1/err2/err3 rows; write data/changes.tsv.

Changes only `unit`, `item` and `standing`; every other field and the row order stay as they are.
Usage, from the repository root: python3 -I research/errata/v1-v3-contents-units/tools/apply.py [--dry]
"""
import csv, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from spans import locate, load

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[2]
FILES = (("v1", "err1"), ("v2", "err2"), ("v3", "err3"))
dry = "--dry" in sys.argv
over = {r["id"]: r for r in csv.DictReader(open(HERE / "data/overrides.tsv", newline=""), delimiter="\t")}


def same_start_ancestors(vol, unit):
    """Entries starting on the same page as `unit` and enclosing it (4.5 for 4.5.1)."""
    starts = dict(load(vol))
    u = unit.split(":")[1]
    return {f"{vol}:{a}" for a, s in starts.items() if u.startswith(a + ".") and s == starts[u]}


def decide(vol, r):
    """(unit, item, standing, rule) for one row."""
    unit, item, st = r["unit"], r["item"], r["standing"]
    if r["id"] in over:
        o = over[r["id"]]
        return (unit if o["unit"] == "keep" else o["unit"], item if o["item"] == "keep" else o["item"],
                st if o["standing"] == "keep" else o["standing"], "override")
    if not r["page"].isdigit():
        return unit, item, st, "roman: untouched"
    loc = locate(vol, int(r["page"]))
    if loc[0] == "before":
        return unit, item, st, "before first entry: untouched"
    if loc[0] == "interior":
        u = f"{vol}:{loc[1]}"
        if loc[1] == "answers":
            if unit in (vol, "unknown"):
                return u, item, "observed", "R3 answers zone"
            return unit, item, st, "R3 answers zone: section kept"
        if unit == u:
            return unit, item, "observed", "R1 interior"
        if st == "observed" and unit == vol:
            return u, item, "observed", "R1 interior: work level refined"
        m = re.match(rf"^{re.escape(unit)}:((?:ex|ans)-.+)$", item) if unit not in (vol, "unknown") else None
        m = m or re.match(rf"^{vol}:p{r['page']}:(ex-.+)$", item)
        new_item = f"{u}:{m.group(1)}" if m else item
        return u, new_item, "observed", "R1 interior: unit changed"
    _, p, e = loc
    P, E = f"{vol}:{p}", f"{vol}:{e}"
    if unit == P and re.match(rf"^{re.escape(P)}:ex-", item):
        return unit, item, "observed", "R2 boundary: exercise closes the previous section"
    if unit in {P, E} | same_start_ancestors(vol, E):
        return unit, item, st, "R2 boundary: kept"
    return unit, item, st, "R2 boundary: undecided"


changes = []
for vol, src in FILES:
    for path in sorted((ROOT / f"inventory/errata/{src}.textxt").glob("*.tsv")):
        lines = path.read_text(encoding="utf-8").splitlines()
        header = lines[0].split("\t")
        iu, ii, ist = header.index("unit"), header.index("item"), header.index("standing")
        out = [lines[0]]
        for line in lines[1:]:
            f = line.split("\t")
            r = dict(zip(header, f))
            u, i, s, rule = decide(vol, r)
            if (u, i, s) != (r["unit"], r["item"], r["standing"]):
                changes.append((r["id"], r["page"], r["unit"], r["item"], r["standing"], u, i, s, rule))
            f[iu], f[ii], f[ist] = u, i, s
            out.append("\t".join(f))
        if not dry:
            path.write_text("\n".join(out) + "\n", encoding="utf-8")
with open(HERE / "data/changes.tsv", "w", newline="") as fh:
    fh.write("id\tpage\told_unit\told_item\told_standing\tunit\titem\tstanding\trule\n")
    for c in changes:
        fh.write("\t".join(c) + "\n")
print(len(changes), "rows changed")

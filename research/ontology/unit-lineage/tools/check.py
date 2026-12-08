"""Check the unit-lineage rules R1-R4 (research/ontology/unit-lineage/LOG.md) over every unit record.

Usage: python3 -I research/ontology/unit-lineage/tools/check.py [--census OUT.tsv]
Prints one line per problem and a summary; exit status 1 if any problem.
"""
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
UNITS = ROOT / "inventory" / "units"
HARDCOVER = {"v1", "v2", "v3", "v4a", "v4b"}
SENTINELS = {"none", "pending", "unknown"}


def stage(work: str) -> str:
    if work in HARDCOVER:
        return "hardcover"
    if work.startswith("pf"):
        return "draft"
    return "fascicle"


def load():
    recs = {}
    for f in sorted(UNITS.glob("*/*.toml")):
        d = tomllib.loads(f.read_text(encoding="utf-8"))
        recs[d["id"]] = (f.relative_to(ROOT), d)
    return recs


def main(argv):
    recs = load()
    probs = []
    census = []
    for uid, (path, d) in recs.items():
        work = d["work"]
        st = stage(work)
        inc = d.get("incorporated_into")
        census.append((uid, st, repr(inc), d.get("draft_predecessor", ""), d.get("fascicle_predecessor", ""), d.get("aligned_from", "")))
        # R2: value set
        if inc in SENTINELS:
            if st == "hardcover" and inc != "none":
                probs.append((path, "R2", f"hardcover unit has incorporated_into = {inc!r}, expected 'none'"))
            if inc == "none" and st != "hardcover":
                probs.append((path, "R2", "'none' is only for hardcover volumes"))
        elif not isinstance(inc, str) or inc not in recs:
            # work-level records point to a work id, which is a _work record's id
            probs.append((path, "R2", f"incorporated_into {inc!r} is neither a sentinel nor an inventoried unit"))
        else:
            tw = recs[inc][1]["work"]
            tst = stage(tw)
            # R1: immediate next stage
            if st == "hardcover":
                probs.append((path, "R1", "a hardcover unit names a later unit"))
            elif st == "fascicle" and tst != "hardcover":
                probs.append((path, "R1", f"fascicle unit points to {tst} {inc}"))
            elif st == "draft":
                if tst == "draft":
                    probs.append((path, "R1", f"draft points to draft {inc}"))
                if tst == "hardcover":
                    # skips the fascicle stage if a printed fascicle unit names this draft
                    skipped = [o for o, (_, od) in recs.items() if od.get("draft_predecessor") == uid
                               or (od.get("aligned_from") == uid and stage(od["work"]) == "fascicle")]
                    tgt = recs[inc][1]
                    fp = tgt.get("fascicle_predecessor")
                    if skipped or fp:
                        probs.append((path, "R1", f"draft skips the printed fascicle stage ({', '.join(skipped) or fp}) to {inc}"))
        # R3: inverses agree
        for key, want in (("draft_predecessor", "fascicle"), ("fascicle_predecessor", "hardcover")):
            p = d.get(key)
            if p is None:
                continue
            if st != want:
                probs.append((path, "R3", f"{key} on a {st} unit"))
            if p not in recs:
                probs.append((path, "R3", f"{key} {p} is not an inventoried unit"))
            elif recs[p][1].get("incorporated_into") != uid:
                probs.append((path, "R3", f"{key} {p} has incorporated_into = {recs[p][1].get('incorporated_into')!r}, not {uid}"))
        # R4: aligned_from names a draft unit
        a = d.get("aligned_from")
        if a is not None and (a not in recs or stage(recs[a][1]["work"]) != "draft"):
            probs.append((path, "R4", f"aligned_from {a} is not an inventoried draft unit"))
    for p in probs:
        print("\t".join(map(str, p)))
    print(f"{len(recs)} unit records; {len(probs)} problems", file=sys.stderr)
    if "--census" in argv:
        out = Path(argv[argv.index("--census") + 1])
        with out.open("w", encoding="utf-8") as fh:
            fh.write("unit\tstage\tincorporated_into\tdraft_predecessor\tfascicle_predecessor\taligned_from\n")
            for row in sorted(census):
                fh.write("\t".join(row) + "\n")
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

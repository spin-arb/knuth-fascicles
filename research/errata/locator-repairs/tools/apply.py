"""Apply data/changes.tsv to inventory/errata rows: each change names a row id, a column, the
value it must currently hold, and the new value. Refuses any row whose current value differs, so a
rerun on repaired rows is a no-op check and nothing is changed by guesswork.

Usage (from the repository root): python3 research/errata/locator-repairs/tools/apply.py [--check]
"""
import csv, glob, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHANGES = os.path.join(HERE, "data", "changes.tsv")


def main(check):
    want = {}
    for c in csv.DictReader(open(CHANGES), delimiter="\t"):
        key = (c["id"], c["column"])
        assert key not in want, key
        want[key] = (c["old"], c["new"])
    files = {}
    for c_id, _ in want:
        files.setdefault(c_id.rsplit(":", 1)[0], None)
    done = set()
    for src in files:
        for path in sorted(glob.glob(os.path.join("inventory", "errata", src, "*.tsv"))):
            lines = open(path, encoding="utf-8").read().split("\n")
            head = lines[0].split("\t")
            changed = False
            for i, line in enumerate(lines[1:], 1):
                if not line:
                    continue
                cells = line.split("\t")
                for col_i, col in enumerate(head):
                    key = (cells[0], col)
                    if key not in want:
                        continue
                    old, new = want[key]
                    if cells[col_i] == new:
                        done.add(key)
                        continue
                    assert cells[col_i] == old, (key, cells[col_i], old)
                    if not check:
                        cells[col_i] = new
                        changed = True
                        done.add(key)
                lines[i] = "\t".join(cells)
            if changed:
                open(path, "w", encoding="utf-8").write("\n".join(lines))
    missing = sorted(set(want) - done)
    print("changes %d, applied or already present %d, outstanding %d" % (len(want), len(done), len(missing)))
    for m in missing:
        print("OUTSTANDING", *m)
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv))

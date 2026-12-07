"""Apply this investigation's verdicts (data/verdicts.tsv) to inventory/errata/err4f4.textxt/*.tsv.
Only the columns named in a verdict row are changed; every other byte of the TSVs is kept.
Usage: python3 -I apply.py VERDICTS ERRATA_DIR"""
import csv, glob, sys

verdicts = {r["id"]: r for r in csv.DictReader(open(sys.argv[1], encoding="utf-8"), delimiter="\t")}
cols = ["unit", "item", "concepts", "standing", "summary"]
done = set()
for path in sorted(glob.glob(sys.argv[2].rstrip("/") + "/*.tsv")):
    lines = open(path, encoding="utf-8").read().split("\n")
    head = lines[0].split("\t")
    out = [lines[0]]
    for line in lines[1:]:
        f = line.split("\t")
        if len(f) == len(head) and f[0] in verdicts:
            v = verdicts[f[0]]
            for c in cols:
                if v.get(c):
                    f[head.index(c)] = v[c]
            done.add(f[0])
        out.append("\t".join(f))
    open(path, "w", encoding="utf-8").write("\n".join(out))
missing = set(verdicts) - done
print(f"applied {len(done)} verdicts; missing {sorted(missing)}")
sys.exit(1 if missing else 0)

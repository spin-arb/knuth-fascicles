"""Draw the frozen sample: 50 of the err1.textxt rows, random.seed(20261207), file order."""
import csv, glob, random, sys
ROWS = sorted(glob.glob("inventory/errata/err1.textxt/*.tsv"))

def rows():
    out = []
    for f in ROWS:
        with open(f, newline="") as fh:
            out += list(csv.DictReader(fh, delimiter="\t"))
    return sorted(out, key=lambda r: int(r["id"].split(":")[1]))

if __name__ == "__main__":
    rs = rows()
    random.seed(20261207)
    pick = sorted(random.sample(range(len(rs)), 50))
    for i in pick:
        print(rs[i]["id"].split(":")[1])

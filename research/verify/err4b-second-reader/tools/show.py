"""Print head, body and row for sampled ordinals (reading aid). Usage: show.py N [N...]"""
import csv, glob, re, sys
L = open("sources/knuth/errata/err4b.textxt", encoding="latin-1").read().split("\n")
H = [i for i, l in enumerate(L) if re.match(r"^\\(bugonpage|amendpage|improvepage|planforpage)[^#]", l)]
R = {}
for f in glob.glob("inventory/errata/err4b.textxt/*.tsv"):
    for r in csv.DictReader(open(f), delimiter="\t"):
        R[r["id"]] = r
for n in map(int, sys.argv[1:]):
    i = H[n - 1]
    j = H[n] if n < len(H) else i + 15
    j = min(j, i + 14)
    print("=" * 8, n, "line", i + 1)
    print("\n".join(L[i:j]))
    r = R["err4b.textxt:%d" % n]
    print("ROW:", r["item"], "|", r["nature"], "|", r["concepts"], "|", r["standing"], "|", r["summary"])

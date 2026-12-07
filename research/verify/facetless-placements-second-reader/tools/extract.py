"""Extract the facets of the 22 concepts from inventory/concepts at the current checkout."""
import sys, tomllib, csv
IDS = """algorithm-7-2-2-2s algorithm-7-2-2-4b algorithm-7-2-2-4c algorithm-7-2-2-4e-plus
algorithm-7-2-2-4f algorithm-7-2-2-4h algorithm-7-2-2-4w algorithm-7-2-2-8p bytewise-comparison
cycle-cover dancing-cells delta-tree floating-point-rounding fullswap greatest-common-divisor
lagged-generator-stream-separation online-mean-and-variance ran-array-generator
rookwise-connectivity shift-and-save-or-bump-digraph simpath subtractive-lagged-fibonacci-generator""".split()
w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
w.writerow(["concept", "scheme", "code", "match", "standing", "evidence"])
for i in IDS:
    r = tomllib.load(open(f"inventory/concepts/{i}.toml", "rb"))
    for f in r["facets"]:
        w.writerow([i, f["scheme"], f["code"], f["match"], f["standing"], f["evidence"].replace("\t", " ")])

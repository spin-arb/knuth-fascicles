"""Apply the second reading's verdicts to the concept records (text edit of the one content line).
Usage: python3 -I apply.py REPO_ROOT"""
import csv, sys, tomllib, os
root = sys.argv[1]
R = "research/verify/pf0b-content-second-reader"
SR = "second reading 2026-12-08"
# key -> (verdict, raise_to_observed, note)
V = {
 "boolean-function-classification#2": ("agrees", True, f"{SR}: every value of Tables 3-5 (p.33) and the class sizes of (95) (p.32) re-read in the pinned draft (text layer; fasc0b.ps.gz digest checked) and reproduced by independent code (lists by top-variable splitting, explicit orbits, Burnside with signed union-find and inclusion-exclusion; {R}/data/tables-output.txt, extras-output.txt)"),
 "boolean-function-classification#3": ("agrees", False, f"{SR}: reproduced independently (2646 monotone self-dual, 1684 threshold among them, 30 and 21 S6-classes, 21 NPN classes; {R}/data/orb6-classes-*.txt); the reading of 'both' remains an interpretation, not printed"),
 "boolean-function-classification#4": ("agrees-in-part", False, f"{SR}: Horn = 2 x (AND-closed families containing 1..1) reproduced for n <= 4 ({R}/data/extras-output.txt); the OEIS identifications were not re-fetched"),
 "boolean-normal-forms#4": ("agrees", False, f"{SR}: (29) re-read on a render of p.8 and the five maximal subcubes and the least cover of 4 reproduced ({R}/data/readback2-output.txt); minimality is not printed"),
 "boolean-normal-forms#7": ("agrees", True, f"{SR}: (32) read on a 300 dpi render of p.10; unsatisfiability, two solutions for each 7-subset and the forced 001 reproduced ({R}/data/readback2-output.txt)"),
 "horn-function#8": ("agrees-in-part", False, f"{SR}: the halving reproduced for n <= 4 and the Horn row for n <= 5 ({R}/data/extras-output.txt, tables-output.txt); OEIS A102896 not re-fetched"),
 "krom-function#4": ("agrees", True, f"{SR}: 224716 and 3028 re-read on p.33 and reproduced by top-variable splitting (not by testing all 2^32 functions); 2CNF-definable = median-closed for n <= 3 reproduced ({R}/data/tables-output.txt, extras-output.txt)"),
 "median-algebra#5": ("agrees", True, f"{SR}: (50)-(55), (64), (65) for s <= 6 and (67) for m <= 4 re-read on pp.19-22 and checked on bits ({R}/data/readback2-output.txt)"),
 "monotone-boolean-function#5": ("agrees", True, f"{SR}: 7581, 210 and 7828354 re-read on p.33 and reproduced ({R}/data/tables-output.txt)"),
 "self-dual-boolean-function#4": ("agrees", True, f"{SR}: 1088, 83, 6385408, 109950 and 2646 re-read on p.33 and reproduced by Burnside with a signed union-find and by f0 <= dual(f0) ({R}/data/tables-output.txt)"),
 "symmetric-boolean-function#3": ("agrees", True, f"{SR}: (91) and (92) read on 300 dpi renders of pp.31-32; (91) on all 4096 inputs with the printed 13 counts, (92) for m = 1..4 ({R}/data/readback2-output.txt)"),
 "theorem-7-1-1c#3": ("agrees", True, f"{SR}: (67) re-read on p.22 and checked on bits for m = 2, 3, 4 ({R}/data/readback2-output.txt)"),
 "theorem-7-1-1h#2": ("agrees", True, f"{SR}: reproduced (Horn-CNF-definable = AND-closed for n <= 3; the Horn row of Table 3 for n <= 5 by top-variable splitting; {R}/data/extras-output.txt, tables-output.txt)"),
 "theorem-7-1-1k#4": ("agrees", False, f"{SR}: reproduced from my own encoding of (37) (16 clauses, unsatisfiable; without v 22 implications, 6 strong components and 110000 the only solution; dropping any comedian but w satisfiable; {R}/data/readback2-output.txt); the counts and 110000 are printed on pp.15-16, the dropping test is ours"),
 "theorem-7-1-1p#4": ("agrees", True, f"{SR}: g10 = <vwxyz> on all 32 inputs, 2046 printed on p.18 and reproduced, (47), (49), (65) checked ({R}/data/readback2-output.txt)"),
 "theorem-7-1-1s#2": ("agrees", True, f"{SR}: reproduced (2CNF-definable = median-closed for n <= 3; the Krom row for n <= 5 by top-variable splitting; {R}/data/extras-output.txt, tables-output.txt)"),
 "theorem-7-1-1t#3": ("agrees", True, f"{SR}: Theorem T re-read on p.31 and the n = 3, 4 instances reproduced with LP threshold tests ({R}/data/extras-output.txt)"),
 "threshold-function#7": ("agrees", False, f"{SR}: 3287 positive (LP), 94572, 1720, 63 and the |w| <= 4 / 5 reach (62572 / 94572) reproduced ({R}/data/extras-output.txt, orb6-reach-output.txt, tables-output.txt); 3287 and the reach counts are not printed"),
 "threshold-function#8": ("agrees", False, f"{SR}: 1, 1, 2, 3, 5, the 32000 and the example reproduced ({R}/data/orb6-reach-output.txt, extras-output.txt); an extension, not printed"),
}
NOT = ["algorithm-7-1-1c#5", "algorithm-7-1-1h#6", "corollary-7-1-1c#2", "horn-function#5", "median-graph#5",
       "theorem-7-1-1f#5", "threshold-function#5", "boolean-function-classification#5"]
rows = list(csv.DictReader(open(os.path.join(root, R, "data/items.tsv")), delimiter="\t"))
out = ["key\tverdict\tstanding_after\tnote"]
for row in rows:
    k = row["key"]; path = os.path.join(root, "inventory/concepts", row["concept"] + ".toml")
    if k not in V:
        out.append(f"{k}\tnot-attempted\tprovisional\t" + ("a limitation statement; still true after this reading" if k.endswith("classification#5") else "not attempted within budget"))
        continue
    verdict, up, note = V[k]
    item = tomllib.load(open(path, "rb"))["content"][int(row["index"])]
    lines = open(path).read().split("\n")
    hits = [i for i, l in enumerate(lines) if l.lstrip().startswith("{ kind") and f'text = "{item["text"]}"'.replace("\\", "\\\\") in l.replace("\\\"", "\"") or (item["text"][:60] in l and l.lstrip().startswith("{ kind"))]
    assert len(hits) == 1, (k, hits)
    l = lines[hits[0]]
    assert 'standing = "provisional"' in l and l.count('evidence = "') == 1
    if up: l = l.replace('standing = "provisional"', 'standing = "observed"')
    i = l.index('evidence = "') + len('evidence = "'); j = l.index('"', i)
    l = l[:j] + "; " + note + l[j:]
    lines[hits[0]] = l
    open(path, "w").write("\n".join(lines))
    assert tomllib.load(open(path, "rb"))["content"][int(row["index"])]["standing"] == ("observed" if up else "provisional")
    out.append(f"{k}\t{verdict}\t{'observed' if up else 'provisional'}\t{note}")
open(os.path.join(root, R, "data/verdicts.tsv"), "w").write("\n".join(out) + "\n")
print("\n".join(o.split("\t")[0] + " " + o.split("\t")[1] + " " + o.split("\t")[2] for o in out))

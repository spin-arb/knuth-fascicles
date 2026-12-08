"""Append the dated second-reading note to the seven items in data/verdicts.tsv (text edit, no reformatting)."""
import csv, re, sys, tomllib
NOTES = {
 "algorithm-7-1-1c": "second reading 2026-12-08: (35) re-encoded and Algorithm C re-implemented from C1-C6; 88 pairs equal answer 46 as read on p.59, -E true, ++ and *- false (research/verify/pf0b-readbacks-second-reader/data/horn-grammar-N7.txt)",
 "horn-function": "second reading 2026-12-08: core 148 of 275 and 88 pairs reproduced; the core equals the propositions realised by all 664840 expressions of length <= 7 (research/verify/pf0b-readbacks-second-reader/data/horn-grammar-N7.txt)",
 "algorithm-7-1-1h": "second reading 2026-12-08: own literal implementation agrees with distance-projection labels on the same graph families and 200 random reduced 2CNF median sets, and gives Table 2's labels up to column order (research/verify/pf0b-readbacks-second-reader/data/median-output.txt)",
 "corollary-7-1-1c": "second reading 2026-12-08: pattern 10**0** and geodesic closure both give {c, d, e, g, h}, read on p.23 (research/verify/pf0b-readbacks-second-reader/data/median-output.txt)",
 "median-graph": "second reading 2026-12-08: (63), <bgh>, the hull example and Fig. 7 reproduced from renders of pp.20-23; Theorem G checked on all 4096 cube pairs (research/verify/pf0b-readbacks-second-reader/data/median-output.txt)",
 "theorem-7-1-1f": "second reading 2026-12-08: 36 relations equal (71), (72) checked, and all 18 constructed clusters equal (74) as read on p.28; 128 inputs onto the 12 labels, each fixed; (70) from (69) (research/verify/pf0b-readbacks-second-reader/data/theorem-f-output.txt)",
 "threshold-function": "second reading 2026-12-08: (81)-(82) on 2000 random cases, b = 225028, (89) on all 2^20 inputs, (88) on 64, and 20 and 150 by weight enumeration reproduced (research/verify/pf0b-readbacks-second-reader/data/threshold-output.txt)",
}
for row in csv.DictReader(open(sys.argv[1]), delimiter="\t"):
    path = f"inventory/concepts/{row['record']}.toml"
    d = tomllib.load(open(path, "rb")); item = d["content"][int(row["index"])]
    ev = item["evidence"]; assert "second reading" not in ev and item["standing"] == "provisional"
    s = open(path).read()
    old = f'evidence = "{ev}"'
    assert s.count(old) == 1, (path, s.count(old))
    s = s.replace(old, f'evidence = "{ev}; {NOTES[row["record"]]}"')
    open(path, "w").write(s)
    assert tomllib.load(open(path, "rb"))["content"][int(row["index"])]["evidence"].endswith(NOTES[row["record"]])
    print("annotated", path)

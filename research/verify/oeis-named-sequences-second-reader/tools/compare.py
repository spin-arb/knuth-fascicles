"""Re-compare #87's facets and 'no entry' verdicts against this reading's fresh OEIS pins.
Prints one TSV row per check to stdout."""
import csv, json, os, sys
F = "../../crosswalk/oeis-named-sequences/data/facets.tsv"
def load(name):
    p = f"data/oeis/{name}.json"
    if not os.path.exists(p): return "MISSING"
    return json.load(open(p)) or []
def contiguous(data, terms):
    d = [int(x) for x in data.split(",")]
    t = [int(x) for x in terms.split(",")]
    return [i for i in range(len(d) - len(t) + 1) if d[i:i+len(t)] == t]
out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
out.writerow(["check", "subject", "code", "first_reading", "this_reading", "agree", "evidence"])
for r in csv.DictReader(open(F), delimiter="\t"):
    e = load("id-" + r["code"])
    if e == "MISSING": out.writerow(["facet", r["concept"], r["code"], r["match"], "not fetched", "unknown", ""]); continue
    e = e[0]; off = int(e["offset"].split(",")[0])
    pos = contiguous(e["data"], r["quoted"])
    idx = [p + off for p in pos]
    ok_terms = bool(pos)
    ok_off = r["first_index"] == "-" or int(r["first_index"]) in idx
    ok_entryoff = int(r["entry_offset"]) == off
    out.writerow(["facet", r["concept"], r["code"], f"{r['match']}; first index {r['first_index']}; entry offset {r['entry_offset']}",
                  f"terms contiguous at index {idx}; entry offset {off}; name {e['name'][:90]!r}",
                  "yes" if ok_terms and ok_off and ok_entryoff else "NO", f"data/oeis/id-{r['code']}.json"])

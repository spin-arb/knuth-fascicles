"""Apply data/verdicts.tsv to the concept records, editing only the facet lines in range.

usage: apply.py data/verdicts.tsv   (run from the repository root)
agree / agree-note: standing provisional -> observed, evidence gains the second-reading clause.
disagree: match corrected, standing stays provisional, evidence gains the reason.
Each facet is one line in the records; the line is matched by scheme and code and must be unique."""
import csv, re, sys, tomllib
SLUG = "crosswalk pf6a-msc-ccs-second-reading"
by = {}
for r in csv.DictReader(open(sys.argv[1]), delimiter="\t"):
    by.setdefault(r["concept"], []).append(r)
for cid, rows in by.items():
    path = f"inventory/concepts/{cid}.toml"
    lines = open(path, encoding="utf-8").read().split("\n")
    for r in rows:
        pat = f'scheme = "{r["scheme"]}", code = "{r["code"]}"'
        hits = [i for i, l in enumerate(lines) if pat in l]
        if len(hits) != 1:
            sys.exit(f"{cid} {r['code']}: {len(hits)} lines")
        i = hits[0]; l = lines[i]
        assert f'match = "{r["match"]}"' in l and 'standing = "provisional"' in l, l
        if r["verdict"] in ("agree", "agree-note"):
            add = (f"; second reading ({SLUG}): code and scope re-read in the pinned file, "
                   f"concept read on {r['page']}, match agreed")
            l = l.replace('standing = "provisional"', 'standing = "observed"')
        elif r["verdict"] == "disagree":
            add = (f"; second reading ({SLUG}) corrected {r['match']} to {r['new_match']}: "
                   + r["note"].replace('"', "'"))
            l = l.replace(f'match = "{r["match"]}"', f'match = "{r["new_match"]}"')
        else:
            continue
        l = re.sub(r'(evidence = ".*?)(" \},?\s*)$', lambda m: m.group(1) + add + m.group(2), l)
        assert add in l, l
        lines[i] = l
    open(path, "w", encoding="utf-8").write("\n".join(lines))
    tomllib.load(open(path, "rb"))

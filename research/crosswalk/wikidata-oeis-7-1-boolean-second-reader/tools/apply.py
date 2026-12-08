"""Apply data/facet-verdicts.tsv to the concept files (one inline-table line per facet).

usage: python3 -I tools/apply.py REPO_ROOT
agree   -> standing observed; evidence gains this reader's check after the first reader's text.
correct -> match replaced, standing stays provisional; evidence gains the correction and reason.
held    -> standing stays provisional; evidence gains the note.
Each file is re-parsed after writing and compared facet by facet with the intended result.
"""
import csv, os, re, sys, tomllib, json
root = sys.argv[1]
here = "research/crosswalk/wikidata-oeis-7-1-boolean-second-reader"
first = "research/crosswalk/wikidata-oeis-7-1-boolean/"
INV = "classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader"
wd = {b["item"]["value"].rsplit("/", 1)[1]: b for b in json.load(open(os.path.join(root, here, "data/wikidata-items-2026-12-08.json")))["results"]["bindings"]}
rows = list(csv.DictReader(open(os.path.join(root, here, "data/facet-verdicts.tsv")), delimiter="\t"))
def esc(s): return s.replace("\\", "\\\\").replace('"', '\\"')
by = {}
for r in rows: by.setdefault(r["concept"], []).append(r)
changed = 0
for c, rs in by.items():
    path = os.path.join(root, "inventory/concepts", c + ".toml")
    lines = open(path).read().split("\n")
    want = {}
    for r in rs:
        s, code = r["scheme"], r["code"]
        if s == "wikidata":
            what = f"item {code} label '{wd[code]['label']['value']}' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ({here}/data/wikidata-items-2026-12-08.json)"
        elif s == "wikipedia":
            what = f"title {code} re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ({here}/data/wikidata-items-2026-12-08.json)"
        else:
            what = f"entry {code} re-fetched 2026-12-08 ({here}/data/oeis/{code}.json, digest in data/pins.sha256) and its terms compared with the record's values by this reader's tools/check.py (data/check-a.tsv)"
        pages = f"pages read: {r['pages']} (data/probe.txt)"
        if r["verdict"] == "agree":
            add = f"; second reading 2026-12-08 ({INV}): {what}; {pages}; match judged agree" + ("" if r["note"] == "agree" else f" ({r['note'][7:] if r['note'].startswith('agree; ') else r['note']})") + f"; match strength is a classification judgement ({here}/data/facet-verdicts.tsv)"
            st, m = "observed", r["match"]
        elif r["verdict"] == "correct":
            add = f"; second reading 2026-12-08 ({INV}): {what}; {pages}; match corrected from {r['match']} to {r['new_match']}: {r['note']}; one reader for the correction, so still provisional; match strength is a classification judgement ({here}/data/facet-verdicts.tsv)"
            st, m = "provisional", r["new_match"]
        else:
            add = f"; second reading 2026-12-08 ({INV}): {what}; {pages}; {r['note']}; match strength is a classification judgement ({here}/data/facet-verdicts.tsv)"
            st, m = "provisional", r["match"]
        hits = [i for i, l in enumerate(lines) if f'scheme = "{s}", code = "{esc(code)}"' in l and first in l]
        assert len(hits) == 1, (c, s, code, hits)
        i = hits[0]; l = lines[i]
        assert f'match = "{r["match"]}"' in l and 'standing = "provisional"' in l, (c, code)
        l = l.replace(f'match = "{r["match"]}"', f'match = "{m}"', 1).replace('standing = "provisional"', f'standing = "{st}"', 1)
        assert l.endswith('" },') or l.endswith('" }'), l[-20:]
        tail = '" },' if l.endswith('" },') else '" }'
        l = l[: -len(tail)] + esc(add) + tail
        lines[i] = l
        want[(s, code)] = (m, st, add)
    open(path, "w").write("\n".join(lines))
    rec = tomllib.load(open(path, "rb"))
    got = {(f["scheme"], f["code"]): f for f in rec["facets"]}
    for k, (m, st, add) in want.items():
        f = got[k]
        assert f["match"] == m and f["standing"] == st and f["evidence"].endswith(add), (c, k)
        changed += 1
print(f"{changed} facets written and re-parsed in {len(by)} files")

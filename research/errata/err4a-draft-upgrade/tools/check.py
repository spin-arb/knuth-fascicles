#!/usr/bin/env python3
"""Re-check data/verdicts.tsv against the vendored err4a TeX, the inventory rows and the drafts.

For every verdict: the TeX head (found by the row's printed key) gives the row's page and an answer
number equal to the row's item number. For rule `reading`, the entry's old reading (TeX stripped,
lower-cased, letters the drafts' text layer drops removed) must occur in the draft text within
the answer's first 120 lines (sources/cache/fasc*.txt, as in README). Prints problems; exit 1 if any.
Run from the repository root: python3 -I research/errata/err4a-draft-upgrade/tools/check.py
"""
import csv, glob, re, sys

D = "research/errata/err4a-draft-upgrade/"
tex = open("sources/knuth/errata/err4a.textxt", encoding="latin-1").read()
ents = [e for e in re.split(r"(?=^\\(?:bugonpage|amendpage|improvepage|planforpage))", tex, flags=re.M)
        if re.match(r"\\(bugonpage|amendpage|improvepage|planforpage)", e)]
inv = {}
for p in glob.glob("inventory/errata/err4a.textxt/*.tsv"):
    with open(p) as f:
        for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            inv[r["id"]] = r
SEC = {"pf3b": {"7.2.1.4": 1, "7.2.1.5": 2}}

def norm(s):
    s = re.sub(r"\\[a-zA-Z]+", " ", s)
    s = re.sub(r"[^a-z0-9]", "", s.lower())
    return re.sub(r"[cfil]", "", s)  # ligatures and the c glyph are lost in the text layer

def answer_text(draft, n, occurrence=1):
    pages = open(f"sources/cache/fasc{draft[2:]}.txt", errors="replace").read().split("\f")
    start = next(i for i, p in enumerate(pages) if "ANSWERS TO EXERCISES" in p)
    lines = "\f".join(pages[start:]).split("\n")
    hits = [i for i, l in enumerate(lines) if re.match(r"^\s{0,6}" + n + r"\.\s", l)]
    i = hits[occurrence - 1]
    return "\n".join(lines[i:i + 120])

bad = 0
for v in csv.DictReader(open(D + "data/verdicts.tsv"), delimiter="\t", quoting=csv.QUOTE_NONE):
    r = inv[v["id"]]
    key = r["printed_key"].rsplit(" (", 1)[0]
    m = [e for e in ents if e.split(None, 1)[1].startswith(key)]
    if len(m) != 1:
        print(v["id"], "head not unique", len(m)); bad += 1; continue
    e = m[0]
    if r["page"] != key.split()[0][3:].rstrip(","):
        print(v["id"], "page", r["page"], key); bad += 1
    n = re.search(r"ans-(\d+)", r["item"]).group(1)
    if "answer" in key and not re.search(r"answers?\s*\{?" + n + r"\b", key):
        print(v["id"], "answer number", n, key); bad += 1
    if r["standing"] != v["standing"]:
        print(v["id"], "standing not applied"); bad += 1
    if v["rule"] == "reading":
        body = e.split("\n", 1)[1]
        old = body.split("\\becomes")[0]
        old = old.split("\\dots")[0]
        sec = r["unit"].split(":")[1]
        occ = SEC.get(v["draft"], {}).get(sec, 1)
        print(v["id"], "probe", repr(norm(old)[:40])) if "-v" in sys.argv else None
        if norm(old)[:40] not in norm(answer_text(v["draft"], n, occ)):
            print(v["id"], "reading not found automatically:", old.strip()[:60]); bad += 1
print("checked", sum(1 for _ in open(D + "data/verdicts.tsv")) - 1, "problems", bad)
sys.exit(1 if bad else 0)

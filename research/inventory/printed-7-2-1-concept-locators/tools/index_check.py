#!/usr/bin/env python3
"""Check (b): the carried pages against err4a.textxt's index amendments (printed Volume 4A pages).

For each located record, predicted v4a pages = every pf2a/pf2b/pf3a/pf3b page the record locates
(content `at` pages, else defining pages) carried through an observed v4a segment of the record's
section, plus the printed pages of its v4a item locators. For each index line of
sources/knuth/errata/err4a.textxt ("Head, ..., p, p--q. % nth"), take the head word (the whole head phrase,
singular, case-insensitive); for each located record whose text contains it, agreement = some predicted page is an
index page. Usage: index_check.py REPO_ROOT LOCATORS_TSV OUT_TSV"""
import csv, os, re, sys, tomllib
root, loc, out = sys.argv[1:4]
T = lambda p: list(csv.DictReader(open(os.path.join(root, p)), delimiter="\t"))
segs = [s for s in T("research/inventory/v4a-printed-units/data/segments.tsv") if s["standing"] == "observed" and s["draft"] in ("pf2a", "pf2b", "pf3a", "pf3b")]
defpg = {}
for r in T("research/inventory/v4f3-concepts-printed/data/defining-pages.tsv"):
    defpg.setdefault(r["concept"], []).append((r["draft"], r["section"], int(r["draft_page"])))
L = list(csv.DictReader(open(loc), delimiter="\t"))
recs = {}
for c in sorted({r["concept"] for r in L if r["printed_locator"]}):
    p = os.path.join(root, "inventory/concepts", c + ".toml")
    d = tomllib.load(open(p, "rb"))
    secs = {r["printed_locator"].split(":")[1] for r in L if r["concept"] == c and r["printed_locator"]}
    dp = [(m.group(1), int(m.group(2))) for x in d.get("content", []) for m in [re.match(r"(pf[23][ab]):p(\d+)$", x.get("at", ""))] if m]
    if not dp:
        dp = [(dr, pg) for dr, s, pg in defpg.get(c, [])]
    pages = set()
    for dr, pg in dp:
        for s in segs:
            if s["draft"] == dr and s["section"] in secs and int(s["dlo"]) <= pg <= int(s["dhi"]):
                pages.add(pg + int(s["olo"])); break
    for r in L:
        if r["concept"] == c and r["printed_locator"].count(":") == 2:
            a, _, b = re.search(r"printed p\.(\S+)", r["basis"]).group(1).partition("-")
            pages |= set(range(int(a), int(b or a) + 1))
    recs[c] = (open(p, encoding="utf-8").read(), pages)
rows = []
for n, line in enumerate(open(os.path.join(root, "sources/knuth/errata/err4a.textxt"), encoding="latin-1"), 1):
    m = re.match(r"^([A-Z][^,(]*?)[ ,(].*?((?:\d+(?:--\d+)?, )*\d+(?:--\d+)?)\. *%", line)
    if not m: continue
    w = re.sub(r"s$", "", m.group(1).strip())  # the whole head phrase, singular
    if len(w) < 4: continue
    idx = set()
    for t in m.group(2).split(", "):
        a, _, b = t.partition("--"); idx |= set(range(int(a), int(b or a) + 1))
    if not idx & set(range(281, 437)) | idx & set(range(679, 781)):
        continue  # index line cites no 7.2.1.1-7.2.1.5 page (text 281-436, answers 679-780)
    for c, (txt, pages) in recs.items():
        if re.search(rf"\b{re.escape(w)}", txt, re.I) and pages:
            rows.append((c, f"err4a.textxt:{n}", w, ",".join(map(str, sorted(idx))), ",".join(map(str, sorted(pages))), "agree" if pages & idx else "disagree"))
with open(out, "w") as f:
    f.write("concept\tindex_row\thead\tindex_pages\tpredicted_pages\tverdict\n")
    for r in rows: f.write("\t".join(r) + "\n")
for r in rows: print(*r, sep="  ")

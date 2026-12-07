"""Re-read every verdict row against the vendored TeX: the entry with the row's printed key exists
once, its macro gives the row's kind, its page gives the row's page, a numbered answer/exercise in
the key matches the row's item, and every concept id names an existing record.
Usage: python3 -I check.py REPO"""
import csv, glob, os, re, sys
root = sys.argv[1]
tex = open(f"{root}/sources/knuth/errata/err4f4.textxt", encoding="latin-1").read()
heads = re.findall(r"\\(bugonpage|amendpage|improvepage|planforpage) (4f4\.\S+) ([^\n]*)", tex)
kinds = {"bugonpage": "bug", "amendpage": "amendment", "improvepage": "improvement", "planforpage": "plan"}
ver = {r["id"] for r in csv.DictReader(open(f"{root}/research/errata/err4f4-pf4b-upgrade/data/verdicts.tsv"), delimiter="\t")}
rows = [r for p in glob.glob(f"{root}/inventory/errata/err4f4.textxt/*.tsv") for r in csv.DictReader(open(p), delimiter="\t")]
ok = bad = 0
for r in rows:
    if r["id"] not in ver: continue
    m = [h for h in heads if f"{h[1]} {h[2]}".strip() == r["printed_key"].strip()]
    errs = []
    if len(m) != 1: errs.append(f"key matches {len(m)}")
    else:
        mac, pg, rest = m[0]
        if kinds[mac] != r["kind"]: errs.append("kind")
        if pg.split(".", 1)[1] != r["page"]: errs.append("page")
        n = re.search(r"(answer|exercise) (\d+)", rest)
        if n and not r["item"].endswith(("ans-" if n.group(1) == "answer" else "ex-") + n.group(2)): errs.append("item")
    for c in r["concepts"].split(","):
        if c != "none" and not os.path.exists(f"{root}/inventory/concepts/{c}.toml"): errs.append(f"concept {c}")
    if errs: bad += 1; print(r["id"], errs)
    else: ok += 1
print(f"{ok}/{ok+bad} rows agree with the TeX")

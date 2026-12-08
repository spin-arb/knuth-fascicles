#!/usr/bin/env python3
"""Checks (a)-(c) of LOG.md and the fixed second-reader sample. Usage: checks.py REPO_ROOT"""
import csv, os, random, re, sys, tomllib

root = sys.argv[1]
D = os.path.join(root, "research/inventory/printed-pf7a-concept-locators/data")
R = lambda *a: os.path.join(root, *a)
loc = list(csv.DictReader(open(os.path.join(D, "locators.tsv"), encoding="utf-8"), delimiter="\t"))
unit = tomllib.load(open(R("inventory/units/v4f7/7.2.2.3.toml"), "rb"))
items = {it["id"]: it for k in ("algorithms", "theorems") for it in unit[k]}
pages = {r["concept"]: {int(x) for x in r["printed_pages"].split(",") if x} for r in loc}
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower().replace("ﬁ", "fi"))

# (a) item locators
out = ["check\tconcept\tprinted_item\tconcept_label\tprinted_label\tprinted_item_pages\tconcept_pages\tverdict"]
for r in loc:
    if r["printed_locator"].count(":") != 2: continue
    it = items[r["printed_locator"]]
    lab = it["label"].split(" (")[0]
    a, _, b = it["page"].partition("-"); ip = set(range(int(a), int(b or a) + 1))
    ok_label = norm(lab) in norm(r["label"]) or norm(lab.replace("Theorem", "Theorem 7.2.2.3").replace("Algorithm", "Algorithm 7.2.2.3").replace("Lemma", "Lemma 7.2.2.3").replace("Definition", "Definition 7.2.2.3")) in norm(r["label"])
    ok_page = bool(ip & pages[r["concept"]]) or any(abs(p - q) <= 1 for p in ip for q in pages[r["concept"]])
    out.append("\t".join(["a", r["concept"], r["printed_locator"], r["label"], it["label"], it["page"], r["printed_pages"], "agree" if ok_label and ok_page else f"label={ok_label} page={ok_page}"]))

# (b) printed index amendments (mapping frozen in LOG.md)
MAP = {"Active variables and bindings": ["domain-filtering", "algorithm-7-2-2-3d"],
       "Compact Maltsev stubs": ["maltsev-operation"],
       "Compact stub for an NU polymorphism": ["near-unanimity-operation", "algorithm-7-2-2-3n"],
       "Domain consistency": ["domain-filtering", "generalized-arc-consistency"],
       "Forward consistency": ["domain-filtering", "generalized-arc-consistency"],
       "Multivalued encoding": ["csp-sat-translation"], "Prefix encoding": ["csp-sat-translation"],
       "Horn, Alfred": ["implicational-constraint"],
       "Idempotent operators": ["csp-polymorphism", "clone-of-operations"],
       "Ore, ": ["galois-connection"], "Montanari": ["path-consistency"],
       "Unary operations": ["clone-of-operations"], "Unary relations": ["constraint-satisfaction-problem"],
       "``Fail early'' strategy": ["dom-wdeg-heuristic"]}
lines = open(R("sources/knuth/errata/err4f7.textxt"), encoding="latin-1").read().split("\n")
start = next(i for i, l in enumerate(lines) if l.startswith("Miscellaneous changes to the existing index"))
for i in range(start, len(lines)):
    l = lines[i]
    for head, cs in MAP.items():
        if l.startswith(head):
            nums = re.findall(r"(?<![\w{])(\d+)(?:--(\d+))?(?=[,.])", l.split("%")[0])
            ix = set()
            for a, b in nums: ix |= set(range(int(a), int(b or a) + 1))
            ix = {p for p in ix if p <= 261}
            for c in cs:
                hit = sorted(ix & pages[c])
                out.append("\t".join(["b", c, f"err4f7.textxt:{i+1}", head.strip(", "), ",".join(map(str, sorted(ix))), "", ",".join(map(str, sorted(pages[c]))), "agree " + ",".join(map(str, hit)) if hit else "no common page"]))

# (c) err4f7 keys at carried pages
keys = {}
heads = [i for i, l in enumerate(lines) if re.match(r"^\\(?:bugon|improve|amend|change)page 4f7\.\d+ ", l)]
for j, i in enumerate(heads):
    pg = int(re.match(r"^\\\w+ 4f7\.(\d+) ", lines[i]).group(1))
    body = lines[i:(heads[j + 1] if j + 1 < len(heads) else i + 12)]
    deletion = bool(re.search(r"\b(delete|deleted|omit|remove|removed)\b", " ".join(body), re.I))
    keys.setdefault(pg, []).append((i + 1, deletion))
for r in loc:
    ks = sorted(k for p in pages[r["concept"]] for k in keys.get(p, []))
    near_del = [k for k, dl in ks if dl]
    out.append("\t".join(["c", r["concept"], "", "", f"{len(ks)} err4f7 keys at carried pages", "", r["printed_pages"], ("deletion-worded keys: " + ",".join(f'err4f7.textxt:{k}' for k in near_del)) if near_del else "no deletion-worded keys"]))
open(os.path.join(D, "checks.tsv"), "w", encoding="utf-8").write("\n".join(out) + "\n")

# second-reader sample
s = random.Random(20261208).sample(loc, 20)
with open(os.path.join(D, "second-reader-sample.tsv"), "w", encoding="utf-8") as f:
    f.write("concept\tprinted_locator\tstanding\tprinted_pages\n")
    for r in s: f.write(f"{r['concept']}\t{r['printed_locator']}\t{r['standing']}\t{r['printed_pages']}\n")
from collections import Counter
print(Counter((l.split("\t")[0], l.split("\t")[-1].split(" ")[0]) for l in out[1:]))

#!/usr/bin/env python3
"""Checks (a)-(c) of ../LOG.md over data/locators.tsv and the edited records; writes data/checks.tsv
and data/second-reader-sample.tsv. Standard library only.
Usage: python3 -I checks.py REPO_ROOT
"""
import csv, glob, os, random, re, sys, tomllib

INV = "research/inventory/printed-pf0-handoff-locators"
ERRATA = ["err4f0.textxt", "err4f1.textxt", "err4a.textxt", "all4a-pre.ps.gz"]
KIND = {"alg": "Algorithm", "thm": "Theorem", "lemma": "Lemma", "cor": "Corollary"}
DEL = re.compile(r"delet|remov|omit|withdr|drop", re.I)


def tsv(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def load(p):
    with open(p, "rb") as f:
        return tomllib.load(f)


def main():
    root = sys.argv[1]
    R = lambda *a: os.path.join(root, *a)
    loc = tsv(R(INV, "data/locators.tsv"))
    items = {}
    for p in glob.glob(R("inventory/units/v4a/7*.toml")) + glob.glob(R("inventory/units/v4f1/7*.toml")):
        u = load(p)
        for v in u.values():
            if isinstance(v, list):
                for it in v:
                    if isinstance(it, dict) and "id" in it:
                        items[it["id"]] = it
    v4a_items = {r["v4a_item"]: r for r in tsv(R("research/inventory/v4a-printed-units/data/items.tsv"))}
    out = []
    # (a) item locators
    for r in loc:
        L = r["printed_locator"]
        if L.count(":") != 2:
            continue
        it = items[L]
        kind, letter = re.match(r"([a-z]+)-(.+)", L.split(":")[2]).groups()
        letter = letter.replace("-prime", "′").replace("-plus", "+").replace("-minus", "-")
        lab_ok = re.search(rf"{KIND[kind]} (7\.1\.[1-4])?{re.escape(letter)}( |$|\()", r["label"]) is not None \
            and it["label"].startswith(f"{KIND[kind]} {letter}")
        d = load(R("inventory/concepts", r["concept"] + ".toml"))
        dr = r["draft_locator"].split(":")[0]
        cp = sorted({int(m.group(1)) for x in d.get("content", []) for m in [re.match(rf"{dr}:p(\d+)", x.get("at", ""))] if m})
        if L.startswith("v4a:"):
            fol = [int(x) for x in re.findall(r"\d+", v4a_items[L]["draft_page"])]
        else:
            fol = [int(x) for x in re.findall(r"p\.(\d+)", it.get("evidence", ""))[:1]]
            m = re.search(r"p\.(\d+)-(\d+)", it.get("evidence", ""))
            if m:
                fol = list(range(int(m.group(1)), int(m.group(2)) + 1))
        pg_ok = any(abs(a - b) <= 1 for a in cp for b in fol) if cp else None
        res = "agree" if lab_ok and pg_ok else ("label-agree, no record page" if lab_ok and pg_ok is None else "disagree")
        out.append(("a", r["concept"], L, f"label '{r['label']}' vs '{it['label']}'; record {dr} pages {cp} vs item folio {fol} (printed p.{it.get('page')})", res))
    # (b) errata naming range records
    rng = {r["concept"] for r in loc}
    recs = {c: load(R("inventory/concepts", c + ".toml")) for c in rng}
    for e in ERRATA:
        for p in sorted(glob.glob(R("inventory/errata", e, "*.tsv"))):
            for row in tsv(p):
                for c in filter(None, (x.strip() for x in row["concepts"].split(","))):
                    if c not in rng:
                        continue
                    have = {x.split(":")[0] + ":" + x.split(":")[1] for k in ("defined_in", "occurs_in") for x in recs[c][k] if x.count(":") >= 1}
                    u = row["unit"]
                    if u in have:
                        res = "agree"
                    elif re.match(r"v4a:7(\.1\.[1-4])?$|v4f[01]:", u):
                        res = "not reached"
                    else:
                        res = "elsewhere"
                    out.append(("b", c, row["id"], f"p.{row['page']} unit {u} ({row['standing']}): {row['summary'][:140]}", res))
    # (c) deletion-worded errata on carried printed pages
    pages = {}
    for r in loc:
        for pg in r["printed_pages"].split(","):
            if pg.isdigit():
                pages.setdefault((r["printed_unit"].split(":")[0], int(pg)), []).append(r["concept"])
    for e in ERRATA:
        for p in sorted(glob.glob(R("inventory/errata", e, "*.tsv"))):
            for row in tsv(p):
                if not DEL.search(row["summary"]) or not row["page"].isdigit():
                    continue
                for c in sorted(set(pages.get((row["work"], int(row["page"])), []))):
                    out.append(("c", c, row["id"], f"p.{row['page']}: {row['summary'][:200]}", "read"))
    with open(R(INV, "data/checks.tsv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["check", "concept", "subject", "comparison", "result"])
        w.writerows(out)
    from collections import Counter
    print(Counter((o[0], o[4]) for o in out))
    pool = [r for r in loc if r["action"] in ("added", "upgraded")]
    sample = random.Random(20261208).sample(pool, min(20, len(pool)))
    with open(R(INV, "data/second-reader-sample.tsv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["concept", "draft_locator", "printed_locator", "standing", "draft_pages", "printed_pages", "basis"],
                           delimiter="\t", lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(sample)


if __name__ == "__main__":
    main()

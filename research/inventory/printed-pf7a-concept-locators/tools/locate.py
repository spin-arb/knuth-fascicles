#!/usr/bin/env python3
"""Locate pf7a:7.2.2.3 concept records in the printed v4f7 7.2.2.3 section (frozen rule in LOG.md).

item rule : algorithm-/theorem-/lemma-/definition-7-2-2-3X whose draft item pf7a:7.2.2.3:{alg,thm,
            lemma,def}-X is a printed item's draft_item in inventory/units/v4f7/7.2.2.3.toml -> that
            printed item, with its standing;
page rule : otherwise content `at` pages pf7a:pN (1 <= N <= 261) carried by the observed page identity
            of research/inventory/v4f6-v4f7-printed-units/data/anchors-v4f7.tsv -> v4f7:7.2.2.3,
            provisional;
no carry  : unknown, no locator.
Usage: locate.py REPO_ROOT CONCEPT_LIST OUT_TSV [--apply]
"""
import csv, os, re, sys, tomllib

PFX = {"algorithm": "alg", "theorem": "thm", "lemma": "lemma", "definition": "def"}
NOTE = ("# printed v4f7 locator added 2026-12-08 from the printed unit's draft-item alignment or the "
        "observed pf7a = v4f7 page identity, not a reading of the printed text; standing and basis per "
        "locator: research/inventory/printed-pf7a-concept-locators/data/locators.tsv\n")


def main():
    root, lst, out = sys.argv[1:4]
    apply = "--apply" in sys.argv
    R = lambda *a: os.path.join(root, *a)
    unit = tomllib.load(open(R("inventory/units/v4f7/7.2.2.3.toml"), "rb"))
    items = {it["draft_item"]: it for k in ("algorithms", "theorems") for it in unit.get(k, []) if it.get("draft_item")}
    rows = []
    for c in [l.strip() for l in open(lst) if l.strip()]:
        p = R("inventory/concepts", c + ".toml")
        d = tomllib.load(open(p, "rb"))
        lists = {k: d.get(k, []) for k in ("defined_in", "occurs_in")}
        if any(l.startswith("v4f7:") for k in lists for l in lists[k]):
            print("already located", c); continue
        key, dl = next((k, l) for k in lists for l in lists[k] if l.startswith("pf7a:7.2.2.3"))
        pages = sorted({int(m.group(1)) for x in d.get("content", []) for m in [re.match(r"pf7a:p(\d+)", x.get("at", ""))] if m})
        carried = [pg for pg in pages if 1 <= pg <= 261]
        loc = std = basis = None
        m = re.match(r"(algorithm|theorem|lemma|definition)-7-2-2-3([a-z])$", c)
        di = dl if dl.count(":") == 2 else (f"pf7a:7.2.2.3:{PFX[m.group(1)]}-{m.group(2).upper()}" if m else None)
        if di and di in items:
            it = items[di]
            loc, std = it["id"], it["standing"]
            basis = f"printed item {it['id']} ('{it['label']}', p.{it['page']}) has draft_item {di} ({it['evidence']})"
        elif carried:
            loc, std = "v4f7:7.2.2.3", "provisional"
            basis = f"content at pf7a pp.{','.join(map(str, carried))} carried by the observed page identity pf7a = v4f7 (anchors-v4f7.tsv) -> printed pp.{','.join(map(str, carried))}"
        else:
            std = "unknown"
            basis = f"no aligned draft item{' ('+di+')' if di else ''} and no pf7a content page in 1-261 (pages {pages})"
        rows.append({"concept": c, "label": d["label"], "list": key, "draft_locator": dl, "printed_locator": loc or "",
                     "standing": std, "printed_pages": ",".join(map(str, carried)), "survives_in_print": "yes" if loc else "unknown", "basis": basis})
        if apply and loc:
            txt = open(p, encoding="utf-8").read()
            mm = re.compile(rf'^({key} = \[)(.*)\]$', re.M).search(txt)
            inner = mm.group(2)
            new = inner + (", " if inner.strip() else "") + f'"{loc}"'
            txt = txt[:mm.start()] + f"{key} = [{new}]" + txt[mm.end():]
            if not txt.endswith("\n"): txt += "\n"
            txt += NOTE
            open(p, "w", encoding="utf-8").write(txt)
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        w.writeheader(); w.writerows(rows)
    from collections import Counter
    print(len(rows), Counter(("item" if r["printed_locator"].count(":") == 2 else ("section" if r["printed_locator"] else "none"), r["standing"]) for r in rows))


if __name__ == "__main__":
    main()

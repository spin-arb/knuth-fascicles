#!/usr/bin/env python3
"""Locate pf5a/pf5b/pf5c/pf6a (and one pf7a) concept records in the printed v4f5, v4f6, v4b, v4f7 units.

Frozen rule: ../LOG.md. For each draft locator D in a mapped draft, two targets (fascicle, hardcover):
item rule : D item-level, or the record id names an item of D's section, and the draft item is aligned
            in the printed unit -> printed item locator, with the printed item's standing;
page rule : otherwise content `at` pages in D's draft carried by an observed zone/segment/identity ->
            printed section locator, provisional;
no carry  : unknown, no locator.
Usage (repository root): locate.py CONCEPT_LIST OUT_TSV [--apply]
"""
import csv, os, re, sys, tomllib

HERE = "research/inventory/printed-pf5-pf6-concept-locators"
NOTE = ("# printed v4f5/v4f6/v4b locators added 2026-12-08 from the printed units' draft-item alignment or "
        "observed page offsets, not a reading of the printed text; standing and basis per locator: "
        f"{HERE}/data/locators.tsv\n")
DRAFT_UNIT = {"pf5a": "mpr", "pf5b": "7.2.2", "pf5c": "7.2.2.1", "pf6a": "7.2.2.2", "pf7a": "7.2.2.3"}
FASC = {"pf5a": "v4f5", "pf5b": "v4f5", "pf5c": "v4f5", "pf6a": "v4f6", "pf7a": "v4f7"}
HARD = {"pf5a": "v4b", "pf5b": "v4b", "pf5c": "v4b", "pf6a": "v4b", "pf7a": None}
PFX = {"algorithm": "alg", "theorem": "thm", "lemma": "lemma", "corollary": "cor", "definition": "def"}


def rng(s):
    a, _, b = s.partition("-")
    return int(a), int(b or a)


def offsets():
    """(work, draft) -> list of (lo, hi, offset, basis) observed carries over draft pages."""
    off = {}
    for r in csv.DictReader(open("research/inventory/v4f5-printed-units/data/page-zones.tsv"), delimiter="\t"):
        if r["offset_standing"] == "observed":
            lo, hi = rng(r["draft_pages"])
            off.setdefault(("v4f5", r["draft"]), []).append((lo, hi, int(r["offset"]), f"v4f5 zone {r['zone']} +{r['offset']} (observed)"))
    cols = ["seg", "draft", "section", "region", "dlo", "dhi", "plo", "phi", "o1", "o2", "n", "m", "standing"]
    for line in open("research/inventory/v4b-printed-units/data/segments.tsv"):
        r = dict(zip(cols, line.rstrip("\n").split("\t")))
        if r.get("standing") == "observed" and r["o1"] == r["o2"] and r["draft"] in DRAFT_UNIT:
            off.setdefault(("v4b", r["draft"]), []).append((int(r["dlo"]), int(r["dhi"]), int(r["o1"]), f"v4b segment {r['seg']} +{r['o1']} (observed)"))
    off[("v4f6", "pf6a")] = [(1, 291, 0, "page identity pf6a = v4f6 (anchors-v4f6.tsv, observed)")]
    off[("v4f7", "pf7a")] = [(1, 261, 0, "page identity pf7a = v4f7 (anchors-v4f7.tsv, observed)")]
    return off


def items(work, sec):
    u = tomllib.load(open(f"inventory/units/{work}/{sec}.toml", "rb"))
    out = {}
    for k in ("algorithms", "theorems"):
        for it in u.get(k, []):
            di = it.get("draft_item")
            if not di:
                m = re.match(r"draft (\S+) p", it.get("evidence", ""))
                di = m.group(1) if m else None
            if di:
                out[di] = it
    return out


def main():
    lst, out = sys.argv[1:3]
    apply = "--apply" in sys.argv
    off = offsets()
    cache = {}
    rows = []
    for c in [l.strip() for l in open(lst) if l.strip()]:
        p = f"inventory/concepts/{c}.toml"
        d = tomllib.load(open(p, "rb"))
        pages = {}
        for x in d.get("content", []):
            m = re.match(r"(pf\d+[a-z]):p(\d+)$", x.get("at", ""))
            if m:
                pages.setdefault(m.group(1), set()).add(int(m.group(2)))
        m = re.match(r"(algorithm|theorem|lemma|corollary|definition)-(7(?:-\d+)*)([a-z])(-dollar)?$", c)
        adds = {"defined_in": [], "occurs_in": []}
        for key in ("defined_in", "occurs_in"):
            for dl in d.get(key, []):
                draft = dl.split(":")[0]
                if draft not in DRAFT_UNIT or dl.split(":")[1] != DRAFT_UNIT[draft]:
                    continue
                if draft == "pf7a" and c != "dynamic-variable-ordering":
                    continue
                sec = DRAFT_UNIT[draft]
                di = dl if dl.count(":") == 2 else None
                if not di and m and m.group(2).replace("-", ".") == sec:
                    di = f"{draft}:{sec}:{PFX[m.group(1)]}-{m.group(3).upper()}{'$' if m.group(4) else ''}"
                dp = sorted(pages.get(draft, ()))
                for work in (FASC[draft], HARD[draft]):
                    if not work:
                        continue
                    if (work, sec) not in cache:
                        cache[(work, sec)] = items(work, sec)
                    its = cache[(work, sec)]
                    loc = std = None
                    carried = []
                    if di and di in its:
                        it = its[di]
                        loc, std = it["id"], it["standing"]
                        basis = f"printed item {it['id']} ('{it['label']}', p.{it['page']}) aligned to draft item {di}"
                        carried = [it["page"]]
                    else:
                        segs = off.get((work, draft), [])
                        used = set()
                        for pg in dp:
                            for lo, hi, o, b in segs:
                                if lo <= pg <= hi:
                                    carried.append(f"{pg}->{pg + o}"); used.add(b); break
                        if carried:
                            loc, std = f"{work}:{sec}", "provisional"
                            basis = f"content at {draft} pp.{','.join(map(str, dp))} carried by {'; '.join(sorted(used))}"
                        else:
                            std = "unknown"
                            basis = (f"no aligned item{' ('+di+')' if di else ''} and no content page of {draft} "
                                     f"(pages {dp}) inside an observed {work} offset")
                    rows.append({"concept": c, "label": d["label"], "list": key, "draft_locator": dl, "target": work,
                                 "printed_locator": loc or "", "standing": std,
                                 "draft_item": di if (di and loc and loc.count(":") == 2) else "",
                                 "printed_pages": ",".join(map(str, carried)),
                                 "survives_in_print": "yes" if loc else "unknown", "basis": basis})
                    if loc and loc not in d.get(key, []) and loc not in adds[key]:
                        adds[key].append(loc)
        if apply and (adds["defined_in"] or adds["occurs_in"]):
            txt = open(p, encoding="utf-8").read()
            for key, new in adds.items():
                if not new:
                    continue
                mm = re.compile(rf'^({key} = \[)(.*)\]$', re.M).search(txt)
                inner = mm.group(2)
                ins = ", ".join(f'"{x}"' for x in new)
                txt = txt[:mm.start()] + f"{key} = [{inner}{', ' if inner.strip() else ''}{ins}]" + txt[mm.end():]
            if not txt.endswith("\n"):
                txt += "\n"
            txt += NOTE
            open(p, "w", encoding="utf-8").write(txt)
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        w.writeheader(); w.writerows(rows)
    from collections import Counter
    print(len(rows), "decisions on", len({r["concept"] for r in rows}), "records")
    print(Counter((r["target"], "item" if r["printed_locator"].count(":") == 2 else ("section" if r["printed_locator"] else "none"), r["standing"]) for r in rows))


if __name__ == "__main__":
    main()

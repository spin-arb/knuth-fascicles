#!/usr/bin/env python3
"""Locate pf4a/pf4b concept records in the printed v4f4 and v4a sections (frozen rule in LOG.md).

For each concept record whose defined_in/occurs_in names pf4a:7.2.1.6 or pf4b:7.2.1.7 and no printed
v4f4/v4a locator:
  item rule   : an algorithm/theorem concept whose draft item (pf4a:7.2.1.6:alg-X, ...) is aligned to a
                printed item in research/inventory/v4f4-printed-units/data/item-alignment.tsv (v4f4) or
                research/inventory/v4a-printed-units/data/items.tsv (v4a) gets that printed item locator,
                inheriting the alignment's standing;
  page rule   : otherwise every content `at` page pf4X:pN is carried through an observed v4f4 page zone
                (page-zones.tsv) or an observed v4a segment (segments.tsv); one carried page gives the
                section locator, standing provisional (inferred position, printed text not read);
  no carry    : no `at` page inside an observed v4a segment -> v4a recorded unknown, no locator added.
The printed locator joins the same list (defined_in or occurs_in) as the draft locator it mirrors.

Usage: locate.py REPO_ROOT OUT_TSV [--apply]
"""
import csv, glob, os, re, sys, tomllib

SEC = {"pf4a": "7.2.1.6", "pf4b": "7.2.1.7"}


def tsv(p):
    return list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"))


def main():
    root, out = sys.argv[1:3]
    apply = "--apply" in sys.argv
    R = lambda *a: os.path.join(root, *a)
    zones = [z for z in tsv(R("research/inventory/v4f4-printed-units/data/page-zones.tsv")) if z["offset_standing"] == "observed"]
    segs = [s for s in tsv(R("research/inventory/v4a-printed-units/data/segments.tsv")) if s["standing"] == "observed" and s["draft"] in SEC]
    f4 = {r["draft_item"]: r for r in tsv(R("research/inventory/v4f4-printed-units/data/item-alignment.tsv")) if r["v4f4_item"]}
    a4 = {r["draft_item"]: r for r in tsv(R("research/inventory/v4a-printed-units/data/items.tsv")) if r["v4a_item"]}
    rows = []
    for p in sorted(glob.glob(R("inventory/concepts/*.toml"))):
        d = tomllib.load(open(p, "rb"))
        lists = {k: d.get(k, []) for k in ("defined_in", "occurs_in")}
        locs = lists["defined_in"] + lists["occurs_in"]
        drafts = [(k, l) for k in lists for l in lists[k] if ":".join(l.split(":")[:2]) in ("pf4a:7.2.1.6", "pf4b:7.2.1.7")]
        if not drafts or any(l.startswith(("v4f4:", "v4a:7.2.1.6", "v4a:7.2.1.7")) for l in locs):
            continue
        key, dl = drafts[0]
        draft = dl.split(":")[0]
        sec = SEC[draft]
        pages = sorted({int(m.group(2)) for c in d.get("content", []) for m in [re.match(r"(pf4[ab]):p(\d+)", c.get("at", ""))] if m and m.group(1) == draft})
        item = None
        m = re.match(r"(algorithm|theorem)-7-2-1-[67]([a-z])$", d["id"])
        if m:
            item = f"{draft}:{sec}:{'alg' if m.group(1) == 'algorithm' else 'thm'}-{m.group(2).upper()}"
        for work in ("v4f4", "v4a"):
            loc = std = basis = None
            tab = f4 if work == "v4f4" else a4
            if item and item in tab:
                r = tab[item]
                loc = r[f"{work}_item"]
                std = r["standing"]
                basis = f"item alignment {item} -> {loc} printed p.{r['printed_page']} ({r.get('evidence') or r.get('basis')})"
            else:
                for pg in pages:
                    if work == "v4f4":
                        z = next((z for z in zones if z["draft"] == draft and int(z["draft_pages"].split("-")[0]) <= pg <= int(z["draft_pages"].split("-")[1])), None)
                        if z:
                            loc, std = f"v4f4:{sec}", "provisional"
                            basis = f"content at {draft}:p{pg} inside observed zone {z['zone']} (offset +{z['offset']}) -> printed p.{pg + int(z['offset'])}"
                            break
                    else:
                        s = next((s for s in segs if s["draft"] == draft and int(s["dlo"]) <= pg <= int(s["dhi"])), None)
                        if s:
                            loc, std = f"v4a:{sec}", "provisional"
                            basis = f"content at {draft}:p{pg} inside observed segment {s['id']} (offset +{s['olo']}) -> printed p.{pg + int(s['olo'])}"
                            break
            if not loc:
                std, basis = "unknown", f"no named-item alignment and none of the content pages {pages} lies in an observed {work} zone/segment"
            rows.append({"concept": d["id"], "list": key, "draft_locator": dl, "work": work, "printed_locator": loc or "", "standing": std, "basis": basis})
            if apply and loc:
                txt = open(p, encoding="utf-8").read()
                pat = re.compile(rf'^({key} = \[)(.*)\]$', re.M)
                mm = pat.search(txt)
                inner = mm.group(2)
                new = inner + (", " if inner.strip() else "") + f'"{loc}"'
                txt = txt[:mm.start()] + f"{key} = [{new}]" + txt[mm.end():]
                open(p, "w", encoding="utf-8").write(txt)
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        w.writeheader(); w.writerows(rows)
    from collections import Counter
    print(Counter((r["work"], r["standing"]) for r in rows))


if __name__ == "__main__":
    main()

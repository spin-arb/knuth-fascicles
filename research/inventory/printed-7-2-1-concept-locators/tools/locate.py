#!/usr/bin/env python3
"""Locate 7.1.1-7.1.4 and 7.2.1.1-7.2.1.5 concept records in their printed sections (frozen rule in LOG.md).

Generalises research/inventory/printed-v4f4-concept-locators/tools/locate.py. For each concept record
whose defined_in/occurs_in names a draft locator DRAFT:SECTION[:item] with DRAFT in
pf0b/pf0c/pf1a/pf1b/pf2a/pf2b/pf3a/pf3b, and for each printed work W that holds SECTION
(v4a for all; v4f0 for 7.1.1-7.1.2; v4f1 for 7.1.3-7.1.4; v4f2/v4f3 are already recorded) with no
existing W:SECTION locator on the record:
  item rule : an algorithm/theorem record whose draft item is aligned to a v4a item in
              research/inventory/v4a-printed-units/data/items.tsv gets that printed item locator,
              inheriting the alignment's standing (v4a only: no v4f0/v4f1 item alignment exists);
  page rule : otherwise the record's content `at` pages in that draft are carried through an
              observed v4a segment of that section (segments.tsv), or a v4f0/v4f1 page zone with a
              stated offset (those zones are provisional as a whole); the first carried page gives
              the section locator, standing provisional (inferred position, printed text not read);
  no carry  : otherwise W is recorded unknown and no locator is added.
The printed locator joins the list (defined_in or occurs_in) holding the first draft locator it mirrors.

Usage: locate.py REPO_ROOT OUT_TSV [--drafts=pf2a,pf2b,...] [--apply]
"""
import csv, glob, os, re, sys, tomllib
from collections import Counter

DRAFTS = {"pf0b", "pf0c", "pf1a", "pf1b", "pf2a", "pf2b", "pf3a", "pf3b"}
FASC = {"7.1.1": "v4f0", "7.1.2": "v4f0", "7.1.3": "v4f1", "7.1.4": "v4f1"}
ZONEFILES = {"v4f0": "research/inventory/v4f0-published-unit-records/data/page-zones.tsv",
             "v4f1": "research/inventory/v4f1-printed-units/data/page-zones.tsv"}


def tsv(p):
    return list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"))


def fzones(path, work):
    out = []
    for z in tsv(path):
        draft = z["draft"].split()[0]
        m = re.match(r"(\d+)-(\d+)$", z["draft_pages"])
        o = re.match(r"(\d+)", z["offset_print_minus_draft"])
        if draft in DRAFTS and m and o and z["standing"] != "unknown":
            out.append({"id": f"{work}:{z['zone']}", "draft": draft, "lo": int(m.group(1)), "hi": int(m.group(2)),
                        "off": z["offset_print_minus_draft"], "o": int(o.group(1)), "standing": z["standing"]})
    return out


def main():
    root, out = sys.argv[1:3]
    apply = "--apply" in sys.argv
    only = [a.split("=", 1)[1].split(",") for a in sys.argv if a.startswith("--drafts=")]
    if only:
        DRAFTS.intersection_update(only[0])
    R = lambda *a: os.path.join(root, *a)
    segs = [{"id": s["id"], "draft": s["draft"], "section": s["section"], "lo": int(s["dlo"]), "hi": int(s["dhi"]),
             "off": s["olo"] if s["olo"] == s["ohi"] else f"{s['olo']}..{s['ohi']}", "o": int(s["olo"]), "standing": s["standing"]}
            for s in tsv(R("research/inventory/v4a-printed-units/data/segments.tsv")) if s["standing"] == "observed" and s["draft"] in DRAFTS]
    zones = {w: fzones(R(p), w) for w, p in ZONEFILES.items()}
    a4 = {r["draft_item"]: r for r in tsv(R("research/inventory/v4a-printed-units/data/items.tsv")) if r["v4a_item"]}
    dpage = {}  # printed v4f2/v4f3 item -> draft page (their item alignments)
    for w, f in (("v4f2", "research/inventory/v4f2-printed-units/data/item-alignment.tsv"), ("v4f3", "research/inventory/v4f3-printed-units/data/item-alignment.tsv")):
        for r in tsv(R(f)):
            if r[f"{w}_item"] and re.match(r"\d+$", r["draft_page"]):
                dpage[r[f"{w}_item"]] = (r["draft"], int(r["draft_page"]))
    defpg = {}  # located defining draft pages (term found) from v4f3-concepts-printed
    for r in tsv(R("research/inventory/v4f3-concepts-printed/data/defining-pages.tsv")):
        defpg.setdefault((r["concept"], r["draft"], r["section"]), []).append(int(r["draft_page"]))
    rows = []
    for p in sorted(glob.glob(R("inventory/concepts/*.toml"))):
        d = tomllib.load(open(p, "rb"))
        lists = {k: d.get(k, []) for k in ("defined_in", "occurs_in")}
        locs = lists["defined_in"] + lists["occurs_in"]
        seen = set()
        adds = []
        for key in ("defined_in", "occurs_in"):
            for dl in lists[key]:
                parts = dl.split(":")
                if parts[0] not in DRAFTS or len(parts) < 2:
                    continue
                draft, sec = parts[0], parts[1]
                if (draft, sec) in seen:
                    continue
                seen.add((draft, sec))
                # pages, in order of preference: own content pages; located defining pages; pages of named items
                pages = [(pg, "content") for pg in sorted({int(m.group(1)) for c in d.get("content", []) for m in [re.match(rf"{draft}:p(\d+)$", c.get("at", ""))] if m})]
                if not pages:
                    pages = [(pg, "defining page (v4f3-concepts-printed/data/defining-pages.tsv)") for pg in sorted(set(defpg.get((d["id"], draft, sec), [])))]
                if not pages:
                    named = []
                    for l in locs:
                        if l.startswith(f"{draft}:{sec}:") and l in a4 and re.match(r"\d+", a4[l]["draft_page"]):
                            named.append((int(re.match(r"\d+", a4[l]["draft_page"]).group()), f"page of named draft item {l} (v4a items.tsv)"))
                        elif l in dpage and dpage[l][0] == draft:
                            named.append((dpage[l][1], f"draft page of named printed item {l} (item alignment)"))
                    pages = sorted(set(named))
                items = {}  # named draft item -> the list its printed item joins
                m = re.match(r"(algorithm|theorem)-" + sec.replace(".", "-") + r"([a-z])(-[a-z-]+)?$", d["id"])
                if m:
                    items[f"{draft}:{sec}:{'alg' if m.group(1) == 'algorithm' else 'thm'}-{m.group(2).upper()}{m.group(3) or ''}"] = key
                for k2 in ("defined_in", "occurs_in"):
                    for l in lists[k2]:
                        if l.startswith(f"{draft}:{sec}:"):
                            items.setdefault(l, k2)
                items = {i: k2 for i, k2 in items.items() if i in a4}
                for work in ["v4a"] + ([FASC[sec]] if sec in FASC else []):
                    if any(l == f"{work}:{sec}" or l.startswith(f"{work}:{sec}:") for l in locs):
                        continue
                    if work == "v4a" and items:
                        for it, k2 in items.items():
                            r = a4[it]
                            rows.append({"concept": d["id"], "list": k2, "draft_locator": dl, "work": work, "printed_locator": r["v4a_item"], "standing": r["standing"],
                                         "basis": f"item alignment {it} -> {r['v4a_item']} printed p.{r['printed_page']} ({r['basis']})"})
                            adds.append((k2, r["v4a_item"]))
                        continue
                    loc = std = basis = None
                    cands = [s for s in segs if s["draft"] == draft and s["section"] == sec] if work == "v4a" else [z for z in zones[work] if z["draft"] == draft]
                    for pg, src in pages:
                        z = next((z for z in cands if z["lo"] <= pg <= z["hi"]), None)
                        if z:
                            loc, std = f"{work}:{sec}", "provisional"
                            basis = f"{src} {draft}:p{pg} inside {z['standing']} {'segment' if work == 'v4a' else 'zone'} {z['id']} (offset +{z['off']}) -> printed p.{pg + z['o']}"
                            break
                    if not loc:
                        std, basis = "unknown", f"no named-item alignment and none of the pages {[p for p, _ in pages]} in {draft} lies in a usable {work} segment/zone"
                    rows.append({"concept": d["id"], "list": key, "draft_locator": dl, "work": work, "printed_locator": loc or "", "standing": std, "basis": basis})
                    if loc:
                        adds.append((key, loc))
        if apply and adds:
            txt = open(p, encoding="utf-8").read()
            for key, loc in dict.fromkeys(adds):
                pat = re.compile(rf'^({key} = \[)(.*)\]$', re.M)
                mm = pat.search(txt)
                inner = mm.group(2)
                txt = txt[:mm.start()] + f"{key} = [{inner}{', ' if inner.strip() else ''}\"{loc}\"]" + txt[mm.end():]
            note = "# printed v4a locators added 2026-12-08 from the draft item alignment and observed page offsets, not a reading of the printed text; standing and basis per locator: research/inventory/printed-7-2-1-concept-locators/data/locators.tsv"
            if note not in txt:
                txt = txt.rstrip("\n") + "\n" + note + "\n"
            open(p, "w", encoding="utf-8").write(txt)
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        w.writeheader(); w.writerows(rows)
    print(len({r["concept"] for r in rows}), "records")
    print(Counter((r["work"], r["standing"], ":" in r["printed_locator"][5:] and r["printed_locator"].count(":") == 2) for r in rows))


if __name__ == "__main__":
    main()

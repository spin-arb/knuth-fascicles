#!/usr/bin/env python3
"""Carry draft-only concept records to their printed sections (frozen rule in ../LOG.md).

For each concept in RANGE, each draft section locator DRAFT:SEC[:item] it lists, and each printed
work W in {v4f0..v4f7, v4a, v4b} with a unit record inventory/units/W/SEC.toml and no W:SEC locator
on the record: the record's content `at` pages in DRAFT (else the pages of data/term-pages.tsv) are
tried in ascending order against the integrated alignments for (W, DRAFT, SEC); the first carried
page gives W:SEC, standing provisional, added to the list holding the draft locator. Otherwise W is
recorded unknown and nothing is added.

Usage (repository root): python3 -I locate.py RANGE OUT_TSV [--apply]
"""
import csv, os, re, sys, tomllib

HERE = "research/inventory/printed-mcr-concept-locators"
PRINTED = ["v4f0", "v4f1", "v4f2", "v4f3", "v4f4", "v4f5", "v4f6", "v4f7", "v4a", "v4b"]
ONE_SECTION = {"pf0a": "7", "pf0b": "7.1.1", "pf0c": "7.1.2", "pf1a": "7.1.3", "pf1b": "7.1.4"}
NOTE = ("# printed locators added 2026-12-08 by carrying located draft pages through the integrated "
        "page alignments, not a reading of the printed text; standing and basis per locator: "
        f"{HERE}/data/locators.tsv\n")


def tsv(p):
    return list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"))


def rng(s):
    m = re.match(r"\s*(\d+)-(\d+)", s)
    return (int(m.group(1)), int(m.group(2))) if m else None


def carriers():
    """(W, DRAFT, SEC) -> list of (lo, hi, offset, standing, basis)."""
    C = {}
    add = lambda k, v: C.setdefault(k, []).append(v)
    for w in ("v4a", "v4b"):
        for s in tsv(f"research/inventory/{w}-printed-units/data/segments.tsv"):
            if s["standing"] == "observed" and s["olo"] == s["ohi"]:
                add((w, s["draft"], s["section"]), (int(s["dlo"]), int(s["dhi"]), int(s["olo"]), "provisional",
                                                    f"observed segment {s['id']} ({w}-printed-units/data/segments.tsv)"))
    for w in ("v4f2", "v4f3", "v4f4", "v4f5"):
        for z in tsv(f"research/inventory/{w}-printed-units/data/page-zones.tsv"):
            r = rng(z["draft_pages"])
            if r and z["offset_standing"] in ("observed", "provisional"):
                sec = z["zone"].split(":")[0]
                add((w, z["draft"], sec), (r[0], r[1], int(z["offset"]), "provisional",
                                           f"{z['offset_standing']} zone {z['zone']} ({w}-printed-units/data/page-zones.tsv)"))
    for w, p in (("v4f0", "research/inventory/v4f0-published-unit-records/data/page-zones.tsv"),
                 ("v4f1", "research/inventory/v4f1-printed-units/data/page-zones.tsv")):
        for z in tsv(p):
            d = z["draft"].split()[0]
            r, o = rng(z["draft_pages"]), re.match(r"(\d+)", z["offset_print_minus_draft"])
            if d in ONE_SECTION and r and o and z["standing"] != "unknown":
                add((w, d, ONE_SECTION[d]), (r[0], r[1], int(o.group(1)), "provisional",
                                             f"{z['standing']} zone {w}:{z['zone']} ({p.split('/')[2]}/data/page-zones.tsv)"))
    add(("v4f6", "pf6a", "7.2.2.2"), (1, 291, 0, "provisional", "observed page identity pf6a = v4f6 (v4f6-v4f7-printed-units/data/anchors-v4f6.tsv)"))
    add(("v4f7", "pf7a", "7.2.2.3"), (1, 261, 0, "provisional", "observed page identity pf7a = v4f7 (v4f6-v4f7-printed-units/data/anchors-v4f7.tsv)"))
    return C


def item_pages():
    """(W, DRAFT, SEC) -> {draft page: (printed item, printed page)} for aligned items of v4a/v4b."""
    I = {}
    for w in ("v4a", "v4b"):
        for r in tsv(f"research/inventory/{w}-printed-units/data/items.tsv"):
            di, pi = r["draft_item"], r[f"{w}_item"]
            if not pi or not re.match(r"\d+$", r["draft_page"]) or ":" not in di:
                continue
            sec = di.split(":")[1]
            I.setdefault((w, r["draft"], sec), {}).setdefault(int(r["draft_page"]), (pi, r["printed_page"]))
    return I


def main():
    lst, out = sys.argv[1:3]
    apply = "--apply" in sys.argv
    C, I = carriers(), item_pages()
    terms = {}
    for r in tsv(f"{HERE}/data/term-pages.tsv"):
        terms.setdefault((r["concept"], r["draft"]), []).append(int(r["draft_page"]))
    rows = []
    for c in [l.strip() for l in open(lst) if l.strip()]:
        path = f"inventory/concepts/{c}.toml"
        d = tomllib.load(open(path, "rb"))
        lists = {k: list(d.get(k, [])) for k in ("defined_in", "occurs_in")}
        have = {":".join(l.split(":")[:2]) for k in lists for l in lists[k]}
        adds, seen = [], set()
        for key in ("defined_in", "occurs_in"):
            for dl in lists[key]:
                parts = dl.split(":")
                if not parts[0].startswith("pf") or len(parts) < 2 or (parts[0], parts[1]) in seen:
                    continue
                draft, sec = parts[0], parts[1]
                seen.add((draft, sec))
                pages = sorted({int(m.group(1)) for x in d.get("content", [])
                                for m in [re.match(rf"{draft}:p(\d+)$", x.get("at", ""))] if m})
                src = "content"
                if not pages:
                    pages, src = sorted(terms.get((c, draft), [])), "term-pages"
                for w in PRINTED:
                    if not os.path.exists(f"inventory/units/{w}/{sec}.toml") or f"{w}:{sec}" in have:
                        continue
                    hit = None
                    for pg in pages:
                        for lo, hi, off, std, basis in C.get((w, draft, sec), []):
                            if lo <= pg <= hi:
                                hit = (pg, str(pg + off), std, f"{src} {draft}:p{pg} inside {basis}, offset +{off}")
                                break
                        if not hit and pg in I.get((w, draft, sec), {}):
                            pi, pp = I[(w, draft, sec)][pg]
                            hit = (pg, pp, "provisional", f"{src} {draft}:p{pg} holds {draft}:{sec} item aligned to {pi} (p.{pp}) in {w}-printed-units/data/items.tsv")
                        if hit:
                            break
                    if hit:
                        loc = f"{w}:{sec}"
                        rows.append([c, key, dl, w, loc, hit[1], hit[2], hit[3]])
                        adds.append((key, loc))
                        have.add(loc)
                    else:
                        why = (f"no carrier for ({w}, {draft}, {sec})" if (w, draft, sec) not in C and (w, draft, sec) not in I
                               else f"none of the {src} pages {pages} in {draft} lies in a {w} carrier for {sec}")
                        rows.append([c, key, dl, w, "", "", "unknown", why])
        if apply and adds:
            text = open(path, encoding="utf-8").read()
            for key in ("defined_in", "occurs_in"):
                new = [loc for k, loc in adds if k == key]
                if not new:
                    continue
                m = re.search(rf"^{key} = \[(.*?)\]$", text, re.M | re.S)
                cur = lists[key] + new
                text = text[:m.start()] + f"{key} = [" + ", ".join(f'"{x}"' for x in cur) + "]" + text[m.end():]
            if NOTE not in text:
                text = text.rstrip("\n") + "\n" + NOTE
            open(path, "w", encoding="utf-8").write(text)
    with open(out, "w", encoding="utf-8", newline="") as f:
        wr = csv.writer(f, delimiter="\t", lineterminator="\n")
        wr.writerow(["concept", "list", "draft_locator", "work", "printed_locator", "printed_page", "standing", "basis"])
        wr.writerows(rows)
    from collections import Counter
    print(len(rows), "decisions on", len({r[0] for r in rows}), "records")
    print(Counter((r[3], r[6]) for r in rows))
    located = {r[0] for r in rows if r[4]}
    allc = [l.strip() for l in open(lst) if l.strip()]
    print("records with no printed locator after this rule:", [c for c in allc if c not in located])


if __name__ == "__main__":
    main()

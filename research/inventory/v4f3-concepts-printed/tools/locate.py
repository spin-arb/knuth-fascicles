#!/usr/bin/env python3
"""Re-read each concept's defining draft page and map it to the printed v4f3 page.

Usage: locate.py CACHE_DIR > data/printed-locators.tsv
CACHE_DIR holds fasc3a.txt and fasc3b.txt: `pdftotext -layout` of PDFs rendered with
`gs -sDEVICE=pdfwrite` from the digest-checked fasc3a.ps.gz / fasc3b.ps.gz. The rendering drops
some glyphs (notably 'c'), so matching ignores 'c', spaces and punctuation. Nothing from the
draft text is written out: only whether the term was found on the page.
"""
import csv, re, sys, pathlib, tomllib

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parents[1]
FOLIO_SHIFT = {"pf3a": 3, "pf3b": 4}   # pdf page index - printed folio (checked on headers)

def norm(s):
    return re.sub(r"[^a-z0-9()]", "", s.lower().replace("c", ""))

def pages(cache, draft):
    raw = (pathlib.Path(cache) / f"fasc{draft[2:]}.txt").read_text(encoding="utf-8", errors="replace")
    return raw.split("\f")

def zones():
    out = []
    with open(ROOT / "research/inventory/v4f3-printed-units/data/page-zones.tsv") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            a, b = (int(x) for x in r["draft_pages"].split("-"))
            out.append((r["draft"], r["zone"].split(":")[0], r["region"], a, b, int(r["offset"]), r["offset_standing"], r["zone"]))
    return out

def anchors():
    obs = {}
    with open(ROOT / "research/inventory/v4f3-printed-units/data/item-alignment.tsv") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if r["standing"] == "observed" and r["v4f3_item"]:
                obs[r["v4f3_item"]] = (r["printed_page"], r["evidence"])
    return obs

def unit_items(section):
    t = tomllib.loads((ROOT / f"inventory/units/v4f3/{section}.toml").read_text())
    ids = set()
    for key in ("algorithms", "theorems"):
        for it in t.get(key, []):
            ids.add(it["id"])
    return ids

def main(cache):
    pg = {d: pages(cache, d) for d in ("pf3a", "pf3b")}
    zs, obs = zones(), anchors()
    w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    w.writerow(["concept", "draft_locator", "term_found", "zone", "offset", "zone_standing",
                "printed_unit", "printed_item", "printed_page", "page_standing", "page_evidence"])
    with open(HERE / "data/defining-pages.tsv") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            d, sec, p = r["draft"], r["section"], int(r["draft_page"])
            text = pg[d][p + FOLIO_SHIFT[d]]
            found = norm(r["term"]) in norm(text)
            z = [z for z in zs if z[0] == d and z[1] == sec and z[2] == "text" and z[3] <= p <= z[4]]
            if not found or not z:
                w.writerow([r["concept"], f"{d}:p{p}", int(found), z[0][7] if z else "", "", "", "", "", "unknown", "unknown", "term not found on the draft page" if not found else "no text zone"])
                continue
            _, _, _, _, _, off, zst, zname = z[0]
            item = f"v4f3:{sec}:{r['item']}" if r["item"] else ""
            if item and item not in unit_items(sec):
                item = ""
            pp = p + off
            if item in obs and obs[item][0] == str(pp):
                pst, pev = "observed", obs[item][1]
            else:
                pst, pev = "provisional", f"zone offset {off:+d} ({zst} zone {zname})"
            w.writerow([r["concept"], f"{d}:p{p}", 1, zname, off, zst, f"v4f3:{sec}" if zst == "observed" else "", item, pp, pst, pev])

if __name__ == "__main__":
    main(sys.argv[1])

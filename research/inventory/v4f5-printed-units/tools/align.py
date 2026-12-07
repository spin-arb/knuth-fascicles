#!/usr/bin/env python3
"""Align printed Volume 4 Fascicle 5 (v4f5) to the pf5a/pf5b/pf5c draft unit records.

Inputs (all in the repository or the digest-checked cache):
  inventory/units/pf5{a,b,c}/*.toml and *.exercises.tsv   draft items with draft folios
  inventory/errata/err4f5.textxt/*.tsv                     err4f5 rows: printed page + named item
  sources/cache/fasc5{a,b,c}.txt                           rendered drafts (equation search only)

Outputs (research/inventory/v4f5-printed-units/data/):
  page-zones.tsv       zone, draft span, offset, printed span, anchor counts, standing
  errata-anchors.tsv   every err4f5 row naming an item: draft span, predicted printed span, verdict
  item-alignment.tsv   every draft item: predicted printed page, standing, evidence

Run from the repository root:  python3 research/inventory/v4f5-printed-units/tools/align.py
"""
import csv
import glob
import re
import tomllib
from pathlib import Path

ROOT = Path(".")
OUT = ROOT / "research/inventory/v4f5-printed-units/data"

# draft -> (unit section, front-matter PDF pages before folio 1)
DRAFTS = {"pf5a": ("mpr", 6), "pf5b": ("7.2.2", 5), "pf5c": ("7.2.2.1", 6)}
# offsets print minus draft, as measured by errata-resolution--err4f5-resolution (README,
# "Page alignment, measured"); re-tested here against every errata anchor, not assumed.
OFFSETS = {("pf5a", "text"): 0, ("pf5a", "answers"): 155,
           ("pf5b", "text"): 26, ("pf5b", "answers"): 170,
           ("pf5c", "text"): 62, ("pf5c", "answers"): 104}
SECTION_DRAFT = {v[0]: k for k, v in DRAFTS.items()}
# pf5b folio 1 is a stub of MPR (running head MATHEMATICAL PRELIMINARIES REDUX, 'please see
# Pre-Fascicle 5a', and 'Section 7.2.2 intentionally begins on a left-hand page'); 7.2.2 opens on
# folio 2 (running head '2 COMBINATORIAL SEARCHING'). Read in sources/cache/fasc5b.txt PDF p.6-7.
FIRST_OWN_FOLIO = {"pf5b": 2}


def rng(s):
    m = re.match(r"\s*(\d+)(?:-(\d+))?", s)
    a = int(m.group(1))
    return a, int(m.group(2) or a)


def load():
    units, ex = {}, {}
    for d, (sec, _) in DRAFTS.items():
        units[d] = tomllib.load(open(ROOT / f"inventory/units/{d}/{sec}.toml", "rb"))
        with open(ROOT / f"inventory/units/{d}/{sec}.exercises.tsv") as f:
            ex[d] = list(csv.DictReader(f, delimiter="\t"))
    rows = []
    for f in sorted(glob.glob(str(ROOT / "inventory/errata/err4f5.textxt/*.tsv"))):
        with open(f) as fh:
            rows += list(csv.DictReader(fh, delimiter="\t"))
    rows.sort(key=lambda r: int(r["id"].split(":")[1]))
    return units, ex, rows


def zones(units):
    out = []
    for d, (sec, _) in DRAFTS.items():
        u = units[d]
        t0 = FIRST_OWN_FOLIO.get(d, rng(u["pages"])[0])
        _, x1 = rng(u["exercise_pages"])
        a0, a1 = rng(u["answer_pages"])
        for region, (p0, p1) in (("text", (t0, x1)), ("answers", (a0, a1))):
            off = OFFSETS[(d, region)]
            out.append(dict(zone=f"{sec}:{region}", draft=d, region=region,
                            draft_pages=f"{p0}-{p1}", offset=off,
                            printed_pages=f"{p0 + off}-{p1 + off}", lo=p0, hi=p1))
    return out


def draft_page(p, front):
    """a sidecar page value as a draft folio: '49' -> 49; 'pdf33' (unnumbered page) -> 33 - front."""
    if p and p[0].isdigit():
        return int(rng(p)[0])
    m = re.fullmatch(r"pdf(\d+)", p or "")
    return int(m.group(1)) - front if m else None


def spans(exrows, key, front):
    """item number -> (first draft page, last draft page, basis), the last page being the next
    item's start page. An item with no page of its own (e.g. 'none found') is bracketed by its
    neighbours and marked 'interpolated'."""
    seq = sorted((int(r["n"]), draft_page(r.get(key, ""), front)) for r in exrows)
    known = [(n, p) for n, p in seq if p is not None]
    out = {}
    for i, (n, p) in enumerate(known):
        nxt = known[i + 1][1] if i + 1 < len(known) else p
        out[n] = (p, max(p, nxt), "")
    for n, p in seq:
        if p is None:
            before = [q for m, q in known if m < n]
            after = [q for m, q in known if m > n]
            if before and after:
                out[n] = (before[-1], after[0], "interpolated between neighbouring items")
    return out


def eq_pages(d):
    """equation number -> draft folios where '(n)' ends a line in the rendered draft."""
    sec, front = DRAFTS[d]
    path = ROOT / f"sources/cache/fasc{d[2:]}.txt"
    if not path.exists():
        return {}
    pages = path.read_text(errors="replace").split("\f")
    out = {}
    for i, pg in enumerate(pages):
        folio = i + 1 - front
        for line in pg.splitlines():
            m = re.search(r"\((\d+)\)\s*$", line)
            if m and len(line.strip()) > 8:
                out.setdefault(int(m.group(1)), []).append(folio)
    return out


def main():
    units, ex, rows = load()
    zs = zones(units)

    def zone_of(d, region):
        return next(z for z in zs if z["draft"] == d and z["region"] == region)

    exspan = {d: spans(ex[d], "page", DRAFTS[d][1]) for d in DRAFTS}
    anspan = {d: spans(ex[d], "answer_page", DRAFTS[d][1]) for d in DRAFTS}
    named = {}
    for d in DRAFTS:
        u = units[d]
        for grp in ("algorithms", "theorems", "figures", "tables"):
            for it in u.get(grp, []):
                if "page" in it and it["page"][:1].isdigit():
                    region = "answers" if it.get("region") == "answers" else "text"
                    named[it["id"].split(":", 1)[1]] = (d, rng(it["page"]), region, grp)
    eqs = {d: eq_pages(d) for d in DRAFTS}

    anchors = []
    for r in rows:
        item = r["item"]
        parts = item.split(":")
        if len(parts) < 3 or parts[1] not in SECTION_DRAFT:
            continue
        sec, tag = parts[1], parts[2]
        d = SECTION_DRAFT[sec]
        kind, _, num = tag.partition("-")
        num = re.sub(r"\([a-z]\)$", "", num)  # part of an exercise or answer: ex-103(b)
        page = int(r["page"]) if r["page"].isdigit() else None
        span, region, basis = None, "text", ""
        if kind in ("ex", "ans") and num.isdigit():
            hit = (exspan if kind == "ex" else anspan)[d].get(int(num))
            if kind == "ans":
                region = "answers"
            if hit:
                span = hit[:2]
                basis = hit[2] or ("exercise sidecar page..next exercise page" if kind == "ex"
                                   else "sidecar answer_page..next answer page")
            else:
                basis = f"draft has no {kind} {num} (draft {d} has {len(ex[d])} exercises)"
        elif kind in ("alg", "thm", "fig", "table"):
            hit = named.get(f"{sec}:{tag}")
            if hit:
                span, region, basis = hit[1], hit[2], f"draft {hit[3]} entry page"
            else:
                basis = f"draft record lists no {tag}"
        elif kind == "eq" and num.isdigit():
            pp = eqs[d].get(int(num))
            if pp:
                span, basis = (min(pp), max(pp)), "rendered draft: '(n)' at line end"
            else:
                basis = "equation numbers do not survive pdftotext (rendered as '()'); not matched"
        if kind == "ans":
            region = "answers"
        z = zone_of(d, region)
        if span is None or page is None:
            verdict, pred = "no-draft-item", ""
        else:
            lo, hi = span[0] + z["offset"], span[1] + z["offset"]
            pred = f"{lo}-{hi}" if hi != lo else str(lo)
            if lo <= page <= hi:
                verdict = "exact" if page == lo else "within-span"
            else:
                verdict = "divergence"
        anchors.append(dict(errata_row=r["id"], printed_page=r["page"], item=item, draft=d,
                            zone=z["zone"],
                            draft_span=("" if span is None else f"{span[0]}-{span[1]}"),
                            offset=z["offset"], predicted_printed=pred, verdict=verdict,
                            errata_standing=r["standing"], basis=basis))

    # zone standing from exact anchors on numbered items
    for z in zs:
        za = [a for a in anchors if a["zone"] == z["zone"]]
        z["anchors_exact"] = sum(a["verdict"] == "exact" for a in za)
        z["anchors_within_span"] = sum(a["verdict"] == "within-span" for a in za)
        z["divergences"] = sum(a["verdict"] == "divergence" for a in za)
        z["no_draft_item"] = sum(a["verdict"] == "no-draft-item" for a in za)
        z["offset_standing"] = "observed" if z["anchors_exact"] >= 2 else "provisional"

    OUT.mkdir(parents=True, exist_ok=True)
    zcols = ["zone", "draft", "region", "draft_pages", "offset", "printed_pages", "anchors_exact",
             "anchors_within_span", "divergences", "no_draft_item", "offset_standing"]
    with open(OUT / "page-zones.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, zcols, delimiter="\t", extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(zs)
    acols = list(anchors[0].keys())
    with open(OUT / "errata-anchors.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, acols, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(anchors)

    # item alignment
    zstand = {(z["draft"], z["region"]): z for z in zs}
    hits = {}
    for a in anchors:
        if a["verdict"] in ("exact", "within-span"):
            hits.setdefault(a["item"], []).append(a["errata_row"])
        elif a["verdict"] == "divergence":
            hits.setdefault(a["item"] + "#div", []).append(a["errata_row"])
    items = []

    def add(d, kind, label, v4item, dpage, region):
        z = zstand[(d, region)]
        p0, p1 = rng(dpage)
        pp = f"{p0 + z['offset']}" + (f"-{p1 + z['offset']}" if p1 != p0 else "")
        if v4item and v4item + "#div" in hits:
            st, ev = "divergence", "errata " + ", ".join(hits[v4item + "#div"])
        elif v4item and v4item in hits:
            st, ev = "observed", "errata " + ", ".join(hits[v4item])
        elif z["offset_standing"] == "observed":
            st, ev = "provisional", f"zone offset {z['offset']:+d} (observed zone {z['zone']})"
        else:
            st, ev = "conjecture", f"zone offset {z['offset']:+d} (provisional zone {z['zone']})"
        items.append(dict(draft=d, draft_item=label, kind=kind, v4f5_item=v4item or "",
                          draft_page=dpage, region=region, printed_page=pp, standing=st,
                          evidence=ev))

    for d, (sec, _) in DRAFTS.items():
        u = units[d]
        for s in u.get("subsections", []):
            add(d, "subsection", s["title"], "", s["page"], "text")
        for grp, kind in (("algorithms", "algorithm"), ("theorems", "theorem"),
                          ("figures", "figure"), ("tables", "table")):
            for it in u.get(grp, []):
                if not it.get("page", "")[:1].isdigit():
                    continue
                region = "answers" if it.get("region") == "answers" else "text"
                tag = it["id"].split(":")[-1]
                add(d, kind, it["id"], f"v4f5:{sec}:{tag}", it["page"], region)
        for r in ex[d]:
            n = r["n"]
            add(d, "exercise", r["item"], f"v4f5:{sec}:ex-{n}", r["page"], "text")
            if r.get("answer_page", "")[:1].isdigit():
                add(d, "answer", r["item"].replace(":ex-", ":ans-"), f"v4f5:{sec}:ans-{n}",
                    r["answer_page"], "answers")
    icols = list(items[0].keys())
    with open(OUT / "item-alignment.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, icols, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(items)

    from collections import Counter
    print("zones:")
    for z in zs:
        print(" ", {k: z[k] for k in zcols})
    print("anchor verdicts:", Counter(a["verdict"] for a in anchors))
    print("item standings:", Counter((i["kind"], i["standing"]) for i in items))


if __name__ == "__main__":
    main()

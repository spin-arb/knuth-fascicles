#!/usr/bin/env python3
"""Align printed Volume 4 Fascicle 3 (v4f3) to the pf3a/pf3b draft unit records.

Adapted from research/inventory/v4f2-printed-units/tools/align.py. pf3b carries two sections
(7.2.1.4, 7.2.1.5), so zones are per section and region; the two pf3b sections use their draft's
offsets and each zone's standing comes from its own anchors.

Inputs (all in the repository or the digest-checked cache):
  inventory/units/pf3{a,b}/*.toml and *.exercises.tsv   draft items with draft folios
  inventory/errata/err4f3.textxt/*.tsv                     err4f3 rows: printed page + named item
  sources/cache/fasc3{a,b}.txt                           rendered drafts (pdftotext -layout)

Outputs (research/inventory/v4f3-printed-units/data/):
  page-zones.tsv       zone, draft span, offset, printed span, anchor counts, standing
  errata-anchors.tsv   every err4f3 row naming an item: draft span, predicted printed span, verdict
  item-alignment.tsv   every draft item: predicted printed page, standing, evidence

Run from the repository root:  python3 research/inventory/v4f3-printed-units/tools/align.py
"""
import csv
import glob
import re
import tomllib
from collections import Counter
from pathlib import Path

ROOT = Path(".")
OUT = ROOT / "research/inventory/v4f3-printed-units/data"

SECTIONS = {"7.2.1.3": "pf3a", "7.2.1.4": "pf3b", "7.2.1.5": "pf3b"}
# folio = PDF page - FRONT: pf3a folio 1 is PDF p.5; pf3b folio 0 is PDF p.5
FRONT = {"pf3a": 4, "pf3b": 5}
# offsets print minus draft, as measured by fascicle-inventory--prefascicles-3a-3b (LOG.md,
# data/errata-align-4f3.tsv); re-tested here against every errata anchor, not assumed.
OFFSETS = {("pf3a", "text"): 0, ("pf3a", "answers"): 51,
           ("pf3b", "text"): 36, ("pf3b", "answers"): 59}
# err4f3.textxt:21 raises every figure number by 20 in a later printing (Fig. 26 becomes 46); the
# resolved errata rows name the later numbers. Draft (taken as first-printing) number = n - 20.
FIG_SHIFT = 20

# Attempt 2 (LOG.md): the 7.2.1.3 answers zone does not hold one offset. Anchors for answers 70
# and 77 (draft folios 49-50) sit one page later than +51 predicts, while answers 2-62 (folios
# 36-48) and 107 (folio 57) agree with +51. Sub-zones by draft folio, each with its own standing.
ZONE_SPLITS = {"7.2.1.3:answers": [(36, 48, 51), (49, 50, 52), (51, 56, 51), (57, 58, 51)]}
FITTED = {"7.2.1.3:answers:49-50"}
# Draft items the draft unit records lack, found by reading the rendered draft (LOG.md).
EXTRA = {"7.2.1.5:fig-36": ((44, 45), "text",
         "rendered pf3b folios 44-45: the illustration for exercise 28, captioned 'Fig. 35' in the"
         " draft (a second Fig. 35; the pf3b record lists only the one on folio 37); err4f3 renames"
         " it Fig. 56, i.e. 36 in first-printing numbering; text reference on folio 44, caption on 45")}
# Hand readings of anchors whose head number disagrees with the draft (LOG.md, attempt 2).
NOTES = {
    "err4f3.textxt:28": "the changed list (shadow example of a binary string) is in draft exercise 104 on folio 35,"
                        " which +0 puts on p.35; the head's 'exercise 34' does not match the draft numbering"
                        " (draft exercise 34 is on folio 29); page consistent with exercise 104",
    "err4f3.textxt:67": "draft exercise 19 is on folio 19 (p.55 by +36), and err4f3 rows :66 (exercise 18, last line)"
                        " and :68 (exercise 21) put its neighbours on p.55; the head's p.54 is not explained here",
    "err4f3.textxt:115": "step V4 (Algorithm V) is in draft answer 12 on folio 38 (p.89 by +51), not in answer 9"
                         " (folio 37); the head's page matches answer 12, its answer number does not match the draft",
}

def rng(s):
    m = re.match(r"\s*(\d+)(?:-(\d+))?", s)
    a = int(m.group(1))
    return a, int(m.group(2) or a)


def load():
    units, ex = {}, {}
    for sec, d in SECTIONS.items():
        units[sec] = tomllib.load(open(ROOT / f"inventory/units/{d}/{sec}.toml", "rb"))
        with open(ROOT / f"inventory/units/{d}/{sec}.exercises.tsv") as f:
            ex[sec] = list(csv.DictReader(f, delimiter="\t"))
    rows = []
    for f in sorted(glob.glob(str(ROOT / "inventory/errata/err4f3.textxt/*.tsv"))):
        with open(f) as fh:
            rows += list(csv.DictReader(fh, delimiter="\t"))
    rows.sort(key=lambda r: int(r["id"].split(":")[1]))
    return units, ex, rows


def zones(units):
    out = []
    for sec, d in SECTIONS.items():
        u = units[sec]
        t0, _ = rng(u["pages"])
        _, x1 = rng(u["exercise_pages"])
        a0, a1 = rng(u["answer_pages"])
        for region, (p0, p1) in (("text", (t0, x1)), ("answers", (a0, a1))):
            name = f"{sec}:{region}"
            parts = ZONE_SPLITS.get(name, [(p0, p1, OFFSETS[(d, region)])])
            for q0, q1, off in parts:
                zn = name if len(parts) == 1 else f"{name}:{q0}-{q1}"
                out.append(dict(zone=zn, section=sec, draft=d, region=region,
                                draft_pages=f"{q0}-{q1}", offset=off,
                                printed_pages=f"{q0 + off}-{q1 + off}", lo=q0, hi=q1))
    return out


def draft_page(p, front):
    """a sidecar page value as a draft folio: '49' -> 49; 'pdf33' (unnumbered page) -> 33 - front."""
    if p and p[0].isdigit():
        return int(rng(p)[0])
    m = re.fullmatch(r"pdf(\d+)", p or "")
    return int(m.group(1)) - front if m else None


def spans(exrows, key, front):
    """item number -> (first draft page, last draft page, basis), the last page being the next
    item's start page. An item with no page of its own is bracketed by its neighbours."""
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


_RENDER = {}


def rendered(d):
    if d not in _RENDER:
        raw = (ROOT / f"sources/cache/fasc{d[2:]}.txt").read_text(errors="replace").split("\f")
        _RENDER[d] = {i + 1 - FRONT[d]: pg for i, pg in enumerate(raw)}
    return _RENDER[d]


def eq_pages(sec, units):
    """equation number -> draft folios (within the section's text pages) where '(n)' ends a line."""
    d = SECTIONS[sec]
    lo, hi = rng(units[sec]["pages"])
    pages = rendered(d)
    out = {}
    for f in range(lo, hi + 1):
        for line in pages.get(f, "").splitlines():
            m = re.search(r"\((\d+)\)\s*$", line)
            if m and (len(line.strip()) > 8 or re.fullmatch(r"\(\d+\)", line.strip())):
                out.setdefault(int(m.group(1)), []).append(f)
    return out


def step_span(d, letter, lo, hi):
    """draft folios (within lo..hi) carrying a step label of Algorithm <letter>: 'P4. [' ."""
    pages = rendered(d)
    hits = [f for f in range(lo, hi + 1)
            if re.search(rf"(^|\s){letter}\d+(\.\d+)?\.\s*\[", pages.get(f, ""), re.M)]
    return (min(hits), max(hits)) if hits else None


def table_page(d, n, lo, hi):
    pages = rendered(d)
    hits = [f for f in range(lo, hi + 1) if re.search(rf"Table\s*{n}\b", pages.get(f, ""))]
    return (hits[0], hits[0]) if hits else None


def main():
    units, ex, rows = load()
    zs = zones(units)

    def zone_of(sec, region, folio=None):
        c = [z for z in zs if z["section"] == sec and z["region"] == region]
        if folio is not None:
            for z in c:
                if z["lo"] <= folio <= z["hi"]:
                    return z
        return c[0]

    exspan = {s: spans(ex[s], "page", FRONT[d]) for s, d in SECTIONS.items()}
    anspan = {s: spans(ex[s], "answer_page", FRONT[d]) for s, d in SECTIONS.items()}
    named = {}
    for sec in SECTIONS:
        u = units[sec]
        for grp in ("algorithms", "theorems", "figures", "tables"):
            for it in u.get(grp, []):
                if "page" in it and it["page"][:1].isdigit():
                    region = "answers" if it.get("region") == "answers" else "text"
                    named[it["id"].split(":", 1)[1]] = (rng(it["page"]), region, grp)
    eqs = {s: eq_pages(s, units) for s in SECTIONS}

    anchors = []
    for r in rows:
        item = r["item"]
        parts = item.split(":")
        if len(parts) < 3 or parts[1] not in SECTIONS:
            continue
        sec, tag = parts[1], parts[2]
        d = SECTIONS[sec]
        u = units[sec]
        kind, _, num = tag.partition("-")
        num = re.sub(r"\([a-z]\)$", "", num)
        page = int(r["page"]) if r["page"].isdigit() else None
        span, region, basis = None, "text", ""
        draft_tag = tag
        if kind == "fig" and num.isdigit():
            draft_tag = f"fig-{int(num) - FIG_SHIFT}"
        fm = re.search(r"formerly (\d+)", r["location"])
        if kind in ("ex", "ans") and fm:
            num = fm.group(1)
            basis = f"head says 'formerly {num}': compared with draft {kind} {num}; "
        if kind in ("ex", "ans") and num.isdigit():
            hit = (exspan if kind == "ex" else anspan)[sec].get(int(num))
            if hit:
                span = hit[:2]
                basis += hit[2] or ("exercise sidecar page..next exercise page" if kind == "ex"
                                    else "sidecar answer_page..next answer page")
            else:
                basis = f"draft has no {kind} {num} (draft {d}:{sec} has {len(ex[sec])} exercises)"
        elif kind in ("alg", "thm", "fig", "table"):
            hit = named.get(f"{sec}:{draft_tag}")
            if not hit and f"{sec}:{draft_tag}" in EXTRA:
                e = EXTRA[f"{sec}:{draft_tag}"]
                hit = (e[0], e[1], "read by hand: " + e[2])
            if hit:
                span, region, basis = hit[0], hit[1], f"draft {hit[2]} entry page"
                if draft_tag != tag:
                    basis += f" ({tag} read as draft {draft_tag}: err4f3.textxt:21 renumbering)"
                if kind == "alg" and hit[1] == "text":
                    ss = step_span(d, num, rng(u["pages"])[0], rng(u["exercise_pages"])[0])
                    if ss:
                        span = (min(span[0], ss[0]), max(span[1], ss[1]))
                        basis = "heading page..last folio with a step label of this letter (rendered draft)"
            elif kind == "table" and num.isdigit():
                span = table_page(d, num, rng(u["pages"])[0], rng(u["exercise_pages"])[0])
                basis = "first folio naming 'Table n' in the rendered draft" if span else f"draft record lists no {tag}"
            else:
                basis = f"draft record lists no {draft_tag}" + (
                    f" ({tag} read as draft {draft_tag}: err4f3.textxt:21 renumbering)" if draft_tag != tag else "")
        elif kind == "eq" and num.isdigit():
            pp = eqs[sec].get(int(num))
            if pp:
                span, basis = (min(pp), max(pp)), "rendered draft: '(n)' at line end within the section"
            else:
                basis = "equation number not found at a line end in the rendered draft section; not matched"
        if kind == "ans":
            region = "answers"
        z = zone_of(sec, region, span[0] if span else None)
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
                            errata_standing=r["standing"], basis=basis,
                            hand_reading=NOTES.get(r["id"], "")))

    for z in zs:
        za = [a for a in anchors if a["zone"] == z["zone"]]
        z["anchors_exact"] = sum(a["verdict"] == "exact" for a in za)
        z["anchors_within_span"] = sum(a["verdict"] == "within-span" for a in za)
        z["divergences"] = sum(a["verdict"] == "divergence" for a in za)
        z["no_draft_item"] = sum(a["verdict"] == "no-draft-item" for a in za)
        z["offset_standing"] = "observed" if z["anchors_exact"] >= 2 else "provisional"
        if z["zone"] in FITTED:  # offset fitted to the very anchors that exposed it: not independent
            z["offset_standing"] = "provisional"

    OUT.mkdir(parents=True, exist_ok=True)
    zcols = ["zone", "draft", "region", "draft_pages", "offset", "printed_pages", "anchors_exact",
             "anchors_within_span", "divergences", "no_draft_item", "offset_standing"]
    with open(OUT / "page-zones.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, zcols, delimiter="\t", extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(zs)
    with open(OUT / "errata-anchors.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, list(anchors[0].keys()), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(anchors)

    hits = {}
    for a in anchors:
        if a["verdict"] in ("exact", "within-span"):
            hits.setdefault(a["item"], []).append(a["errata_row"])
        elif a["verdict"] == "divergence":
            hits.setdefault(a["item"] + "#div", []).append(a["errata_row"])
    items = []

    def add(sec, kind, label, v4item, dpage, region):
        d = SECTIONS[sec]
        p0, p1 = rng(dpage)
        z = zone_of(sec, region, p0)
        pp = f"{p0 + z['offset']}" + (f"-{p1 + z['offset']}" if p1 != p0 else "")
        if v4item and v4item + "#div" in hits:
            st, ev = "divergence", "errata " + ", ".join(hits[v4item + "#div"])
        elif v4item and v4item in hits:
            st, ev = "observed", "errata " + ", ".join(hits[v4item])
        elif z["offset_standing"] == "observed":
            st, ev = "provisional", f"zone offset {z['offset']:+d} (observed zone {z['zone']})"
        else:
            st, ev = "conjecture", f"zone offset {z['offset']:+d} (provisional zone {z['zone']})"
        items.append(dict(draft=d, section=sec, draft_item=label, kind=kind, v4f3_item=v4item or "",
                          draft_page=dpage, region=region, printed_page=pp, standing=st,
                          evidence=ev))

    for sec, d in SECTIONS.items():
        u = units[sec]
        for s in u.get("subsections", []):
            add(sec, "subsection", s["title"], "", s["page"], "text")
        for grp, kind in (("algorithms", "algorithm"), ("theorems", "theorem"),
                          ("figures", "figure"), ("tables", "table")):
            for it in u.get(grp, []):
                if not it.get("page", "")[:1].isdigit():
                    continue
                region = "answers" if it.get("region") == "answers" else "text"
                tag = it["id"].split(":")[-1]
                if kind == "figure":  # errata rows name the renumbered figure (n + 20)
                    tag = f"fig-{int(tag.split('-')[1]) + FIG_SHIFT}"
                add(sec, kind, it["id"], f"v4f3:{sec}:{tag}", it["page"], region)
        for key, (sp, region, why) in EXTRA.items():
            if key.startswith(sec + ":"):
                tag = key.split(":")[1]
                add(sec, "figure", f"{d}:{sec} folios {sp[0]}-{sp[1]} (not in the draft record)",
                    f"v4f3:{sec}:fig-{int(tag.split('-')[1]) + FIG_SHIFT}", f"{sp[1]}", region)
        for r in ex[sec]:
            n = r["n"]
            if r.get("page", "")[:1].isdigit() or r.get("page", "").startswith("pdf"):
                add(sec, "exercise", r["item"], f"v4f3:{sec}:ex-{n}", str(draft_page(r["page"], FRONT[d])), "text")
            if r.get("answer_page", "")[:1].isdigit():
                add(sec, "answer", r["item"].replace(":ex-", ":ans-"), f"v4f3:{sec}:ans-{n}",
                    r["answer_page"], "answers")
    with open(OUT / "item-alignment.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, list(items[0].keys()), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(items)

    print("zones:")
    for z in zs:
        print(" ", {k: z[k] for k in zcols})
    print("anchor verdicts:", Counter(a["verdict"] for a in anchors))
    for a in anchors:
        if a["verdict"] in ("divergence", "no-draft-item"):
            print("  ", a["verdict"], a["errata_row"], a["printed_page"], a["item"], a["predicted_printed"], a["basis"])
    print("item standings:", Counter((i["kind"], i["standing"]) for i in items))


if __name__ == "__main__":
    main()

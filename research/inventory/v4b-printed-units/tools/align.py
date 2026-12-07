#!/usr/bin/env python3
"""Align printed Volume 4B (2022) to the pf5a/pf5b/pf5c/pf6a draft unit records, piecewise.

Volume 4B is a reset hardcover, so no single offset per zone is assumed (README, frozen rule).
For each (section, region) every err4b row naming a numbered item with a draft counterpart is an
anchor whose offset interval is [printed - draft_hi, printed - draft_lo]. Anchors ordered by draft
page are grouped into segments: maximal runs whose offset intervals share a common value. The
contents start page of each section is a further anchor (kind 'contents').

Inputs:
  inventory/units/pf5{a,b,c}/, inventory/units/pf6a/      draft items and draft folios
  inventory/errata/err4b.textxt/*.tsv                     err4b rows: printed page + named item
  research/errata/err4b-resolution/data/sections.tsv      4B contents spans
  inventory/units/v4f5/, inventory/units/v4f6/            printed fascicle pages (comparison)
  sources/cache/fasc{5a,5b,5c,6a}.txt                     rendered drafts (step and equation pages)

Outputs (research/inventory/v4b-printed-units/data/): anchors.tsv, segments.tsv, items.tsv

Run from the repository root.
"""
import csv
import glob
import re
import tomllib
from collections import Counter
from pathlib import Path

ROOT = Path(".")
OUT = ROOT / "research/inventory/v4b-printed-units/data"

# draft -> (section, PDF pages before folio 1 in the rendering, fascicle work)
DRAFTS = {"pf5a": ("mpr", 6, "v4f5"), "pf5b": ("7.2.2", 5, "v4f5"),
          "pf5c": ("7.2.2.1", 6, "v4f5"), "pf6a": ("7.2.2.2", 8, "v4f6")}
SECTION_DRAFT = {v[0]: k for k, v in DRAFTS.items()}
# pf5b folio 1 is an MPR stub; 7.2.2 opens on folio 2 (v4f5-printed-units README, divergence 2)
FIRST_OWN_FOLIO = {"pf5b": 2}
# draft sidecar answer pages recorded 'none found' whose answer this investigation found in the
# rendered draft ('N.' opening a line on that folio; data/draft-sidecar-repairs.tsv). Used here,
# not written back to the pf5c records (not this investigation's path).
REPAIRS = {"pf5c:7.2.2.1:ex-30": "125", "pf5c:7.2.2.1:ex-69": "135",
           "pf5c:7.2.2.1:ex-202": "175", "pf5c:7.2.2.1:ex-238": "182",
           "pf5c:7.2.2.1:ex-252": "184"}


def rng(s):
    m = re.match(r"\s*(\d+)(?:-(\d+))?", s)
    a = int(m.group(1))
    return a, int(m.group(2) or a)


def draft_page(p, front):
    if p and p[0].isdigit():
        return rng(p)[0]
    m = re.fullmatch(r"pdf(\d+)", p or "")
    return int(m.group(1)) - front if m else None


def spans(exrows, key, front):
    seq = sorted((int(r["n"]), draft_page(r.get(key, ""), front)) for r in exrows)
    known = [(n, p) for n, p in seq if p is not None]
    out = {}
    for i, (n, p) in enumerate(known):
        nxt = known[i + 1][1] if i + 1 < len(known) else p
        out[n] = (p, max(p, nxt))
    return out


def rendered(d):
    path = ROOT / f"sources/cache/fasc{d[2:]}.txt"
    return path.read_text(errors="replace").split("\f") if path.exists() else []


def folio_pages(d):
    front = DRAFTS[d][1]
    return {i + 1 - front: pg for i, pg in enumerate(rendered(d))}


def load():
    units, ex, fasc = {}, {}, {}
    for d, (sec, _, fw) in DRAFTS.items():
        units[d] = tomllib.load(open(ROOT / f"inventory/units/{d}/{sec}.toml", "rb"))
        with open(ROOT / f"inventory/units/{d}/{sec}.exercises.tsv") as f:
            ex[d] = list(csv.DictReader(f, delimiter="\t"))
        for r in ex[d]:
            if r["item"] in REPAIRS:
                r["answer_page"] = REPAIRS[r["item"]]
                r["repaired"] = "answer page found in rendered draft (sidecar: none found)"
        with open(ROOT / f"inventory/units/{fw}/{sec}.exercises.tsv") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                fasc[r["draft_item"]] = (r["item"], r["page"], r.get("answer_page", ""))
    rows = []
    for f in sorted(glob.glob(str(ROOT / "inventory/errata/err4b.textxt/*.tsv"))):
        with open(f) as fh:
            rows += list(csv.DictReader(fh, delimiter="\t"))
    rows.sort(key=lambda r: int(r["id"].split(":")[1]))
    secs = {}
    with open(ROOT / "research/errata/err4b-resolution/data/sections.tsv") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            secs.setdefault(r["unit"].split(":")[1], []).append(r)
    return units, ex, fasc, rows, secs


def region_bounds(units, d):
    u = units[d]
    t0 = FIRST_OWN_FOLIO.get(d, rng(u["pages"])[0])
    _, x1 = rng(u["exercise_pages"])
    a0, a1 = rng(u["answer_pages"])
    return {"text": (t0, x1), "answers": (a0, a1)}


def open_fraction(d, folio, num):
    """how far down the rendered draft folio (0..1, by non-blank lines) item 'num.' opens."""
    ls = [l for l in folio_pages(d).get(folio, "").splitlines() if l.strip()]
    for i, l in enumerate(ls):
        if re.match(rf"\s*x?\s*{num}\.(\s|$)", l):
            return i / len(ls)
    return None


def step_page(d, alg_span, step):
    """draft folio within the algorithm's span (+1 page) where '<step>.' opens a step."""
    pages = folio_pages(d)
    for p in range(alg_span[0], alg_span[1] + 2):
        if re.search(rf"(^|\s){re.escape(step)}\.\s*\[", pages.get(p, ""), re.M):
            return p
    return None


def eq_pages(d, text_end):
    """equation number -> draft folio of its display: the first text-region folio, at or after the
    folio chosen for the largest smaller equation number, where '(n)' ends a line. Equation numbers
    increase through the text, so later line-final references are skipped. A number that never
    ends a line (pdftotext renders some as '()') is not matched."""
    cand = {}
    for folio, pg in folio_pages(d).items():
        if folio < 1 or folio > text_end:
            continue
        for line in pg.splitlines():
            m = re.search(r"\((\d+)\)\s*$", line)
            if m and len(line.strip()) > 8:
                cand.setdefault(int(m.group(1)), []).append(folio)
    # a number with several candidate folios (later line-final references) takes the candidate
    # nearest the folios of the neighbouring numbers n-3..n+3 that have a single candidate
    uniq = {n: f[0] for n, f in cand.items() if len(set(f)) == 1}
    out = {}
    for n, fs in cand.items():
        if n in uniq:
            out[n] = uniq[n]
            continue
        near = [uniq[m] for m in range(n - 3, n + 4) if m in uniq]
        if near:
            ref = sorted(near)[len(near) // 2]
            out[n] = min(set(fs), key=lambda f: (abs(f - ref), f))
    return out


def main():
    units, ex, fasc, rows, secs = load()
    bounds = {d: region_bounds(units, d) for d in DRAFTS}
    exspan = {d: spans(ex[d], "page", DRAFTS[d][1]) for d in DRAFTS}
    anspan = {d: spans(ex[d], "answer_page", DRAFTS[d][1]) for d in DRAFTS}
    named = {}
    for d in DRAFTS:
        for grp in ("algorithms", "theorems", "figures", "tables"):
            for it in units[d].get(grp, []):
                if it.get("page", "")[:1].isdigit():
                    named[it["id"].split(":", 1)[1]] = (d, rng(it["page"]), grp)
    eqs = {d: eq_pages(d, bounds[d]["text"][1]) for d in DRAFTS}

    anchors = []
    # contents anchors: each section's text starts on its contents page (draft first own folio);
    # MPR answers start on p.370 (contents 'Answers 370'), pf5a answers on folio 27.
    for sec, d in SECTION_DRAFT.items():
        start = int(next(r for r in secs[sec] if "contents" in r["basis"])["first"])
        t0 = bounds[d]["text"][0]
        anchors.append(dict(errata_row="contents", printed_page=start, item=f"v4b:{sec}:start",
                            draft=d, region="text", kind="contents", draft_lo=t0, draft_hi=t0,
                            basis="publisher contents start page = draft first folio of section"))
    anchors.append(dict(errata_row="contents", printed_page=370, item="v4b:answers:start",
                        draft="pf5a", region="answers", kind="contents",
                        draft_lo=bounds["pf5a"]["answers"][0], draft_hi=bounds["pf5a"]["answers"][0],
                        basis="publisher contents 'Answers 370'; Notes-on-exercises answer precedes MPR answer 1 on the same page (err4b.textxt rows on p.370)"))
    other = []
    for r in rows:
        parts = r["item"].split(":")
        if len(parts) < 3 or parts[1] not in SECTION_DRAFT or not r["page"].isdigit():
            other.append(r)
            continue
        sec, tag = parts[1], parts[2]
        d = SECTION_DRAFT[sec]
        kind, _, num = tag.partition("-")
        num = re.sub(r"\([a-z]+\)$", "", num)
        page = int(r["page"])
        span, region, basis = None, "text", ""
        if kind in ("ex", "ans") and num.isdigit():
            region = "answers" if kind == "ans" else "text"
            hit = (exspan if kind == "ex" else anspan)[d].get(int(num))
            if hit:
                span = hit
                basis = "draft sidecar page..next item's page"
                # an item opening in the last fifth of its draft page, keyed by a later line,
                # may sit one page on in print after any reflow: widen the span by one page
                frac = open_fraction(d, span[0], num)
                lm = re.search(r"line (\d+)|last line|line \$-", r["location"])
                if frac is not None and frac >= 0.8 and span[1] == span[0] and lm and \
                        lm.group(1) != "1":
                    span = (span[0], span[0] + 1)
                    basis += f"; opens at {frac:.0%} down its draft page and the key names a later line, so the next page is admitted"
            else:
                basis = f"draft {d} has no {kind} {num} ({len(ex[d])} exercises)"
        elif kind in ("alg", "thm", "fig", "table"):
            hit = named.get(f"{sec}:{tag}")
            if hit:
                span, basis = hit[1], f"draft {hit[2]} entry page"
                if hit[2] == "algorithms":
                    region = "text" if hit[1][0] <= bounds[d]["text"][1] else "answers"
                    m = re.search(r"step ([A-Z]\d+)", r["location"])
                    if m:
                        sp = step_page(d, hit[1], m.group(1))
                        if sp:
                            span = (sp, sp)
                            basis = f"step {m.group(1)} found on rendered draft folio {sp}"
                else:
                    region = "text" if hit[1][0] <= bounds[d]["text"][1] else "answers"
            else:
                basis = f"draft record lists no {tag}"
        elif kind == "eq" and num.isdigit():
            pp = eqs[d].get(int(num))
            if pp:
                span, basis = (pp, pp), "rendered draft: line-final '(n)' (nearest to neighbouring equations when repeated)"
            else:
                basis = "equation number not matched in the rendered draft"
        else:
            other.append(r)
            continue
        a = dict(errata_row=r["id"], printed_page=page, item=r["item"], draft=d, region=region,
                 kind=kind, draft_lo=span[0] if span else "", draft_hi=span[1] if span else "",
                 basis=basis)
        anchors.append(a)

    # verdicts against the 4B contents/answer spans and segmentation
    def sec_span(sec, region):
        rs = [r for r in secs[sec] if ("answers" in r["basis"]) == (region == "answers")]
        return int(rs[0]["first"]), int(rs[-1]["last"])

    segments = []
    for d, (sec, _, _) in DRAFTS.items():
        for region in ("text", "answers"):
            lo_p, hi_p = sec_span(sec, region)
            za = [a for a in anchors if a["draft"] == d and a["region"] == region]
            for a in za:
                if a["draft_lo"] == "":
                    a["verdict"] = "no-draft-item"
                    continue
                a["off_lo"] = a["printed_page"] - a["draft_hi"]
                a["off_hi"] = a["printed_page"] - a["draft_lo"]
                a["verdict"] = "in-span" if lo_p <= a["printed_page"] <= hi_p else "divergence"
            good = sorted((a for a in za if a.get("verdict") == "in-span"),
                          key=lambda a: (a["draft_lo"], a["printed_page"]))
            seg, prev = None, None
            for a in good:
                if prev and a["printed_page"] < prev["printed_page"] and \
                        a["draft_lo"] > prev["draft_hi"]:
                    a["verdict"] = "order-break"
                if seg and max(seg["olo"], a["off_lo"]) <= min(seg["ohi"], a["off_hi"]):
                    seg["olo"], seg["ohi"] = max(seg["olo"], a["off_lo"]), min(seg["ohi"], a["off_hi"])
                    seg["anchors"].append(a)
                else:
                    seg = dict(draft=d, section=sec, region=region, olo=a["off_lo"],
                               ohi=a["off_hi"], anchors=[a])
                    segments.append(seg)
                prev = a
    for i, s in enumerate(segments):
        s["id"] = f"{s['section']}:{s['region']}:{sum(1 for t in segments[:i] if t['section'] == s['section'] and t['region'] == s['region']) + 1}"
        s["dlo"] = min(a["draft_lo"] for a in s["anchors"])
        s["dhi"] = max(a["draft_hi"] for a in s["anchors"])
        s["plo"] = min(a["printed_page"] for a in s["anchors"])
        s["phi"] = max(a["printed_page"] for a in s["anchors"])
        n_err = sum(a["kind"] != "contents" for a in s["anchors"])
        s["standing"] = "observed" if len(s["anchors"]) >= 2 else "provisional"
        s["n"] = len(s["anchors"])
        s["n_errata"] = n_err
        for a in s["anchors"]:
            a["segment"] = s["id"]

    def place(d, region, p0, p1):
        """printed page (or range) for a draft item on folios p0..p1, with standing and basis."""
        segs = [s for s in segments if s["draft"] == d and s["region"] == region]
        sec = DRAFTS[d][0]
        lo_p, hi_p = sec_span(sec, region)
        for s in segs:
            if s["dlo"] <= p0 and p1 <= s["dhi"] and s["olo"] == s["ohi"]:
                o = s["olo"]
                pp = f"{p0 + o}" + (f"-{p1 + o}" if p1 != p0 else "")
                st = "provisional" if s["standing"] == "observed" else "conjecture"
                return pp, st, f"inside segment {s['id']} (offset {o:+d}, {s['standing']}, {s['n']} anchors)"
        before = [s for s in segs if s["dlo"] <= p0]
        after = [s for s in segs if s["dhi"] >= p1 and s["dlo"] > p0] or \
                [s for s in segs if s["dhi"] >= p1]
        b = before[-1] if before else None
        a = after[0] if after else None
        if b and a is b:  # inside a segment whose offset is an interval
            lo, hi = p0 + b["olo"], p1 + b["ohi"]
            return f"{lo}-{hi}", "provisional", f"inside segment {b['id']} whose offset is {b['olo']:+d}..{b['ohi']:+d}; exact page unknown"
        offs = [x for s in (b, a) if s for x in (s["olo"], s["ohi"])]
        lo = p0 + min(offs) if offs else lo_p
        hi = p1 + max(offs) if offs else hi_p
        # the answer spans in sections.tsv (other than the contents' 'Answers 370') come from the
        # errata's own answer numbers, not the contents, so they do not bound an unnamed answer
        floor = lo_p if (region == "text" or sec == "mpr") else 0
        if b:
            lo = max(lo, b["phi"] if b["dhi"] <= p0 else b["plo"])
        else:
            lo = max(lo, floor)
        if a:
            hi = min(hi, a["plo"] if a["dlo"] >= p1 else a["phi"])
        else:
            hi = min(hi, hi_p) if region == "text" else hi
        lo, hi = max(lo, floor), max(lo, hi)
        why = "between " + (b["id"] if b else "section start") + " and " + \
              (a["id"] if a else "section end") + "; exact page unknown"
        return (f"{lo}-{hi}" if hi != lo else str(lo)), "provisional", why

    hits = {}
    for a in anchors:
        if a["kind"] != "contents" and a.get("verdict") in ("in-span", "order-break", "divergence"):
            hits.setdefault(a["item"], []).append(a)

    items = []

    def add(d, kind, draft_item, v4b_item, dpage, region, fascicle=("", ""), extent=None):
        p0, p1 = rng(dpage)
        pp, st, why = place(d, region, p0, p1)
        if extent and extent[1] > p1:  # the item runs on to the next item's draft page
            pe, _, _ = place(d, region, extent[1], extent[1])
            pp = f"{pp.split('-')[0]}-{pe.split('-')[-1]}" if pe.split('-')[-1] != pp.split('-')[0] else pp
        hs = hits.get(v4b_item, [])
        if hs:
            pages = sorted({a["printed_page"] for a in hs})
            bad = [a for a in hs if a["verdict"] != "in-span"]
            if bad:
                st = bad[0]["verdict"]
                why = f"err4b names it on p.{pages[0]}, against predicted {pp}"
            else:
                pred = [int(x) for x in re.findall(r"\d+", pp)]
                lo, hi = pred[0], pred[-1]
                # an anchor admitted one page on (item opening low on its draft page) widens it here too
                hi += max([0] + [int(a["draft_hi"]) - max(p1, (extent or (p0, p1))[1]) for a in hs if a["draft_hi"] != ""])
                if lo <= pages[0] <= hi or (p1 > p0 and len(pred) == 1):
                    st = "observed"
                    why = f"err4b names it on p.{pages[0]}" + (
                        "" if pages[0] == lo else f", within its predicted extent {pp}")
                    if pages[-1] > pred[-1]:
                        pp = f"{lo}-{pages[-1]}"
                        why += " widened by one page (the item opens low on its draft page)"
                else:
                    st = "divergence"
                    why = f"err4b names it on p.{pages[0]}, outside predicted {pp}"
            why += " (" + ", ".join(a["errata_row"] for a in hs) + ")"
        items.append(dict(draft=d, kind=kind, draft_item=draft_item, v4b_item=v4b_item,
                          draft_page=dpage, region=region, printed_page=pp, standing=st,
                          basis=why, fascicle_item=fascicle[0], fascicle_page=fascicle[1]))

    for d, (sec, front, fw) in DRAFTS.items():
        u = units[d]
        tb = bounds[d]["text"]
        for s in u.get("subsections", []):
            if rng(s["page"])[0] < tb[0]:
                continue
            add(d, "subsection", s["title"], "", s["page"], "text")
        for grp, kind in (("algorithms", "algorithm"), ("theorems", "theorem"),
                          ("figures", "figure"), ("tables", "table")):
            for it in u.get(grp, []):
                if not it.get("page", "")[:1].isdigit():
                    continue
                region = "text" if rng(it["page"])[0] <= tb[1] else "answers"
                tag = it["id"].split(":")[-1]
                add(d, kind, it["id"], f"v4b:{sec}:{tag}", it["page"], region)
        for r in ex[d]:
            n = r["n"]
            f = fasc.get(r["item"], ("", "", ""))
            dp = draft_page(r["page"], front)
            if dp is not None:
                add(d, "exercise", r["item"], f"v4b:{sec}:ex-{n}", str(dp), "text", (f[0], f[1]),
                    exspan[d].get(int(n)))
            ap = draft_page(r.get("answer_page", ""), front)
            if ap is not None:
                add(d, "answer", r["item"].replace(":ex-", ":ans-"), f"v4b:{sec}:ans-{n}",
                    str(ap), "answers", (f[0].replace(":ex-", ":ans-") if f[0] else "", f[2]),
                    anspan[d].get(int(n)))

    OUT.mkdir(parents=True, exist_ok=True)
    acols = ["errata_row", "printed_page", "item", "kind", "draft", "region", "draft_lo",
             "draft_hi", "off_lo", "off_hi", "verdict", "segment", "basis"]
    with open(OUT / "anchors.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, acols, delimiter="\t", extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(anchors)
    scols = ["id", "draft", "section", "region", "dlo", "dhi", "plo", "phi", "olo", "ohi", "n",
             "n_errata", "standing"]
    with open(OUT / "segments.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, scols, delimiter="\t", extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(segments)
    icols = list(items[0].keys())
    with open(OUT / "items.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, icols, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(items)
    with open(OUT / "unanchored-rows.tsv", "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["errata_row", "page", "unit", "item", "reason"])
        for r in other:
            w.writerow([r["id"], r["page"], r["unit"], r["item"],
                        "no numbered draft item (line, page or unit locator, or non-draft unit)"])
    print("anchors:", Counter(a.get("verdict") for a in anchors))
    for s in segments:
        print(" ", {k: s[k] for k in scols})
    print("items:", Counter((i["kind"], i["standing"]) for i in items))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Align printed Volume 4A (2011) to the pf0b-pf4b draft unit records, piecewise.

Method as research/inventory/v4b-printed-units/tools/align.py (README, frozen rule): for each
(section, region) every err4a / all4a-pre row naming a numbered item with a draft counterpart is
an anchor whose offset interval is [printed - draft_hi, printed - draft_lo]; anchors ordered by
draft page form segments, maximal runs whose offset intervals share a common value. The contents
start page of each section is a further anchor. Figure numbers are chapter-global and were
renumbered, so figure rows never enter a segment (LOG.md).

Inputs:
  inventory/units/pf{0b,0c,1a,1b,2a,2b,3a,3b,4a,4b}/      draft items and folios
  inventory/errata/err4a.textxt/, inventory/errata/all4a-pre.ps.gz/   printed page + named item
  inventory/units/v4f1..v4f4/*.exercises.tsv               printed fascicle pages (comparison)
  sources/cache/fasc*.txt                                 rendered drafts (steps, equations)
Outputs (research/inventory/v4a-printed-units/data/): anchors.tsv, segments.tsv, items.tsv,
  unanchored-rows.tsv.  Run from the repository root.
"""
import csv
import glob
import re
import tomllib
from collections import Counter
from pathlib import Path

ROOT = Path(".")
OUT = ROOT / "research/inventory/v4a-printed-units/data"

# draft -> PDF pages before folio 1 in the rendering (running heads; LOG.md)
FRONT = {"pf0b": 4, "pf0c": 6, "pf1a": 5, "pf1b": 8, "pf2a": 4, "pf2b": 4, "pf3a": 4,
         "pf3b": 5, "pf4a": 6, "pf4b": 5}
# section -> (draft, fascicle work, printed contents start page)
SECTIONS = {
    "7.1.1": ("pf0b", "v4f0", 47), "7.1.2": ("pf0c", "v4f0", 96),
    "7.1.3": ("pf1a", "v4f1", 133), "7.1.4": ("pf1b", "v4f1", 202),
    "7.2.1.1": ("pf2a", "v4f2", 281), "7.2.1.2": ("pf2b", "v4f2", 319),
    "7.2.1.3": ("pf3a", "v4f3", 355), "7.2.1.4": ("pf3b", "v4f3", 390),
    "7.2.1.5": ("pf3b", "v4f3", 415), "7.2.1.6": ("pf4a", "v4f4", 440),
    "7.2.1.7": ("pf4b", "v4f4", 486),
}
ORDER = list(SECTIONS)
ANSWERS = (514, 817)  # contents: Answers to Exercises 514, Appendix A 818


def rng(s):
    m = re.match(r"\s*(\d+)(?:-(\d+))?", s)
    a = int(m.group(1))
    return a, int(m.group(2) or a)


def text_span(sec):
    i = ORDER.index(sec)
    start = SECTIONS[sec][2]
    end = SECTIONS[ORDER[i + 1]][2] if i + 1 < len(ORDER) else 513
    return start, end  # a section may end on the page the next one starts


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


_rend = {}


def folio_pages(d):
    if d not in _rend:
        path = ROOT / f"sources/cache/fasc{d[2:]}.txt"
        pages = path.read_text(errors="replace").split("\f") if path.exists() else []
        _rend[d] = {i + 1 - FRONT[d]: pg for i, pg in enumerate(pages)}
    return _rend[d]


def open_fraction(d, folio, num):
    ls = [l for l in folio_pages(d).get(folio, "").splitlines() if l.strip()]
    for i, l in enumerate(ls):
        if re.match(rf"\s*x?\s*{num}\.(\s|$)", l):
            return i / len(ls)
    return None


def step_page(d, alg_span, step):
    pages = folio_pages(d)
    for p in range(alg_span[0], alg_span[1] + 2):
        if re.search(rf"(^|\s){re.escape(step)}\.\s*\[", pages.get(p, ""), re.M):
            return p
    return None


def eq_pages(d, t0, t1):
    cand = {}
    for folio, pg in folio_pages(d).items():
        if folio < t0 or folio > t1:
            continue
        for line in pg.splitlines():
            m = re.search(r"\((\d+)\)\s*$", line)
            if m and len(line.strip()) > 8:
                cand.setdefault(int(m.group(1)), []).append(folio)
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


def load():
    units, ex, fasc = {}, {}, {}
    for sec, (d, fw, _) in SECTIONS.items():
        units[sec] = tomllib.load(open(ROOT / f"inventory/units/{d}/{sec}.toml", "rb"))
        with open(ROOT / f"inventory/units/{d}/{sec}.exercises.tsv") as f:
            ex[sec] = list(csv.DictReader(f, delimiter="\t"))
        fp = ROOT / f"inventory/units/{fw}/{sec}.exercises.tsv"
        if fp.exists():
            with open(fp) as f:
                for r in csv.DictReader(f, delimiter="\t"):
                    fasc[f"{sec}:{r['n']}"] = (r["item"], r["page"], r.get("answer_page", ""))
    rows = []
    for src in ("err4a.textxt", "all4a-pre.ps.gz"):
        part = []
        for f in sorted(glob.glob(str(ROOT / f"inventory/errata/{src}/*.tsv"))):
            with open(f) as fh:
                part += list(csv.DictReader(fh, delimiter="\t"))
        part.sort(key=lambda r: int(r["id"].split(":")[1]))
        rows += part
    return units, ex, fasc, rows


def main():
    units, ex, fasc, rows = load()
    bounds = {}
    for sec, u in units.items():
        t0 = rng(u["pages"])[0]
        _, x1 = rng(u["exercise_pages"])
        bounds[sec] = {"text": (t0, x1), "answers": rng(u["answer_pages"])}
    front = {sec: FRONT[SECTIONS[sec][0]] for sec in SECTIONS}
    exspan = {s: spans(ex[s], "page", front[s]) for s in SECTIONS}
    anspan = {s: spans(ex[s], "answer_page", front[s]) for s in SECTIONS}
    named = {}
    for sec, u in units.items():
        for grp in ("algorithms", "theorems", "figures", "tables"):
            for it in u.get(grp, []):
                if it.get("page", "")[:1].isdigit():
                    named[f"{sec}:{it['id'].split(':')[-1]}"] = (rng(it["page"]), grp, it["id"])
    eqs = {s: eq_pages(SECTIONS[s][0], *bounds[s]["text"]) for s in SECTIONS}

    anchors = []
    for sec, (d, _, start) in SECTIONS.items():
        t0 = bounds[sec]["text"][0]
        anchors.append(dict(errata_row="contents", row_standing="observed", printed_page=start,
                            item=f"v4a:{sec}:start", draft=d, section=sec, region="text",
                            kind="contents", draft_lo=t0, draft_hi=t0,
                            basis="publisher contents start page = draft first folio of section"))
    other = []
    for r in rows:
        parts = r["item"].split(":")
        if len(parts) < 3 or parts[1] not in SECTIONS or not r["page"].isdigit():
            other.append((r, "no numbered draft item (line, page or unit locator, or a unit without a draft record)"))
            continue
        sec, tag = parts[1], parts[2]
        d = SECTIONS[sec][0]
        kind, _, num = tag.partition("-")
        num = re.sub(r"\([a-z]+\)$", "", num)
        page = int(r["page"])
        span, region, basis = None, "text", ""
        if kind in ("ex", "ans") and num.isdigit():
            region = "answers" if kind == "ans" else "text"
            hit = (exspan if kind == "ex" else anspan)[sec].get(int(num))
            if hit:
                span = hit
                basis = "draft sidecar page..next item's page"
                frac = open_fraction(d, span[0], num)
                lm = re.search(r"line (\d+)|last line|line \$?-", r["location"])
                if frac is not None and frac >= 0.8 and span[1] == span[0] and lm and \
                        lm.group(1) != "1":
                    span = (span[0], span[0] + 1)
                    basis += f"; opens at {frac:.0%} down its draft page and the key names a later line, so the next page is admitted"
            else:
                basis = f"draft {d} {sec} has no {kind} {num} ({len(ex[sec])} exercises)"
        elif kind == "fig":
            a = dict(errata_row=r["id"], row_standing=r["standing"], printed_page=page,
                     item=r["item"], draft=d, section=sec, region="text", kind=kind,
                     draft_lo="", draft_hi="", verdict="fig-not-identity",
                     basis="figure numbers are chapter-global and were renumbered (LOG.md)")
            anchors.append(a)
            continue
        elif kind in ("alg", "thm", "table", "lemma", "cor"):
            hit = named.get(f"{sec}:{tag}")
            if hit:
                span, basis = hit[0], f"draft {hit[1]} entry page"
                region = "text" if hit[0][0] <= bounds[sec]["text"][1] else "answers"
                if hit[1] == "algorithms":
                    m = re.search(r"step ([A-Z]\d+)", r["location"])
                    if m:
                        sp = step_page(d, hit[0], m.group(1))
                        if sp:
                            span = (sp, sp)
                            basis = f"step {m.group(1)} found on rendered draft folio {sp}"
            else:
                basis = f"draft record lists no {tag}"
                m = re.search(r"step ([A-Z]\d+)", r["location"])
                if kind == "alg" and m:
                    # the step label is searched in the draft's text region (README rule: steps
                    # from the rendered draft); identity of the lettered algorithm is inferred
                    sp = step_page(d, bounds[sec]["text"], m.group(1))
                    if sp:
                        span = (sp, sp)
                        basis = (f"draft record lists no {tag}; step {m.group(1)} found on rendered "
                                 f"draft folio {sp} (identity inferred from the step label)")
        elif kind == "eq" and num.isdigit():
            pp = eqs[sec].get(int(num))
            if pp:
                span, basis = (pp, pp), "rendered draft: line-final '(n)' (nearest to neighbouring equations when repeated)"
            else:
                basis = "equation number not matched in the rendered draft"
        else:
            other.append((r, "item kind not aligned (no numbered draft counterpart)"))
            continue
        anchors.append(dict(errata_row=r["id"], row_standing=r["standing"], printed_page=page,
                            item=r["item"], draft=d, section=sec, region=region, kind=kind,
                            draft_lo=span[0] if span else "", draft_hi=span[1] if span else "",
                            basis=basis))

    segments = []
    for sec in SECTIONS:
        d = SECTIONS[sec][0]
        for region in ("text", "answers"):
            lo_p, hi_p = text_span(sec) if region == "text" else ANSWERS
            za = [a for a in anchors if a["section"] == sec and a["region"] == region
                  and a.get("verdict") != "fig-not-identity"]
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
                    continue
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
        s["n"] = len(s["anchors"])
        s["n_errata"] = sum(a["kind"] != "contents" for a in s["anchors"])
        s["n_observed_rows"] = sum(a["row_standing"] == "observed" for a in s["anchors"])
        s["standing"] = "observed" if s["n"] >= 2 else "provisional"
        for a in s["anchors"]:
            a["segment"] = s["id"]

    def place(sec, region, p0, p1):
        segs = [s for s in segments if s["section"] == sec and s["region"] == region]
        lo_p, hi_p = text_span(sec) if region == "text" else ANSWERS
        cover = [s for s in segs if s["dlo"] <= p1 and p0 <= s["dhi"]]
        if len(cover) >= 2 and len({(s["olo"], s["ohi"]) for s in cover}) > 1:
            # a draft folio shared by segments of different offsets: the printed page break
            # moved inside that folio, so the item's page is the range of both offsets
            lo = p0 + min(s["olo"] for s in cover)
            hi = p1 + max(s["ohi"] for s in cover)
            return f"{lo}-{hi}", "provisional", ("draft folio split between segments " +
                    " and ".join(s["id"] for s in cover) + "; exact page unknown")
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
        if b and a is b:
            lo, hi = p0 + b["olo"], p1 + b["ohi"]
            return f"{lo}-{hi}", "provisional", f"inside segment {b['id']} whose offset is {b['olo']:+d}..{b['ohi']:+d}; exact page unknown"
        offs = [x for s in (b, a) if s for x in (s["olo"], s["ohi"])]
        lo = p0 + min(offs) if offs else lo_p
        hi = p1 + max(offs) if offs else hi_p
        if b:
            lo = max(lo, b["phi"] if b["dhi"] <= p0 else b["plo"])
        else:
            lo = max(lo, lo_p)
        if a:
            hi = min(hi, a["plo"] if a["dlo"] >= p1 else a["phi"])
        else:
            hi = min(hi, hi_p)
        lo, hi = max(lo, lo_p), min(max(lo, hi), hi_p)
        hi = max(lo, hi)
        why = "between " + (b["id"] if b else "section start") + " and " + \
              (a["id"] if a else "section end") + "; exact page unknown"
        return (f"{lo}-{hi}" if hi != lo else str(lo)), "provisional", why

    hits = {}
    for a in anchors:
        if a["kind"] != "contents" and a.get("verdict") in ("in-span", "order-break", "divergence"):
            hits.setdefault(a["item"], []).append(a)

    items = []

    def add(sec, kind, draft_item, v4a_item, dpage, region, fascicle=("", ""), extent=None):
        d = SECTIONS[sec][0]
        p0, p1 = rng(dpage)
        pp, st, why = place(sec, region, p0, p1)
        if extent and extent[1] > p1:
            pe, _, _ = place(sec, region, extent[1], extent[1])
            if pe.split('-')[-1] != pp.split('-')[0]:
                pp = f"{pp.split('-')[0]}-{pe.split('-')[-1]}"
        hs = hits.get(v4a_item, [])
        if hs:
            pages = sorted({a["printed_page"] for a in hs})
            good = [a for a in hs if a["verdict"] == "in-span"]
            if not good:
                st = hs[0]["verdict"]
                why = f"errata name it on p.{pages[0]}, against predicted {pp}"
            else:
                # the naming row is itself the measurement: the item is on the page it names
                pred = [int(x) for x in re.findall(r"\d+", pp)]
                gp = sorted({a["printed_page"] for a in good})
                note = "" if pred[0] <= gp[0] <= pred[-1] else \
                    f"; the neighbouring segment alone would predict {pp} (a page break moved inside draft folio {p0})"
                pp = str(gp[0]) if len(gp) == 1 else f"{gp[0]}-{gp[-1]}"
                st = "observed"
                why = f"errata name it on p.{gp[0]} (segment {good[0].get('segment', '')}){note}"
            why += " (" + ", ".join(a["errata_row"] for a in hs) + ")"
        items.append(dict(draft=d, section=sec, kind=kind, draft_item=draft_item, v4a_item=v4a_item,
                          draft_page=dpage, region=region, printed_page=pp, standing=st,
                          basis=why, fascicle_item=fascicle[0], fascicle_page=fascicle[1]))

    for sec, (d, fw, _) in SECTIONS.items():
        u = units[sec]
        tb = bounds[sec]["text"]
        for s in u.get("subsections", []):
            if not s.get("page", "")[:1].isdigit() or rng(s["page"])[0] < tb[0] or rng(s["page"])[0] > tb[1]:
                continue
            add(sec, "subsection", s["title"], "", s["page"], "text")
        for grp, kind in (("algorithms", "algorithm"), ("theorems", "theorem"),
                          ("figures", "figure"), ("tables", "table")):
            for it in u.get(grp, []):
                if not it.get("page", "")[:1].isdigit():
                    continue
                region = "text" if rng(it["page"])[0] <= tb[1] else "answers"
                tag = it["id"].split(":")[-1]
                # figures: the printed number is not established (renumbered); no v4a id by number
                vid = "" if kind == "figure" else f"v4a:{sec}:{tag}"
                add(sec, kind, it["id"], vid, it["page"], region)
        for r in ex[sec]:
            n = r["n"]
            f = fasc.get(f"{sec}:{n}", ("", "", ""))
            dp = draft_page(r["page"], front[sec])
            if dp is not None:
                add(sec, "exercise", r["item"], f"v4a:{sec}:ex-{n}", str(dp), "text", (f[0], f[1]),
                    exspan[sec].get(int(n)))
            ap = draft_page(r.get("answer_page", ""), front[sec])
            if ap is not None:
                add(sec, "answer", r["item"].replace(":ex-", ":ans-"), f"v4a:{sec}:ans-{n}",
                    str(ap), "answers", (f[0].replace(":ex-", ":ans-") if f[0] else "", f[2]),
                    anspan[sec].get(int(n)))

    OUT.mkdir(parents=True, exist_ok=True)
    acols = ["errata_row", "row_standing", "printed_page", "item", "kind", "draft", "section",
             "region", "draft_lo", "draft_hi", "off_lo", "off_hi", "verdict", "segment", "basis"]
    with open(OUT / "anchors.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, acols, delimiter="\t", extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(anchors)
    scols = ["id", "draft", "section", "region", "dlo", "dhi", "plo", "phi", "olo", "ohi", "n",
             "n_errata", "n_observed_rows", "standing"]
    with open(OUT / "segments.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, scols, delimiter="\t", extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(segments)
    with open(OUT / "items.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, list(items[0].keys()), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(items)
    with open(OUT / "unanchored-rows.tsv", "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["errata_row", "page", "unit", "item", "reason"])
        for r, why in other:
            w.writerow([r["id"], r["page"], r["unit"], r["item"], why])
    print("anchors:", Counter(a.get("verdict") for a in anchors))
    for s in segments:
        print(" ", "\t".join(str(s[k]) for k in scols))
    print("items:", Counter((i["kind"], i["standing"]) for i in items))


if __name__ == "__main__":
    main()

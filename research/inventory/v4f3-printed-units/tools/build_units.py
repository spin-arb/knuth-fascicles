#!/usr/bin/env python3
"""Write inventory/units/v4f3/ (printed Fascicle 3) from data/item-alignment.tsv, data/page-zones.tsv
and the err4f3 rows. Adapted from research/inventory/v4f2-printed-units/tools/build_units.py.

Run after tools/align.py, from the repository root:
  python3 research/inventory/v4f3-printed-units/tools/build_units.py
Every printed page written here is draft folio + measured zone offset (provisional, or conjecture
in a zone whose offset is itself provisional) unless an err4f3 entry names the same item at that
page (observed); nothing is read from the printed book.
"""
import csv
import glob
import tomllib
from collections import Counter
from pathlib import Path

DATA = Path("research/inventory/v4f3-printed-units/data")
OUT = Path("inventory/units/v4f3")
REF = "research/inventory/v4f3-printed-units/data/item-alignment.tsv"
ZREF = "research/inventory/v4f3-printed-units/data/page-zones.tsv"
AREF = "research/inventory/v4f3-printed-units/data/errata-anchors.tsv"
ERR = "sources/registry.tsv:err4f3.textxt"
SECTIONS = {
    "7.2.1.3": ("pf3a", "Generating all combinations", "v4a:7.2.1.3"),
    "7.2.1.4": ("pf3b", "Generating all partitions", "v4a:7.2.1.4"),
    "7.2.1.5": ("pf3b", "Generating all set partitions", "v4a:7.2.1.5"),
}
EDITION = "v4f3 printed fascicle 2005 (err4f3 page keys; errata to 2010)"
SECTION_NOTES = {
    "7.2.1.3": (
        " The answers do not hold one offset: answers on draft folios 36-48 sit at +51 (18 exact anchors),"
        " answers 70 and 77 (folios 49-50) one page later at +52 (err4f3.textxt:130-132), answer 97 is"
        " consistent with either, and answer 107 (folio 57) is back at +51; pages for answers on folios"
        " 49-58 are therefore conjecture to within one page. Divergences kept in the anchors file: the head"
        " 'line 3 of exercise 34' on p.35 (err4f3.textxt:28) changes text that the draft has in exercise 104"
        " on folio 35, and 'step V4 in answer 9' on p.89 (:115) is in the draft's answer 12 on folio 38;"
        " page agrees with the draft in both, the item number does not. Exercise and answer 111"
        " (Erdos-Ko-Rado; :29, :135) are later-printing additions; the first printing follows the draft's 110."),
    "7.2.1.4": (
        " Divergence kept: err4f3.textxt:67 keys 'new rating for exercise 19' to p.54, while the draft has"
        " exercise 19 on folio 19 (p.55 by +36) and :66 and :68 put exercises 18 and 21 on p.55; not explained."
        " Answer 72 (Bulgarian solitaire, :173) is a later-printing insertion that renumbers the old 72 to 73"
        " (:174 'formerly 72', matched against draft answer 72 on p.124); the first printing follows the draft's 72."),
    "7.2.1.5": (
        " The illustration in exercise 28 (draft folios 44-45, captioned 'Fig. 35' a second time in the draft"
        " and missing from the pf3b record) is the figure err4f3.textxt:99-101 and :178 renumber to 56 (36 in"
        " first-printing numbering); it is located at pp.80-81 here as v4f3:7.2.1.5:fig-56."),
}


def q(s):
    return '"' + str(s).replace("\\", "\\\\").replace('"', '\\"') + '"'


def tsv(path):
    with open(path) as f:
        return list(csv.DictReader(f, delimiter="\t"))


def span_join(a, b):
    lo = a.split("-")[0]
    hi = b.split("-")[-1]
    return f"{lo}-{hi}"


def main():
    items = tsv(DATA / "item-alignment.tsv")
    zones = tsv(DATA / "page-zones.tsv")
    anchors = tsv(DATA / "errata-anchors.tsv")
    err = []
    for f in glob.glob("inventory/errata/err4f3.textxt/*.tsv"):
        err += tsv(f)
    per_unit = Counter(r["unit"] for r in err)
    OUT.mkdir(parents=True, exist_ok=True)

    for sec, (draft, title, inc) in SECTIONS.items():
        u = tomllib.load(open(f"inventory/units/{draft}/{sec}.toml", "rb"))
        mine = [i for i in items if i["section"] == sec]
        tz = [z for z in zones if z["zone"].startswith(f"{sec}:text")]
        az = [z for z in zones if z["zone"].startswith(f"{sec}:answers")]
        subs = [i for i in mine if i["kind"] == "subsection"]
        exs = [i for i in mine if i["kind"] == "exercise"]
        ans = {i["v4f3_item"].replace(":ans-", ":ex-"): i for i in mine if i["kind"] == "answer"}
        good = [a for a in anchors if a["item"].startswith(f"v4f3:{sec}:")
                and a["verdict"] in ("exact", "within-span")]
        named_ex = sorted({int(a["item"].split(":ex-")[1].split("(")[0]) for a in good if ":ex-" in a["item"]})
        named_ans = sorted({int(a["item"].split(":ans-")[1].split("(")[0]) for a in good if ":ans-" in a["item"]})
        text_pages = span_join(tz[0]["printed_pages"], tz[-1]["printed_pages"])
        ans_pages = span_join(az[0]["printed_pages"], az[-1]["printed_pages"])
        zdesc = "; ".join(f"{z['draft_pages']} {int(z['offset']):+d} ({z['offset_standing']})" for z in az)
        L = [f"id = {q('v4f3:' + sec)}", 'work = "v4f3"', f"section = {q(sec)}", f"title = {q(title)}",
             'parent = "v4f3"',
             f"pages = {q(text_pages)}  # text and exercises; draft {draft} folios {tz[0]['draft_pages']} {int(tz[0]['offset']):+d} ({tz[0]['offset_standing']} offset; {ZREF})"]
        first_ex = exs[0]["printed_page"].split("-")[0] if exs else "unknown"
        L.append(f"exercise_pages = {q(first_ex + '-' + text_pages.split('-')[1])}  # provisional")
        L.append(f"answer_pages = {q(ans_pages)}  # provisional; draft answer folios by zone: {zdesc}")
        L.append(f"editions = [{q(EDITION)}]")
        L.append(f"incorporated_into = {q(inc)}  # provisional; Fascicles 0-4 became Volume 4A (2011); err4f3 rows mark changes 'v4a 1st printing'")
        L.append(f"draft_predecessor = {q(draft + ':' + sec)}  # alignment: {REF}")
        L.append("subsections = [")
        for s in subs:
            L.append(f"  {{ title = {q(s['draft_item'])}, page = {q(s['printed_page'])}, level = 1, standing = {q(s['standing'])}, evidence = {q('draft ' + draft + ' p.' + s['draft_page'] + '; ' + s['evidence'])} }},")
        L.append("]")
        for grp, kind in (("algorithms", "algorithm"), ("theorems", "theorem")):
            L.append(f"{grp} = [")
            labels = {x["id"]: x for x in u.get(grp, [])}
            for i in mine:
                if i["kind"] != kind:
                    continue
                src = labels[i["draft_item"]]
                extra = ', region = "answers"' if src.get("region") == "answers" else ""
                if "steps" in src:
                    extra += f", steps = {q(src['steps'])}"
                L.append(f"  {{ id = {q(i['v4f3_item'])}, label = {q(src['label'])}, page = {q(i['printed_page'])}{extra}, standing = {q(i['standing'])}, evidence = {q('draft ' + i['draft_item'] + ' p.' + i['draft_page'] + '; ' + i['evidence'])} }},")
            L.append("]")
        L.append("programs = []")
        for grp, kind in (("figures", "figure"), ("tables", "table")):
            L.append(f"{grp} = [")
            for i in mine:
                if i["kind"] == kind:
                    note = ""
                    if kind == "figure":
                        n = int(i["v4f3_item"].split("-")[-1])
                        note = f", label = {q(f'Fig. {n - 20} in the first printing (provisional); Fig. {n} after err4f3.textxt:21')}"
                    L.append(f"  {{ id = {q(i['v4f3_item'])}{note}, page = {q(i['printed_page'])}, standing = {q(i['standing'])}, evidence = {q('draft ' + i['draft_item'] + ' p.' + i['draft_page'] + '; ' + i['evidence'])} }},")
            L.append("]")
        dcount = u["exercises"]["count"]
        note = (f"draft has {dcount}; err4f3 names exercises up to {max(named_ex) if named_ex else 'none'} and answers up to {max(named_ans) if named_ans else 'none'} "
                "at the page the draft numbering predicts (except the divergences in the notes), so the printed numbering agrees with the draft over that range; the printed total is not read")
        L.append(f"exercises = {{ count = \"unknown\", ranges = [{q('1-' + str(dcount))}], sidecar = {q(str(OUT / (sec + '.exercises.tsv')))}, note = {q(note)} }}  # ranges: draft numbering, provisional")
        L.append(f"defines = []  # concepts are recorded against the draft unit {draft}:{sec}; not restated here")
        L.append("uses = []")
        L.append("cross_refs = []")
        L.append('standing = "provisional"')
        L.append(f"evidence = [{q(ERR)}, {q('sources/registry.tsv:fasc' + draft[2:] + '.ps.gz')}, {q(ZREF)}, {q(AREF)}, {q(REF)}]")
        ex_a = sum(int(z["anchors_exact"]) for z in tz + az)
        div = sum(int(z["divergences"]) for z in tz + az)
        notes = (f"Printed v4f3 {title}: located through the {draft} draft ({u['editions'][0]}) with page offsets measured by err4f3 anchors "
                 f"(text {int(tz[0]['offset']):+d}; answers {zdesc}; {ex_a} exact anchors, {div} divergence(s)). "
                 f"{per_unit.get('v4f3:' + sec, 0)} err4f3 rows locate in this unit. Item lettering and pages are the draft's carried over by offset "
                 "unless an erratum names the item; the printed text was not read." + SECTION_NOTES[sec])
        L.append(f'notes = """{notes}"""')
        (OUT / f"{sec}.toml").write_text("\n".join(L) + "\n")

        cols = ["item", "n", "page", "answer_page", "draft_item", "standing", "evidence"]
        rows = []
        for e in exs:
            a = ans.get(e["v4f3_item"])
            st = e["standing"]
            if st != "divergence" and a and a["standing"] == "observed":
                st = "observed"
            ev = [f"draft {e['draft_item']} p.{e['draft_page']}", e["evidence"]]
            if st == "divergence":  # the erratum naming this number sits elsewhere; page stays the offset's
                st = "provisional"
                ev[1] = f"zone offset (observed zone); {e['evidence']} name this number at another page: divergence kept in {AREF}"
            if a:
                ev.append(f"answer ({a['standing']}): {a['evidence']}")
            rows.append([e["v4f3_item"], e["v4f3_item"].split("-")[-1], e["printed_page"],
                         a["printed_page"] if a else "unknown", e["draft_item"], st, "; ".join(ev)])
        with open(OUT / f"{sec}.exercises.tsv", "w", newline="") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n")
            w.writerow(cols)
            w.writerows(rows)

    simple = {
        "7": ("Chapter 7 opening page (page 0)", "0", "err4f3.textxt:9 keys lines 3-4 of page 0 and replaces them with a sentence naming where the chapter's opening sections are published; the pf3a draft has no page 0"),
        "preface": ("Preface and front matter", "ii-iv (only pages established)", "roman page keys ii (ISBN on the copyright page) and iv in err4f3 heads; the pf3a/pf3b drafts carry their own prefaces on PDF pp.3-4, not compared"),
        "index": ("Index and Glossary", "144- (start from the err4f3 head; end unknown)", "err4f3 head 4f3.144; the 7.2.1.5 answers end on draft folio 84 = p.143 by +59"),
    }
    for sec, (title, pages, ev) in simple.items():
        L = [f"id = {q('v4f3:' + sec)}", 'work = "v4f3"', f"section = {q(sec)}", f"title = {q(title)}",
             'parent = "v4f3"', f"pages = {q(pages)}", f"editions = [{q(EDITION)}]",
             'incorporated_into = "unknown"', "subsections = []", "algorithms = []", "programs = []",
             "theorems = []", "figures = []", "tables = []", "exercises = { count = 0, ranges = [] }",
             "defines = []", "uses = []", "cross_refs = []", 'standing = "provisional"',
             f"evidence = [{q(ERR)}]",
             f'notes = """{ev}. {per_unit.get("v4f3:" + sec, 0)} err4f3 rows locate here. Unit exists so errata rows can locate in it."""']
        (OUT / f"{sec}.toml").write_text("\n".join(L) + "\n")

    nex = sum(a["verdict"] == "exact" for a in anchors)
    nws = sum(a["verdict"] == "within-span" for a in anchors)
    ndv = sum(a["verdict"] == "divergence" for a in anchors)
    nnd = sum(a["verdict"] == "no-draft-item" for a in anchors)
    W = [
        'id = "v4f3"', 'work = "v4f3"',
        'title = "The Art of Computer Programming, Volume 4, Fascicle 3: Generating All Combinations and Partitions"',
        'edition_recorded = "printed fascicle (2005) located through err4f3.textxt page keys and the pf3a/pf3b drafts with measured page offsets; the printed text itself is not freely available and was not read"',
        'sections = ["v4f3:preface", "v4f3:7", "v4f3:7.2.1.3", "v4f3:7.2.1.4", "v4f3:7.2.1.5", "v4f3:index"]',
        'body_pages = "0-86 (page 0 chapter note; 7.2.1.3 1-35, 7.2.1.4 36-61, 7.2.1.5 61-86; provisional zones)"',
        'answers_pages = "87-143 (7.2.1.3 87-109, 7.2.1.4 110-124, 7.2.1.5 124-143; provisional zones)"',
        'index_pages = "144- (from the err4f3 head; end unknown)"',
        'errata_sources = ["sources/registry.tsv:err4f3.textxt"]',
        'incorporated_into = "v4a"  # provisional; Fascicles 0-4 became Volume 4A (2011)',
        'standing = "provisional"',
        f"evidence = [{q(ERR)}, {q(ZREF)}, {q(AREF)}]",
        f'notes = """Draft zones (pf3a +0 / +51, with a +52 stretch for answers on folios 49-50; pf3b +36 / +59 for both 7.2.1.4 and 7.2.1.5), shifted by their offsets, tile the printed body and answers. Of {len(anchors)} err4f3 rows naming an item, {nex} fall exactly on the predicted page, {nws} within the named item\'s span, {ndv} diverge (item number in the head differs from the draft: exercise 34 / 104, answer 9 / 12, exercise 19 on p.54 unexplained) and {nnd} name later-printing additions (exercise and answer 111). Offsets were first measured by fascicle-inventory--prefascicles-3a-3b; see research/inventory/v4f3-printed-units/README.md."""',
    ]
    (OUT / "_work.toml").write_text("\n".join(W) + "\n")


if __name__ == "__main__":
    main()

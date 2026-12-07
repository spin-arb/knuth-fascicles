#!/usr/bin/env python3
"""Write inventory/units/v4f4/ (printed Fascicle 4) from data/item-alignment.tsv, data/page-zones.tsv and the err4f4 rows.

Run after tools/align.py, from the repository root:
  python3 research/inventory/v4f4-printed-units/tools/build_units.py
Every printed page written here is draft folio + measured zone offset (standing provisional) unless
an err4f4 entry names the same item at that page (observed); nothing is read from the printed book.
"""
import csv
import glob
import tomllib
from collections import Counter
from pathlib import Path

DATA = Path("research/inventory/v4f4-printed-units/data")
OUT = Path("inventory/units/v4f4")
REF = "research/inventory/v4f4-printed-units/data/item-alignment.tsv"
ZREF = "research/inventory/v4f4-printed-units/data/page-zones.tsv"
ERR = "sources/registry.tsv:err4f4.textxt"
SECTIONS = {
    "7.2.1.6": ("pf4a", "Generating all trees", "v4f4", "v4a:7.2.1.6"),
    "7.2.1.7": ("pf4b", "History and further references", "v4f4", "v4a:7.2.1.7"),
}
EDITION = "v4f4 printed fascicle 2006 (err4f4 page keys; errata to 2010)"


def q(s):
    return '"' + str(s).replace("\\", "\\\\").replace('"', '\\"') + '"'


def tsv(path):
    with open(path) as f:
        return list(csv.DictReader(f, delimiter="\t"))


def main():
    items = tsv(DATA / "item-alignment.tsv")
    zones = {z["zone"]: z for z in tsv(DATA / "page-zones.tsv")}
    anchors = tsv(DATA / "errata-anchors.tsv")
    err = []
    for f in glob.glob("inventory/errata/err4f4.textxt/*.tsv"):
        err += tsv(f)
    per_unit = Counter(r["unit"] for r in err)
    OUT.mkdir(parents=True, exist_ok=True)

    for sec, (draft, title, parent, inc) in SECTIONS.items():
        u = tomllib.load(open(f"inventory/units/{draft}/{sec}.toml", "rb"))
        mine = [i for i in items if i["draft"] == draft]
        tz, az = zones[f"{sec}:text"], zones[f"{sec}:answers"]
        subs = [i for i in mine if i["kind"] == "subsection"]
        exs = [i for i in mine if i["kind"] == "exercise"]
        ans = {i["v4f4_item"].replace(":ans-", ":ex-"): i for i in mine if i["kind"] == "answer"}
        named_ex = sorted({int(a["item"].split(":ex-")[1].split("(")[0]) for a in anchors
                           if ":ex-" in a["item"] and a["item"].startswith(f"v4f4:{sec}:")
                           and a["verdict"] in ("exact", "within-span")})
        named_ans = sorted({int(a["item"].split(":ans-")[1].split("(")[0]) for a in anchors
                            if ":ans-" in a["item"] and a["item"].startswith(f"v4f4:{sec}:")
                           and a["verdict"] in ("exact", "within-span")})
        L = []
        L.append(f"id = {q('v4f4:' + sec)}")
        L.append('work = "v4f4"')
        L.append(f"section = {q(sec)}")
        L.append(f"title = {q(title)}")
        L.append(f"parent = {q(parent)}")
        if True:
            L.append(f"pages = {q(tz['printed_pages'])}  # text and exercises; draft {draft} folios {tz['draft_pages']} {int(tz['offset']):+d} ({tz['offset_standing']} offset; {ZREF})")
        first_ex = exs[0]["printed_page"].split("-")[0] if exs else "unknown"
        L.append(f"exercise_pages = {q(first_ex + '-' + tz['printed_pages'].split('-')[1])}  # provisional")
        L.append(f"answer_pages = {q(az['printed_pages'])}  # provisional; draft {draft} folios {az['draft_pages']} {int(az['offset']):+d} ({az['offset_standing']} offset)")
        L.append(f"editions = [{q(EDITION)}]")
        L.append(f"incorporated_into = {q(inc)}  # provisional; Fascicles 0-4 became Volume 4A (2011); err4f4 rows mark changes 'v4a 1st printing (file note)'""")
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
                extra = ""
                if src.get("region") == "answers":
                    extra = ', region = "answers"'
                if "steps" in src:
                    extra += f", steps = {q(src['steps'])}"
                L.append(f"  {{ id = {q(i['v4f4_item'])}, label = {q(src['label'])}, page = {q(i['printed_page'])}{extra}, standing = {q(i['standing'])}, evidence = {q('draft ' + i['draft_item'] + ' p.' + i['draft_page'] + '; ' + i['evidence'])} }},")
            L.append("]")
        L.append("programs = []")
        for grp, kind in (("figures", "figure"), ("tables", "table")):
            L.append(f"{grp} = [")
            for i in mine:
                if i["kind"] == kind:
                    L.append(f"  {{ id = {q(i['v4f4_item'])}, page = {q(i['printed_page'])}, standing = {q(i['standing'])}, evidence = {q('draft ' + i['draft_item'] + ' p.' + i['draft_page'] + '; ' + i['evidence'])} }},")
            L.append("]")
        dcount = u["exercises"]["count"]
        count = '"unknown"'
        if True:
            note = (f"draft has {dcount}; err4f4 names exercises up to {max(named_ex) if named_ex else 'none'} and answers up to {max(named_ans) if named_ans else 'none'}, "
                    "each matched at the page the draft numbering predicts, so the printed numbering agrees with the draft over that range; the printed total is not read")
        L.append(f"exercises = {{ count = {count}, ranges = [{q('1-' + str(dcount))}], sidecar = {q(str(OUT / (sec + '.exercises.tsv')))}, note = {q(note)} }}  # ranges: draft numbering, provisional")
        L.append("defines = []  # concepts are recorded against the draft unit " + draft + ":" + sec + "; not restated here")
        L.append("uses = []")
        L.append("cross_refs = []")
        L.append('standing = "provisional"')
        L.append(f"evidence = [{q(ERR)}, {q('sources/registry.tsv:fasc' + draft[2:] + '.ps.gz')}, {q(ZREF)}, {q(REF)}]")
        notes = (f"Printed v4f4 {title}: located through the {draft} draft ({u['editions'][0]}) with page offsets measured by err4f4 anchors "
                 f"(text {int(tz['offset']):+d}, answers {int(az['offset']):+d}; {tz['anchors_exact']}+{az['anchors_exact']} exact anchors, "
                 f"{int(tz['divergences']) + int(az['divergences'])} divergence). {per_unit.get('v4f4:' + sec, 0)} err4f4 rows locate in this unit. "
                 "Item lettering and pages are the draft's carried over by offset unless an erratum names the item; the printed text was not read.")
        if sec == "7.2.1.6":
            notes += (" Opening page: draft folio 0 + 2 = p.2 is provisional; the first item anchor is Algorithm P on p.5 (err4f4.textxt:9) and the first page-reading anchor p.6 (:10). Printed p.1 holds matter the draft lacks (err4f4.textxt:8 changes years on its line 4; see v4f4:7), so pp.0-1 precede the draft's folio 0 by conjecture."
                      " Figure numbers: err4f4.textxt:12 renumbers Fig. 36 (p.15) and every figure of the section by +21 in later printings; the first printing's Fig. 36 on p.15 matches the draft's Fig. 36 on folio 13 (observed), the others are the draft's numbers (provisional)."
                      " Exercise 121's first-printing rating [M32] (err4f4.textxt:27, raised to M34) equals the draft's."
                      " Answer 45 gains a continuation (Skarbek's Algorithm B*) at the foot of p.105 by err4f4.textxt:66, an amendment of 2007, not a first-printing locator.")
        if sec == "7.2.1.7":
            notes += (" Figure numbers: err4f4.textxt:32 renumbers Fig. 44 (p.57) and every figure of the section by +20 in later printings; the first printing's Fig. 44 matches the draft's on folio 9 (observed). The 23 err4f4 rows of this section were also aligned by page reading in research/inventory/pf4b-history/data/errata-align-4f4.tsv (22 exact, 1 page-only).")
        L.append(f'notes = """{notes}"""')
        (OUT / f"{sec}.toml").write_text("\n".join(L) + "\n")

        # exercise sidecar
        cols = ["item", "n", "page", "answer_page", "draft_item", "standing", "evidence"]
        rows = []
        for e in exs:
            a = ans.get(e["v4f4_item"])
            st = "observed" if e["standing"] == "observed" or (a and a["standing"] == "observed") else e["standing"]
            if a and a["standing"] == "divergence":
                st = "observed" if e["standing"] == "observed" else "provisional"
            ev = [f"draft {e['draft_item']} p.{e['draft_page']}", e["evidence"]]
            if a:
                ev.append(f"answer: {a['evidence']}")
            rows.append([e["v4f4_item"], e["v4f4_item"].split("-")[-1], e["printed_page"],
                         a["printed_page"] if a else "unknown", e["draft_item"], st, "; ".join(ev)])
        with open(OUT / f"{sec}.exercises.tsv", "w", newline="") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n")
            w.writerow(cols)
            w.writerows(rows)

    simple = {
        "7": ("Chapter 7 note (page 1)", "1 (page 0 unknown)", "v4f4", "err4f4.textxt:8 keys line 4 of page 1 and changes italic years '2006 and 2007' to '2008 and 2009' on 08.10.11, the same day err4f2.textxt:9 replaced lines 3-4 of v4f2's page-0 chapter note (where the opening sections of Chapter 7 are published) with the years 2008 and 2009; err4f3 makes the same change at its page 0. That page 1 of v4f4 carries the same chapter note is conjecture by this parallel; the err4f4 inventory files the row under v4f4:7.2.1.6, which this alignment does not support (the 7.2.1.6 draft text begins at printed p.2 by the +2 offset)"),
        "preface": ("Preface", "iv-v (only pages established)", "v4f4", "roman page keys iv and v in err4f4 heads (3 entries); the draft pf4a preface spans PDF pages 3-5 (iii-v)"),
        "index": ("Index and Glossary", "112- (start from the err4f4 head 'and following'; end unknown)", "v4f4", "err4f4.textxt head 4f4.112 and following; the last 7.2.1.7 answer page is draft folio 33 + 78 = 111"),
    }
    for sec, (title, pages, parent, ev) in simple.items():
        L = [f"id = {q('v4f4:' + sec)}", 'work = "v4f4"', f"section = {q(sec)}", f"title = {q(title)}",
             f"parent = {q(parent)}", f"pages = {q(pages)}", f"editions = [{q(EDITION)}]",
             'incorporated_into = "unknown"', "subsections = []", "algorithms = []", "programs = []",
             "theorems = []", "figures = []", "tables = []", "exercises = { count = 0, ranges = [] }",
             "defines = []", "uses = []", "cross_refs = []", 'standing = "provisional"',
             f"evidence = [{q(ERR)}" + "]",
             f'notes = """{ev}. {per_unit.get("v4f4:" + sec, 0)} err4f4 rows locate here. Unit exists so errata rows can locate in it."""']
        (OUT / f"{sec}.toml").write_text("\n".join(L) + "\n")

    W = [
        'id = "v4f4"', 'work = "v4f4"',
        'title = "The Art of Computer Programming, Volume 4, Fascicle 4: Generating All Trees; History of Combinatorial Generation"',
        'edition_recorded = "printed fascicle (2006) located through err4f4.textxt page keys and the pf4a/pf4b drafts with measured page offsets; the printed text itself is not freely available and was not read"',
        'sections = ["v4f4:preface", "v4f4:7", "v4f4:7.2.1.6", "v4f4:7.2.1.7", "v4f4:index"]',
        'body_pages = "0-75 (p.1 chapter note by conjecture, p.0 unknown; 7.2.1.6 2-47, 7.2.1.7 48-75; provisional zones)"',
        'answers_pages = "76-111 (7.2.1.6 76-105, 7.2.1.7 106-111; provisional zones)"',
        'index_pages = "112- (from the err4f4 head; end unknown)"',
        'errata_sources = ["sources/registry.tsv:err4f4.textxt"]',
        'incorporated_into = "v4a"  # provisional; Fascicles 0-4 became Volume 4A (2011)',
        'standing = "provisional"',
        f"evidence = [{q(ERR)}, {q(ZREF)}]",
        'notes = """Four draft zones (pf4a +2/+30, pf4b +48/+78), shifted by their offsets, tile the printed body and answers without gap or overlap from p.2 to p.111; 38 item anchors fall exactly on the predicted page and 5 within the named item\'s span, none outside; one further row (err4f4.textxt:66) is a later continuation of answer 45 (research/inventory/v4f4-printed-units/data/errata-anchors.tsv). 11 page-and-line rows of 7.2.1.6 were page-read in the rendered draft, all on the predicted folio (data/page-readings.tsv); the 7.2.1.7 rows were page-read by fascicle-inventory--pf4b-history."""',
    ]
    (OUT / "_work.toml").write_text("\n".join(W) + "\n")


if __name__ == "__main__":
    main()

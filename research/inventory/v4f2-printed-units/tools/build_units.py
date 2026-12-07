#!/usr/bin/env python3
"""Write inventory/units/v4f2/ (printed Fascicle 2) from data/item-alignment.tsv, data/page-zones.tsv and the err4f2 rows.

Run after tools/align.py, from the repository root:
  python3 research/inventory/v4f2-printed-units/tools/build_units.py
Every printed page written here is draft folio + measured zone offset (standing provisional) unless
an err4f2 entry names the same item at that page (observed); nothing is read from the printed book.
"""
import csv
import glob
import tomllib
from collections import Counter
from pathlib import Path

DATA = Path("research/inventory/v4f2-printed-units/data")
OUT = Path("inventory/units/v4f2")
REF = "research/inventory/v4f2-printed-units/data/item-alignment.tsv"
ZREF = "research/inventory/v4f2-printed-units/data/page-zones.tsv"
ERR = "sources/registry.tsv:err4f2.textxt"
SECTIONS = {
    "7.2.1.1": ("pf2a", "Generating all n-tuples", "v4f2:7.2.1", "v4a:7.2.1.1"),
    "7.2.1.2": ("pf2b", "Generating all permutations", "v4f2:7.2.1", "v4a:7.2.1.2"),
}
EDITION = "v4f2 printed fascicle 2005 (err4f2 page keys; errata to 2010)"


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
    for f in glob.glob("inventory/errata/err4f2.textxt/*.tsv"):
        err += tsv(f)
    per_unit = Counter(r["unit"] for r in err)
    OUT.mkdir(parents=True, exist_ok=True)

    for sec, (draft, title, parent, inc) in SECTIONS.items():
        u = tomllib.load(open(f"inventory/units/{draft}/{sec}.toml", "rb"))
        mine = [i for i in items if i["draft"] == draft]
        tz, az = zones[f"{sec}:text"], zones[f"{sec}:answers"]
        subs = [i for i in mine if i["kind"] == "subsection"]
        exs = [i for i in mine if i["kind"] == "exercise"]
        ans = {i["v4f2_item"].replace(":ans-", ":ex-"): i for i in mine if i["kind"] == "answer"}
        named_ex = sorted({int(a["item"].split(":ex-")[1].split("(")[0]) for a in anchors
                           if ":ex-" in a["item"] and a["item"].startswith(f"v4f2:{sec}:")
                           and a["verdict"] in ("exact", "within-span")})
        named_ans = sorted({int(a["item"].split(":ans-")[1].split("(")[0]) for a in anchors
                            if ":ans-" in a["item"] and a["item"].startswith(f"v4f2:{sec}:")
                           and a["verdict"] in ("exact", "within-span")})
        L = []
        L.append(f"id = {q('v4f2:' + sec)}")
        L.append('work = "v4f2"')
        L.append(f"section = {q(sec)}")
        L.append(f"title = {q(title)}")
        L.append(f"parent = {q(parent)}")
        if True:
            L.append(f"pages = {q(tz['printed_pages'])}  # text and exercises; draft {draft} folios {tz['draft_pages']} {int(tz['offset']):+d} ({tz['offset_standing']} offset; {ZREF})")
        first_ex = exs[0]["printed_page"].split("-")[0] if exs else "unknown"
        L.append(f"exercise_pages = {q(first_ex + '-' + tz['printed_pages'].split('-')[1])}  # provisional")
        if sec == "7.2.1.2":
            L.append(f"answer_pages = \"{az['printed_pages'].split('-')[0]}-121\"  # provisional; draft answers end on folio 57 (+63 = 120); err4f2.textxt:157 places the renumbered answer 113 on pp.120 and 121")
        else:
            L.append(f"answer_pages = {q(az['printed_pages'])}  # provisional")
        L.append(f"editions = [{q(EDITION)}]")
        L.append(f"incorporated_into = {q(inc)}  # provisional; Fascicles 0-4 became Volume 4A (2011); err4f2 rows mark changes 'Volume 4A only'""")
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
                L.append(f"  {{ id = {q(i['v4f2_item'])}, label = {q(src['label'])}, page = {q(i['printed_page'])}{extra}, standing = {q(i['standing'])}, evidence = {q('draft ' + i['draft_item'] + ' p.' + i['draft_page'] + '; ' + i['evidence'])} }},")
            L.append("]")
        L.append("programs = []")
        for grp, kind in (("figures", "figure"), ("tables", "table")):
            L.append(f"{grp} = [")
            for i in mine:
                if i["kind"] == kind:
                    L.append(f"  {{ id = {q(i['v4f2_item'])}, page = {q(i['printed_page'])}, standing = {q(i['standing'])}, evidence = {q('draft ' + i['draft_item'] + ' p.' + i['draft_page'] + '; ' + i['evidence'])} }},")
            L.append("]")
        dcount = u["exercises"]["count"]
        count = '"unknown"'
        if False:
            pass
        else:
            note = (f"draft has {dcount}; err4f2 names exercises up to {max(named_ex) if named_ex else 'none'} and answers up to {max(named_ans) if named_ans else 'none'}, "
                    "each matched at the page the draft numbering predicts, so the printed numbering agrees with the draft over that range; the printed total is not read")
        L.append(f"exercises = {{ count = {count}, ranges = [{q('1-' + str(dcount))}], sidecar = {q(str(OUT / (sec + '.exercises.tsv')))}, note = {q(note)} }}  # ranges: draft numbering, provisional")
        L.append("defines = []  # concepts are recorded against the draft unit " + draft + ":" + sec + "; not restated here")
        L.append("uses = []")
        L.append("cross_refs = []")
        L.append('standing = "provisional"')
        L.append(f"evidence = [{q(ERR)}, {q('sources/registry.tsv:fasc' + draft[2:] + '.ps.gz')}, {q(ZREF)}, {q(REF)}]")
        notes = (f"Printed v4f2 {title}: located through the {draft} draft ({u['editions'][0]}) with page offsets measured by err4f2 anchors "
                 f"(text {int(tz['offset']):+d}, answers {int(az['offset']):+d}; {tz['anchors_exact']}+{az['anchors_exact']} exact anchors, "
                 f"{int(tz['divergences']) + int(az['divergences'])} divergence). {per_unit.get('v4f2:' + sec, 0)} err4f2 rows locate in this unit. "
                 "Item lettering and pages are the draft's carried over by offset unless an erratum names the item; the printed text was not read.")
        if sec == "7.2.1.1":
            notes += " Draft folio 39 is a ten-line page (exercises 110-112) and printed p.39 also opens 7.2.1.2 (err4f2.textxt:44 moves its opening quotations from p.39 to p.40; :45 keys step L4 to 'p.39 or 40'), so the printed end of 7.2.1.1 is p.38 or the top of p.39: conjecture, not established."
        if sec == "7.2.1.2":
            notes += " The first printing had a 113th exercise and answer only through later errata: err4f2.textxt:67 replaces exercise 112 and makes the old 112 into 113; draft numbering holds for 1-112."
        L.append(f'notes = """{notes}"""')
        (OUT / f"{sec}.toml").write_text("\n".join(L) + "\n")

        # exercise sidecar
        cols = ["item", "n", "page", "answer_page", "draft_item", "standing", "evidence"]
        rows = []
        for e in exs:
            a = ans.get(e["v4f2_item"])
            st = "observed" if e["standing"] == "observed" or (a and a["standing"] == "observed") else e["standing"]
            if a and a["standing"] == "divergence":
                st = "observed" if e["standing"] == "observed" else "provisional"
            ev = [f"draft {e['draft_item']} p.{e['draft_page']}", e["evidence"]]
            if a:
                ev.append(f"answer: {a['evidence']}")
            rows.append([e["v4f2_item"], e["v4f2_item"].split("-")[-1], e["printed_page"],
                         a["printed_page"] if a else "unknown", e["draft_item"], st, "; ".join(ev)])
        with open(OUT / f"{sec}.exercises.tsv", "w", newline="") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n")
            w.writerow(cols)
            w.writerows(rows)

    simple = {
        "7": ("Chapter 7 opening page (page 0)", "0", "v4f2", "err4f2.textxt:9 keys lines 3-4 of page 0 and replaces them with a note on where the chapter's opening sections are published"),
        "7.2": ("Generating all possibilities", "1", "v4f2:7", "pf2a:7.2 heads draft folio 1; offset 0 observed for the 7.2.1.1 zone; no erratum names this unit"),
        "7.2.1": ("Generating basic combinatorial patterns", "1", "v4f2:7.2", "pf2a:7.2.1 heads draft folio 1; offset 0 observed for the 7.2.1.1 zone; no erratum names this unit"),
        "preface": ("Preface", "iii-iv (only pages established)", "v4f2", "roman page keys iii and iv in err4f2 heads (4 entries)"),
        "index": ("Index and Glossary", "122- (start from the err4f2 head 'and following'; end unknown)", "v4f2", "err4f2.textxt head 4f2.122 and following"),
    }
    for sec, (title, pages, parent, ev) in simple.items():
        L = [f"id = {q('v4f2:' + sec)}", 'work = "v4f2"', f"section = {q(sec)}", f"title = {q(title)}",
             f"parent = {q(parent)}", f"pages = {q(pages)}", f"editions = [{q(EDITION)}]",
             'incorporated_into = "unknown"', "subsections = []", "algorithms = []", "programs = []",
             "theorems = []", "figures = []", "tables = []", "exercises = { count = 0, ranges = [] }",
             "defines = []", "uses = []", "cross_refs = []", 'standing = "provisional"',
             f"evidence = [{q(ERR)}" + (", " + q("sources/registry.tsv:fasc2a.ps.gz") if sec in ("7.2", "7.2.1") else "") + "]",
             f'notes = """{ev}. {per_unit.get("v4f2:" + sec, 0)} err4f2 rows locate here. Unit exists so errata rows can locate in it."""']
        (OUT / f"{sec}.toml").write_text("\n".join(L) + "\n")

    W = [
        'id = "v4f2"', 'work = "v4f2"',
        'title = "The Art of Computer Programming, Volume 4, Fascicle 2: Generating All Tuples and Permutations"',
        'edition_recorded = "printed fascicle (2005) located through err4f2.textxt page keys and the pf2a/pf2b drafts with measured page offsets; the printed text itself is not freely available and was not read"',
        'sections = ["v4f2:preface", "v4f2:7", "v4f2:7.2", "v4f2:7.2.1", "v4f2:7.2.1.1", "v4f2:7.2.1.2", "v4f2:index"]',
        'body_pages = "0-75 (page 0 chapter note; 7.2.1.1 1-38/39, 7.2.1.2 39-75; provisional zones)"',
        'answers_pages = "76-121 (7.2.1.1 76-100, 7.2.1.2 101-121; provisional zones)"',
        'index_pages = "122- (from the err4f2 head; end unknown)"',
        'errata_sources = ["sources/registry.tsv:err4f2.textxt"]',
        'incorporated_into = "v4a"  # provisional; Fascicles 0-4 became Volume 4A (2011)',
        'standing = "provisional"',
        f"evidence = [{q(ERR)}, {q(ZREF)}]",
        'notes = """Four draft zones (pf2a +0/+36, pf2b +38/+63), shifted by their offsets, tile the printed body and answers; 114 errata anchors fall exactly on the predicted page and 13 within the named item\'s span, none outside (research/inventory/v4f2-printed-units/data/errata-anchors.tsv). Offsets were first measured by fascicle-inventory--prefascicles-2a-2b."""',
    ]
    (OUT / "_work.toml").write_text("\n".join(W) + "\n")


if __name__ == "__main__":
    main()

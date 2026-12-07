#!/usr/bin/env python3
"""Write inventory/units/v4f5/ from data/item-alignment.tsv, data/page-zones.tsv and the err4f5 rows.

Run after tools/align.py, from the repository root:
  python3 research/inventory/v4f5-printed-units/tools/build_units.py
Every printed page written here is draft folio + measured zone offset (standing provisional) unless
an err4f5 entry names the same item at that page (observed); nothing is read from the printed book.
"""
import csv
import glob
import tomllib
from collections import Counter
from pathlib import Path

DATA = Path("research/inventory/v4f5-printed-units/data")
OUT = Path("inventory/units/v4f5")
REF = "research/inventory/v4f5-printed-units/data/item-alignment.tsv"
ZREF = "research/inventory/v4f5-printed-units/data/page-zones.tsv"
ERR = "sources/registry.tsv:err4f5.textxt"
SECTIONS = {
    "mpr": ("pf5a", "Mathematical Preliminaries Redux", "v4f5", "v4b:mpr"),
    "7.2.2": ("pf5b", "Backtrack programming", "v4f5", "v4b:7.2.2"),
    "7.2.2.1": ("pf5c", "Dancing links", "v4f5:7.2.2", "v4b:7.2.2.1"),
}
EDITION = "v4f5 printed fascicle 2019 (err4f5 page keys; errata closed 2022)"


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
    for f in glob.glob("inventory/errata/err4f5.textxt/*.tsv"):
        err += tsv(f)
    per_unit = Counter(r["unit"] for r in err)
    OUT.mkdir(parents=True, exist_ok=True)

    for sec, (draft, title, parent, inc) in SECTIONS.items():
        u = tomllib.load(open(f"inventory/units/{draft}/{sec}.toml", "rb"))
        mine = [i for i in items if i["draft"] == draft]
        tz, az = zones[f"{sec}:text"], zones[f"{sec}:answers"]
        subs = [i for i in mine if i["kind"] == "subsection"]
        exs = [i for i in mine if i["kind"] == "exercise"]
        ans = {i["v4f5_item"].replace(":ans-", ":ex-"): i for i in mine if i["kind"] == "answer"}
        named_ex = sorted({int(a["item"].split(":ex-")[1].split("(")[0]) for a in anchors
                           if ":ex-" in a["item"] and a["item"].startswith(f"v4f5:{sec}:")})
        named_ans = sorted({int(a["item"].split(":ans-")[1].split("(")[0]) for a in anchors
                            if ":ans-" in a["item"] and a["item"].startswith(f"v4f5:{sec}:")})
        L = []
        L.append(f"id = {q('v4f5:' + sec)}")
        L.append('work = "v4f5"')
        L.append(f"section = {q(sec)}")
        L.append(f"title = {q(title)}")
        L.append(f"parent = {q(parent)}")
        if sec == "mpr":
            L.append('pages = "1-27"  # 1-26 = pf5a folios (offset 0, observed); p.27 holds print-only MPR material (see notes)')
        else:
            L.append(f"pages = {q(tz['printed_pages'])}  # text and exercises; draft {draft} folios {tz['draft_pages']} {int(tz['offset']):+d} ({tz['offset_standing']} offset; {ZREF})")
        first_ex = exs[0]["printed_page"].split("-")[0] if exs else "unknown"
        L.append(f"exercise_pages = {q(first_ex + '-' + (tz['printed_pages'].split('-')[1] if sec != 'mpr' else '27'))}  # provisional")
        if sec == "7.2.2.1":
            L.append(f"answer_pages = {q(az['printed_pages'])}  # provisional; p.360 also carries answer material added after printing (err4f5.textxt:214)")
        elif sec == "mpr":
            L.append(f"answer_pages = {q(az['printed_pages'])}  # provisional; answers 132-133 fit on p.205 (err4f5 row 96); p.384 Breaking News answers added after printing")
        else:
            L.append(f"answer_pages = {q(az['printed_pages'])}  # provisional")
        L.append(f"editions = [{q(EDITION)}]")
        L.append(f"incorporated_into = {q(inc)}  # provisional; Fascicle 5 was folded into Volume 4B (2022); replacement figures in err4f5 already carry v4b names")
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
                L.append(f"  {{ id = {q(i['v4f5_item'])}, label = {q(src['label'])}, page = {q(i['printed_page'])}{extra}, standing = {q(i['standing'])}, evidence = {q('draft ' + i['draft_item'] + ' p.' + i['draft_page'] + '; ' + i['evidence'])} }},")
            L.append("]")
        L.append("programs = []")
        for grp, kind in (("figures", "figure"), ("tables", "table")):
            L.append(f"{grp} = [")
            for i in mine:
                if i["kind"] == kind:
                    L.append(f"  {{ id = {q(i['v4f5_item'])}, page = {q(i['printed_page'])}, standing = {q(i['standing'])}, evidence = {q('draft ' + i['draft_item'] + ' p.' + i['draft_page'] + '; ' + i['evidence'])} }},")
            L.append("]")
        dcount = u["exercises"]["count"]
        if sec == "mpr":
            count = '"unknown"'
            note = (f"draft has {dcount}; print has an answer 133 on p.205 (err4f5.textxt:96) and the errata add exercises 135 and 136 as new on p.27 "
                    "(err4f5.textxt:17-18), so the first printing had 133 or 134; exercises 132-134 are not in the draft and their content is unknown")
        else:
            count = '"unknown"'
            note = (f"draft has {dcount}; err4f5 names exercises up to {max(named_ex) if named_ex else 'none'} and answers up to {max(named_ans) if named_ans else 'none'}, "
                    "every one at the page the draft numbering predicts, so the printed numbering agrees with the draft over that range; the printed total is not read")
        L.append(f"exercises = {{ count = {count}, ranges = [{q('1-' + str(dcount))}], sidecar = {q(str(OUT / (sec + '.exercises.tsv')))}, note = {q(note)} }}  # ranges: draft numbering, provisional")
        L.append("defines = []  # concepts are recorded against the draft unit " + draft + ":" + sec + "; not restated here")
        L.append("uses = []")
        L.append("cross_refs = []")
        L.append('standing = "provisional"')
        L.append(f"evidence = [{q(ERR)}, {q('sources/registry.tsv:fasc' + draft[2:] + '.ps.gz')}, {q(ZREF)}, {q(REF)}]")
        notes = (f"Printed v4f5 {title}: located through the {draft} alpha-test draft (11 Sep 2019) with page offsets measured by err4f5 anchors "
                 f"(text {int(tz['offset']):+d}, answers {int(az['offset']):+d}; {tz['anchors_exact']}+{az['anchors_exact']} exact anchors, "
                 f"{int(tz['divergences']) + int(az['divergences'])} divergence). {per_unit.get('v4f5:' + sec, 0)} err4f5 rows locate in this unit. "
                 "Item lettering and pages are the draft's carried over by offset unless an erratum names the item; the printed text was not read.")
        if sec == "7.2.2":
            notes += " pf5b folio 1 is an MPR stub page; 7.2.2 opens on the left-hand page 28 as the draft says it will."
        if sec == "7.2.2.1":
            notes += " Printed p.62 (between 7.2.2's last exercise page 61 and the 7.2.2.1 opening on p.63) is not established."
        L.append(f'notes = """{notes}"""')
        (OUT / f"{sec}.toml").write_text("\n".join(L) + "\n")

        # exercise sidecar
        cols = ["item", "n", "page", "answer_page", "draft_item", "standing", "evidence"]
        rows = []
        for e in exs:
            a = ans.get(e["v4f5_item"])
            st = "observed" if e["standing"] == "observed" or (a and a["standing"] == "observed") else e["standing"]
            if a and a["standing"] == "divergence":
                st = "observed" if e["standing"] == "observed" else "provisional"
            ev = [f"draft {e['draft_item']} p.{e['draft_page']}", e["evidence"]]
            if a:
                ev.append(f"answer: {a['evidence']}")
            rows.append([e["v4f5_item"], e["v4f5_item"].split("-")[-1], e["printed_page"],
                         a["printed_page"] if a else "unknown", e["draft_item"], st, "; ".join(ev)])
        if sec == "mpr":
            rows.append(["v4f5:mpr:ex-133", "133", "unknown", "205", "none", "observed",
                         "err4f5.textxt:96 head names line 4 of answer 133 on p.205; no draft counterpart (pf5a has 131 exercises)"])
        with open(OUT / f"{sec}.exercises.tsv", "w", newline="") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n")
            w.writerow(cols)
            w.writerows(rows)

    simple = {
        "front-matter": ("Front matter (title, copyright and contents pages)", "ii-viii (span provisional)", "roman page keys ii and viii in err4f5 heads (2 entries)"),
        "preface": ("Preface", "iv (only page established)", "roman page key iv in an err4f5 head (1 entry); the printed span is not otherwise established"),
        "index": ("Index and Glossary", "361-383 (start observed from the err4f5 head 'and following'; end provisional: p.384 holds a section added after the index in a later printing)", "err4f5.textxt:215 head 4f5.361 and following; err4f5.textxt:216 places a new section on p.384 after the index"),
    }
    for sec, (title, pages, ev) in simple.items():
        L = [f"id = {q('v4f5:' + sec)}", 'work = "v4f5"', f"section = {q(sec)}", f"title = {q(title)}",
             'parent = "v4f5"', f"pages = {q(pages)}", f"editions = [{q(EDITION)}]",
             'incorporated_into = "unknown"', "subsections = []", "algorithms = []", "programs = []",
             "theorems = []", "figures = []", "tables = []", "exercises = { count = 0, ranges = [] }",
             "defines = []", "uses = []", "cross_refs = []", 'standing = "provisional"',
             f"evidence = [{q(ERR)}]",
             f'notes = """{ev}. {per_unit.get("v4f5:" + sec, 0)} err4f5 rows locate here. Unit exists so errata rows can locate in it."""']
        (OUT / f"{sec}.toml").write_text("\n".join(L) + "\n")

    W = [
        'id = "v4f5"', 'work = "v4f5"',
        'title = "The Art of Computer Programming, Volume 4, Fascicle 5: Mathematical Preliminaries Redux; Introduction to Backtracking; Dancing Links"',
        'edition_recorded = "printed fascicle (2019) located through err4f5.textxt page keys and the pf5a/pf5b/pf5c alpha-test drafts with measured page offsets; the printed text itself is not freely available and was not read"',
        'sections = ["v4f5:front-matter", "v4f5:preface", "v4f5:mpr", "v4f5:7.2.2", "v4f5:7.2.2.1", "v4f5:index"]',
        'body_pages = "1-181 (MPR 1-27, 7.2.2 28-61, p.62 unknown, 7.2.2.1 63-181; provisional zones)"',
        'answers_pages = "182-359 (MPR 182-205, 7.2.2 206-223, 7.2.2.1 224-359; provisional zones; p.360 carries a later-added answer)"',
        'index_pages = "361-383 (start from the err4f5 head; end provisional)"',
        'errata_sources = ["sources/registry.tsv:err4f5.textxt", "sources/registry.tsv:err4f5.ps.gz"]',
        'incorporated_into = "v4b"  # provisional; Fascicles 5 and 6 became Volume 4B (2022)',
        'standing = "provisional"',
        f"evidence = [{q(ERR)}, {q(ZREF)}]",
        'notes = """The six draft zones, shifted by their measured offsets, tile the printed body and answers with no overlap; 135 errata anchors fall exactly on the predicted page, 17 within the named item\'s span, 1 outside it (research/inventory/v4f5-printed-units/data/errata-anchors.tsv)."""',
    ]
    (OUT / "_work.toml").write_text("\n".join(W) + "\n")


if __name__ == "__main__":
    main()

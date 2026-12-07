#!/usr/bin/env python3
"""Write inventory/units/v4b/ from data/items.tsv, data/segments.tsv and the err4b rows.

Run after tools/align.py, from the repository root:
  python3 research/inventory/v4b-printed-units/tools/build_units.py
Every printed page written here is a draft folio carried by a measured segment offset (provisional),
a bracketed range (provisional, exact page unknown), or the page an err4b row names for the item
(observed). Nothing is read from Volume 4B itself.
"""
import csv
import glob
import tomllib
from collections import Counter
from pathlib import Path

DATA = Path("research/inventory/v4b-printed-units/data")
OUT = Path("inventory/units/v4b")
IREF = "research/inventory/v4b-printed-units/data/items.tsv"
SREF = "research/inventory/v4b-printed-units/data/segments.tsv"
CREF = "research/errata/err4b-resolution/data/sections.tsv"
ERR = "sources/registry.tsv:err4b.textxt"
PUB = "research/errata/err4b-resolution/data/sources.tsv:informit-v4b-9780201038064.html"
EDITION = "Volume 4B first edition (2022), as corrected through err4b.textxt (last change 2026); page keys from err4b heads and the publisher's contents"
# section -> draft, title, parent, fascicle unit, printed span note, text span, answer span
SECTIONS = {
    "mpr": ("pf5a", "Mathematical Preliminaries Redux", "v4b", "v4f5:mpr",
            "1-29", "1-26 = pf5a folios 1-26 +0 (observed segment); 27-29 print-only (exercises beyond pf5a's 131; see notes)",
            "370-397", "contents 'Answers 370'; MPR answers 1-144 named on 370-397 (err4b rows); draft answer folios 27-50 carried +343 (observed for 27-35) with one anchor at +344 (answer 100, draft 41)"),
    "7.2.2": ("pf5b", "Backtrack programming", "v4b", "v4f5:7.2.2",
              "30-64", "30-63 = pf5b folios 2-35 +28 (observed segment, 7 err4b anchors and the contents start); p.64 not established",
              "398-415", "398-411 observed (err4b answers 10-69); 412-415 = pf5b answer folios 50-53 +362, provisional"),
    "7.2.2.1": ("pf5c", "Dancing links", "v4b:7.2.2", "v4f5:7.2.2.1",
                "65-184", "65-183 = pf5c folios 1-119 +64 (observed segment, 28 err4b anchors and the contents start); p.184 not established",
                "416-548", "419-548 observed (err4b answers 20-449); 416-418 = pf5c answer folios 120-122 +296, provisional"),
    "7.2.2.2": ("pf6a", "Satisfiability", "v4b:7.2.2", "v4f6:7.2.2.2",
                "185-369", "185-368 = pf6a folios 1-184 +184 (observed segment, 11 err4b anchors and the contents start); p.369 not established",
                "549-655", "549-653 observed (err4b answers 5-521); 654-655 = pf6a answer folios 290-291 +364, provisional; Appendix A begins 656 (contents)"),
}


def q(s):
    return '"' + str(s).replace("\\", "\\\\").replace('"', '\\"') + '"'


def tsv(path):
    with open(path) as f:
        return list(csv.DictReader(f, delimiter="\t"))


def ev(i):
    what = (f"{i['draft']} subsection '{i['draft_item']}'" if i["kind"] == "subsection" else i["draft_item"])
    return f"draft {what} folio {i['draft_page']}; {i['basis']}; {IREF}"


def short(i):
    """terse sidecar evidence (the site's search index caps a page's text): how the page was set."""
    b = i["basis"]
    if i["standing"] == "observed":
        return "named: " + b[b.rfind("(") + 1:-1] + f" (draft folio {i['draft_page']})"
    if b.startswith("inside segment") and "whose offset" not in b:
        seg, off = b.split()[2], b.split("(offset ")[1].split(",")[0]
        return f"folio {i['draft_page']} {off} ({seg})"
    if b.startswith("between"):
        return f"folio {i['draft_page']}, {b.split(';')[0]}, bracketed"
    return f"folio {i['draft_page']}; {b}"


def main():
    items = tsv(DATA / "items.tsv")
    segs = tsv(DATA / "segments.tsv")
    err = []
    for f in glob.glob("inventory/errata/err4b.textxt/*.tsv"):
        err += tsv(f)
    per_unit = Counter(r["unit"] for r in err)
    OUT.mkdir(parents=True, exist_ok=True)

    for sec, (draft, title, parent, fasc, pages, pnote, apages, anote) in SECTIONS.items():
        u = tomllib.load(open(f"inventory/units/{draft}/{sec}.toml", "rb"))
        mine = [i for i in items if i["draft"] == draft]
        ms = [s for s in segs if s["section"] == sec]
        exs = [i for i in mine if i["kind"] == "exercise"]
        ans = {i["v4b_item"].replace(":ans-", ":ex-"): i for i in mine if i["kind"] == "answer"}
        L = [f"id = {q('v4b:' + sec)}", 'work = "v4b"', f"section = {q(sec)}", f"title = {q(title)}",
             f"parent = {q(parent)}",
             f"pages = {q(pages)}  # {pnote}; contents span from {CREF}",
             f"exercise_pages = {q((exs[0]['printed_page'].split('-')[0] if exs else 'unknown') + '-' + pages.split('-')[1])}  # start provisional (first draft exercise carried by the segment offset)",
             f"answer_pages = {q(apages)}  # {anote}",
             f"editions = [{q(EDITION)}]",
             'incorporated_into = "unknown"',
             f"aligned_from = {q(draft + ':' + sec)}  # the draft unit, page for page within each segment ({SREF})",
             f"fascicle_predecessor = {q(fasc)}  # the printed fascicle unit this hardcover section reprints with corrections (taocp.html; {fasc.split(':')[0]} _work record)"]
        L.append("subsections = [")
        lev = {s["title"]: s.get("level", 1) for s in u.get("subsections", [])}
        for i in mine:
            if i["kind"] == "subsection":
                L.append(f"  {{ title = {q(i['draft_item'])}, page = {q(i['printed_page'])}, level = {lev.get(i['draft_item'], 1)}, standing = {q(i['standing'])}, evidence = {q(ev(i))} }},")
        L.append("]")
        for grp, kind in (("algorithms", "algorithm"), ("theorems", "theorem")):
            L.append(f"{grp} = [")
            src = {x["id"]: x for x in u.get(grp, [])}
            for i in mine:
                if i["kind"] != kind:
                    continue
                s = src[i["draft_item"]]
                extra = ""
                if s.get("region"):
                    extra += f", region = {q(s['region'])}"
                if "steps" in s:
                    extra += f", steps = {q(s['steps'])}"
                if "note" in s:
                    extra += f", note = {q(s['note'])}"
                L.append(f"  {{ id = {q(i['v4b_item'])}, label = {q(s.get('label', i['draft_item']))}, page = {q(i['printed_page'])}{extra}, draft_item = {q(i['draft_item'])}, standing = {q(i['standing'])}, evidence = {q(ev(i))} }},")
            L.append("]")
        L.append("programs = []  # draft programs are recorded on " + draft + ":" + sec)
        for grp, kind in (("figures", "figure"), ("tables", "table")):
            L.append(f"{grp} = [")
            for i in mine:
                if i["kind"] == kind:
                    L.append(f"  {{ id = {q(i['v4b_item'])}, page = {q(i['printed_page'])}, draft_item = {q(i['draft_item'])}, standing = {q(i['standing'])}, evidence = {q(ev(i))} }},")
            L.append("]")
        dcount = len(exs)
        named = sorted({int(r["item"].split(":ex-")[1].split("(")[0]) for r in err
                        if r["unit"] == "v4b:" + sec and ":ex-" in r["item"]} |
                       {int(r["item"].split(":ans-")[1].split("(")[0]) for r in err
                        if r["unit"] == "v4b:" + sec and ":ans-" in r["item"]})
        note = (f"draft {draft} has {dcount}; err4b names exercises/answers up to {max(named)}; "
                "every one with a draft counterpart lies on the page the draft numbering predicts (data/anchors.tsv), "
                "so the printed numbering agrees with the draft's over the named range; the printed total is not read")
        if sec == "mpr":
            note += "; answers 133-144 (on 394-397) and exercise 135 (new, p.27) have no pf5a counterpart, so the printed MPR has at least 144 exercises"
        L.append(f"exercises = {{ count = \"unknown\", ranges = [{q('1-' + str(max([dcount] + named)))}], sidecar = {q(str(OUT / (sec + '.exercises.tsv')))}, note = {q(note)} }}  # range: draft numbering extended by err4b-named numbers; provisional")
        L.append(f"defines = []  # concepts are recorded against the draft unit {draft}:{sec}; not restated here")
        L.append("uses = []")
        L.append("cross_refs = []")
        L.append('standing = "provisional"')
        L.append(f"evidence = [{q(ERR)}, {q('sources/registry.tsv:fasc' + draft[2:] + '.ps.gz')}, {q(CREF)}, {q(SREF)}, {q(IREF)}]")
        segtxt = "; ".join(f"{s['id']} draft {s['dlo']}-{s['dhi']} -> {s['plo']}-{s['phi']} offset {int(s['olo']):+d}{'' if s['olo'] == s['ohi'] else '..' + s['ohi']} ({s['n']} anchors, {s['standing']})" for s in ms)
        notes = (f"Printed 4B {title}, located through the {draft} draft by segment offsets measured on err4b anchors: {segtxt}. "
                 f"{per_unit.get('v4b:' + sec, 0)} err4b rows locate in this unit. Item pages are the draft's carried by the segment offset "
                 "unless an err4b row names the item (observed); items outside every segment carry a bracketed range. The printed text was not read.")
        if sec == "mpr":
            notes += (" The MPR answer pages need two offsets: answers on draft folios 27-35 at +343 (answers 1, 18, 51), answer 100 (draft 41) at +344, "
                      "answer 104 (draft 42) at +343, so draft folios 41 and 42 both reach p.385; whether that is a one-page reflow of answer 100 "
                      "(it opens 70% down draft folio 41) or a local compression is not established.")
        if sec == "7.2.2.2":
            notes += (" Exercise 5 was replaced in a later printing by a research problem on W(3,k), with a new answer on p.549 "
                      "(err4b.textxt:86, :201); the draft's exercise 5 is the first printing's.")
        L.append(f'notes = """{notes}"""')
        (OUT / f"{sec}.toml").write_text("\n".join(L) + "\n")

        cols = ["item", "n", "page", "answer_page", "draft_item", "fascicle_item", "fascicle_page", "standing", "evidence"]
        rows = []
        for e in exs:
            a = ans.get(e["v4b_item"])
            st = e["standing"]  # the exercise page's standing; the answer's is in the evidence
            evs = [f"ex {short(e)}"]
            if a:
                evs.append(f"ans {short(a)}")
            evs.append("data/items.tsv")
            rows.append([e["v4b_item"], e["v4b_item"].split("-")[-1], e["printed_page"],
                         a["printed_page"] if a else "unknown", e["draft_item"], e["fascicle_item"],
                         e["fascicle_page"], st,
                         "; ".join(evs)])
        have = {r[0] for r in rows}
        for r in err:
            if r["unit"] != "v4b:" + sec or not (":ex-" in r["item"] or ":ans-" in r["item"]):
                continue
            n = r["item"].split("-")[-1].split("(")[0]
            key = f"v4b:{sec}:ex-{n}"
            if key in have:
                continue
            have.add(key)
            is_ans = ":ans-" in r["item"]
            rows.append([key, n, "unknown" if is_ans else r["page"], r["page"] if is_ans else "unknown",
                         "none", "", "", "observed",
                         f"{r['id']} names {'answer' if is_ans else 'exercise'} {n} on p.{r['page']}; no draft counterpart"])
        rows.sort(key=lambda x: int(x[1]))
        with open(OUT / f"{sec}.exercises.tsv", "w", newline="") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n")
            w.writerow(cols)
            w.writerows(rows)

    simple = {
        "front-matter": ("Front matter (title, copyright, contents and other roman pages)", "unknown (roman pages; err4b keys name xiv and xv)", "v4b"),
        "preface": ("Preface", "v-x", "v4b"),
        "notes-on-exercises": ("Notes on the Exercises", "xi-xviii (end provisional: the contents list nothing between the Notes and p.1)", "v4b"),
        "appendix-a": ("Appendix A: Tables of Numerical Quantities", "656-659", "v4b"),
        "appendix-b": ("Appendix B: Index to Notations", "660-665", "v4b"),
        "appendix-c": ("Appendix C: Index to Algorithms and Theorems", "666", "v4b"),
        "appendix-d": ("Appendix D: Index to Combinatorial Problems", "667-670", "v4b"),
        "appendix-e": ("Appendix E: Answers to Puzzles in the Answers", "671-673", "v4b"),
        "index": ("Index and Glossary", "674-714", "v4b"),
    }
    for sec, (title, pages, parent) in simple.items():
        L = [f"id = {q('v4b:' + sec)}", 'work = "v4b"', f"section = {q(sec)}", f"title = {q(title)}",
             f"parent = {q(parent)}", f"pages = {q(pages)}  # {CREF} (publisher's contents start pages)", f"editions = [{q(EDITION)}]",
             'incorporated_into = "unknown"', "subsections = []", "algorithms = []", "programs = []",
             "theorems = []", "figures = []", "tables = []", "exercises = { count = 0, ranges = [] }",
             "defines = []", "uses = []", "cross_refs = []", 'standing = "provisional"',
             f"evidence = [{q(ERR)}, {q(CREF)}, {q(PUB)}]",
             f'notes = """Span from the contents start pages recorded by errata-resolution--err4b-resolution; title as the publisher\'s contents print it (same retrieval digest, re-fetched 2026-12-07). {per_unit.get("v4b:" + sec, 0)} err4b rows locate here. No draft counterpart is aligned."""']
        (OUT / f"{sec}.toml").write_text("\n".join(L) + "\n")

    W = [
        'id = "v4b"', 'work = "v4b"',
        'title = "The Art of Computer Programming, Volume 4B: Combinatorial Algorithms, Part 2"',
        'edition_recorded = "first edition (2022) located through err4b.textxt page keys, the publisher\'s contents start pages and the pf5a/pf5b/pf5c/pf6a alpha drafts with segment offsets; the volume itself is not freely available and was not read"',
        'sections = ["v4b:front-matter", "v4b:preface", "v4b:notes-on-exercises", "v4b:mpr", "v4b:7.2.2", "v4b:7.2.2.1", "v4b:7.2.2.2", "v4b:appendix-a", "v4b:appendix-b", "v4b:appendix-c", "v4b:appendix-d", "v4b:appendix-e", "v4b:index"]',
        'body_pages = "1-369 (MPR 1-29, 7.2.2 30-64, 7.2.2.1 65-184, 7.2.2.2 185-369; contents)"',
        'answers_pages = "370-655 (MPR 370-397, 7.2.2 398-415, 7.2.2.1 416-548, 7.2.2.2 549-655; 412-418 and 654-655 provisional)"',
        'index_pages = "656-673 appendices, 674-714 index and glossary (contents)"',
        'errata_sources = ["sources/registry.tsv:err4b.textxt", "sources/registry.tsv:err4b.ps.gz"]',
        'incorporated_into = "unknown"',
        'standing = "provisional"',
        f"evidence = [{q(ERR)}, {q(CREF)}, {q(SREF)}]",
        'notes = """Volume 4B keeps each draft section\'s page breaks and resets only its start: one offset per section and region carries every err4b anchor with a draft counterpart (MPR text +0, 7.2.2 +28, 7.2.2.1 +64, 7.2.2.2 +184; answers MPR +343 with one anchor at +344, 7.2.2 +362, 7.2.2.1 +296, 7.2.2.2 +364). Against the printed fascicles the hardcover pages are v4f5 +2 in 7.2.2 and 7.2.2.1 text, v4f5 +0 in MPR text, v4f6 +184 in 7.2.2.2 text, and +188/+192/+192/+364 in the four answer regions. Fascicles 5 and 6 are incorporated into 4B (taocp.html; their _work records)."""',
    ]
    (OUT / "_work.toml").write_text("\n".join(W) + "\n")


if __name__ == "__main__":
    main()

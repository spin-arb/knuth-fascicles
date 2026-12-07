#!/usr/bin/env python3
"""Write the printed v4f6 and v4f7 unit records from tools/build.py's item lists.

Run after build.py:  python3 -I research/inventory/v4f6-v4f7-printed-units/tools/write_units.py

Every page here is a printed-fascicle page. Where it rests on the draft page under the page
identity (data/anchors-<work>.tsv) the record says so; where Knuth's own printed-page errata key
names the item, the item is `observed`. Labels, step lists and titles are the drafts' (the printed
text itself was not read: it is not freely available).
"""
from __future__ import annotations

import json
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build import INV, HERE, INVEST, unit_toml  # noqa: E402

REG = "sources/registry.tsv"
A6 = f"{INVEST}/data/anchors-v4f6.tsv"
A7 = f"{INVEST}/data/anchors-v4f7.tsv"
ED6 = ["v4f6 printed fascicle, 2015, xiii+310 pp. (taocp.html); errata final 26 July 2022 (taocp.html)"]
ED7 = ["v4f7 first printing, February 2025 (err4f7.textxt Breaking News heading, line 2624), xiv+281 pp. (taocp.html)"]


def items(work, section):
    return json.loads((HERE / "data" / f"items-{work}-{section}.json").read_text("utf-8"))


def draft(work, section):
    return tomllib.loads((INV / "units" / work / f"{section}.toml").read_text("utf-8"))


def section_unit(work, section, d, it, extra):
    f = {
        "id": f"{work}:{section}", "work": work, "section": section, "title": d["title"],
        "parent": extra["parent"], "pages": d["pages"],
        "#pages": extra["pages_comment"],
    }
    for k in ("exercise_pages", "answer_pages"):
        if k in d:
            f[k] = d[k]
    f.update({
        "editions": extra["editions"],
        "incorporated_into": extra["incorporated_into"], "#incorporated_into": extra["inc_comment"],
        "aligned_from": d["id"], "#aligned_from": "the draft unit this printed unit is aligned to, page for page",
    })
    if d.get("subsections"):
        f["subsections"] = [{"title": s["title"], "page": s["page"], "level": s["level"],
                             "standing": "provisional",
                             "evidence": f"{d['id']} contents/run-in heading at this draft page; {extra['anchor']}"}
                            for s in d["subsections"]]
    for g in ("algorithms", "programs", "theorems", "figures", "tables"):
        f[g] = it.get(g, [])
    f["exercises"] = extra["exercises"]
    f["defines"] = extra.get("defines", [])
    if extra.get("defines"):
        f["#defines"] = "concepts named by Knuth's identifier of an algorithm printed here (as in the draft unit)"
    f["uses"] = []
    f["cross_refs"] = d.get("cross_refs", [])
    f["#cross_refs"] = "as printed in the draft; the printed fascicle's own list is not read"
    f["standing"] = "provisional"
    f["evidence"] = extra["evidence"]
    f["notes"] = extra["notes"]
    return f


def simple_unit(work, section, title, parent, pages, editions, inc, standing, evidence, notes,
                pages_comment=None, exercises=None, algorithms=None, theorems=None, aligned=None):
    f = {"id": f"{work}:{section}", "work": work, "section": section, "title": title, "parent": parent,
         "pages": pages}
    if pages_comment:
        f["#pages"] = pages_comment
    f["editions"] = editions
    f["incorporated_into"] = inc
    if aligned:
        f["aligned_from"] = aligned
    f.update({"subsections": [], "algorithms": algorithms or [], "programs": [], "theorems": theorems or [],
              "figures": [], "tables": [],
              "exercises": exercises or {"count": 0, "ranges": []}, "defines": [], "uses": [], "cross_refs": [],
              "standing": standing, "evidence": evidence, "notes": notes})
    return f


def write(work, section, f):
    p = INV / "units" / work / f"{section}.toml"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(unit_toml(f), encoding="utf-8")


def work_record(work, title, sections, edition, body, answers, index, errata, inc, evidence, notes):
    p = INV / "units" / work / "_work.toml"
    f = {"id": work, "work": work, "title": title, "edition_recorded": edition,
         "sections": sections, "body_pages": body, "answers_pages": answers, "index_pages": index,
         "errata_sources": errata, "incorporated_into": inc, "standing": "provisional",
         "evidence": evidence, "notes": notes}
    p.write_text(unit_toml(f), encoding="utf-8")


def v4f6():
    w, s = "v4f6", "7.2.2.2"
    d, it = draft("pf6a", s), items(w, s)
    write(w, s, section_unit(w, s, d, it, dict(
        parent="v4f6",
        pages_comment="printed pages = pf6a draft pages: 149 errata keys naming a numbered item agree (141 same page, 8 continuation lines), none differ",
        editions=ED6,
        incorporated_into="v4b:7.2.2.2",
        inc_comment="provisional: taocp.html says the corrections to the fascicles that preceded 4B make them essentially consistent with 4B's first printing; pf7a contents p.xii puts 7.2.2.2 at 4B.185",
        anchor=A6,
        exercises={"count": 526, "ranges": ["1-526"], "standing": "provisional",
                   "sidecar": "inventory/units/v4f6/7.2.2.2.exercises.tsv",
                   "basis": "the draft's 526; err4f6 keys name exercises or answers up to 525 on the draft's pages; exercises 204-205 were later replaced (err4f6.textxt:77-78), not added"},
        defines=d.get("defines", []),
        evidence=[f"{REG}:err4f6.textxt", f"{REG}:fasc6a.ps.gz", f"{REG}:taocp.html", A6,
                  "research/errata/err4f6-resolution/README.md"],
        notes=("The printed fascicle (2015) is not freely available and was not read. Its pages are the "
               "September 2015 alpha draft's: every err4f6 head that names an exercise, answer, equation, step, "
               "theorem, table or figure cites the page on which pf6a prints that item (or a later page of the same "
               "answer), and the printed page count xiii+310 matches the draft's last index page 310. Items are "
               "therefore listed with the draft's labels at the draft's pages: `observed` where an err4f6 key names "
               "the item on that page, otherwise `provisional`. Figures carry their first-printing numbers 33-56; "
               "err4f6.textxt:5 renumbers them 76-99 once Fascicle 5 existed. Wording changes between draft and print "
               "are not established (three preface lines differ: err4f6.textxt:9-11)."),
    )))
    write(w, "preface", simple_unit(
        w, "preface", "Preface", "v4f6", "iii-vii", ED6, "unknown", "provisional",
        [f"{REG}:err4f6.textxt", f"{REG}:fasc6a.ps.gz"],
        ("err4f6 keys preface changes on pages iii, v, vi and vii (err4f6.textxt:7-13), four of them observed in "
         "the draft preface at the same lines; three (9-11) do not match the draft's wording, so the printed "
         "preface was revised after the alpha draft. Span taken from the draft (pf6a pp.iii-vii)."),
        pages_comment="the draft's preface span; errata keys iii, v, vi, vii"))
    write(w, "front-matter", simple_unit(
        w, "front-matter", "Front matter (title, copyright and contents pages)", "v4f6", "i-xiii",
        ED6, "unknown", "provisional",
        [f"{REG}:taocp.html", f"{REG}:err4f6.textxt"],
        ("taocp.html gives the fascicle xiii roman pages. err4f6 keys the title page at i (err4f6.textxt:6) and "
         "the contents at viii line 5 (err4f6.textxt:14, observed against the draft's contents p.viii). The "
         "draft has only i-viii, so what occupies ix-xiii in print is unknown. The preface (iii-vii) is its own "
         "unit, v4f6:preface."),
        pages_comment="i-xiii from taocp.html; layout beyond i, iii-vii and viii unknown"))
    write(w, "index-to-algorithms", simple_unit(
        w, "index-to-algorithms", "Index to Algorithms and Theorems", "v4f6", "292", ED6,
        "unknown", "provisional", [f"{REG}:fasc6a.ps.gz", A6],
        ("The draft prints its Index to Algorithms and Theorems on p.292, between the last answer (p.291) and "
         "the index (p.293); the printed pages around it are identical (answers to 291, index from 293), so "
         "p.292 is provisional. No err4f6 entry keys this page."),
        pages_comment="draft page under the page identity"))
    write(w, "index", simple_unit(
        w, "index", "Index and Glossary", "v4f6", "293-310", ED6, "unknown", "provisional",
        [f"{REG}:err4f6.textxt", f"{REG}:taocp.html", f"{REG}:fasc6a.ps.gz"],
        ("err4f6.textxt:211 keys the index changes at 293 'and following'; the draft index runs 293-310 and "
         "taocp.html gives the fascicle 310 arabic pages, so the printed index ends on p.310 (provisional)."),
        pages_comment="start from the errata key, end from the page count"))
    work_record(
        w, "The Art of Computer Programming, Volume 4, Fascicle 6: Satisfiability",
        ["v4f6:front-matter", "v4f6:preface", "v4f6:7.2.2.2", "v4f6:index-to-algorithms", "v4f6:index"],
        "printed fascicle (2015) located through err4f6.textxt page keys and the pf6a alpha draft, whose pagination it shares; the printed text itself was not read",
        "1-132 (7.2.2.2 text), exercises 133-184", "185-291", "292 (algorithms and theorems), 293-310",
        [f"{REG}:err4f6.textxt", f"{REG}:err4f6.ps.gz"], "v4b",
        [f"{REG}:taocp.html", f"{REG}:err4f6.textxt", A6],
        ("xiii+310 pp. (taocp.html). Volume 4B (2022) incorporates it (taocp.html: the fascicle errata make the "
         "fascicles preceding 4B essentially consistent with its first printing)."))


def v4f7():
    w, s = "v4f7", "7.2.2.3"
    d, it = draft("pf7a", s), items(w, s)
    write(w, s, section_unit(w, s, d, it, dict(
        parent="v4f7",
        pages_comment="printed pages = pf7a draft pages: 240 err4f7 keys naming an item of the three pf7a units agree (213 same page, 26 continuation lines, 1 adjacent paragraph), none differ",
        editions=ED7,
        incorporated_into="unknown",
        inc_comment="Volume 4C is not published; taocp.html: 4C 'is currently represented by' Fascicle 7",
        anchor=A7,
        exercises={"count": 486, "ranges": ["1-486"], "standing": "provisional",
                   "sidecar": "inventory/units/v4f7/7.2.2.3.exercises.tsv",
                   "basis": "the draft's 486 for the first printing; err4f7.textxt:117-118 add exercises 487 and 488 (2026), after the first printing"},
        evidence=[f"{REG}:err4f7.textxt", f"{REG}:fasc7a.ps.gz", f"{REG}:taocp.html", A7,
                  "research/errata/err4f7-resolution/README.md"],
        notes=("The first printing (February 2025) is not freely available and was not read. Its pages are the "
               "5 December 2024 alpha draft's: every err4f7 head naming an exercise, answer, equation, step, "
               "theorem, lemma or figure of the draft cites that item's draft page (or a later page of the same "
               "answer or algorithm), and the printed page count xiv+281 matches the draft's last index page 281. "
               "Items are listed with the draft's labels: `observed` where an err4f7 key names the item on that "
               "page, otherwise `provisional`. Later additions (exercises 487-488, a new Algorithm L on p.285 "
               "and the Breaking News pages 283-289) belong to Knuth's master copy, not to the first printing."),
    )))
    for sec, pages, title_note in (("7.4.1.2", "vi-ix", "A foretaste of Section 7.4.1.2 (Tarjan's strong components), printed in the preface"),
                                   ("7.5.1", "ix-xi", "A foretaste of Section 7.5.1 (the Hopcroft-Karp algorithm), printed in the preface")):
        d2, it2 = draft("pf7a", sec), items(w, sec)
        f = section_unit(w, sec, d2, it2, dict(
            parent="v4f7:preface",
            pages_comment="roman preface pages as in the draft; err4f7 keys vi, viii, ix (and x, xi for 7.5.1) name these items or lines",
            editions=ED7, incorporated_into="unknown",
            inc_comment="an excerpt printed ahead of its section; the section itself is planned for a later volume",
            anchor=A7, exercises={"count": 0, "ranges": []},
            evidence=[f"{REG}:err4f7.textxt", f"{REG}:fasc7a.ps.gz", A7],
            notes=(f"{title_note}. Not the section itself. err4f7 rows 6-10 (7.4.1.2) and 11-15 (7.5.1) are keyed "
                   "to these roman pages; those naming a line or step were found on the same draft page."),
        ))
        f["title"] = d2["title"]
        write(w, sec, f)
    write(w, "preface", simple_unit(
        w, "preface", "Preface", "v4f7", "iii-xi", ED7, "unknown", "provisional",
        [f"{REG}:err4f7.textxt", f"{REG}:fasc7a.ps.gz"],
        ("The preface proper is iii-v in the draft (err4f7.textxt:5 keys a new acknowledgment at v); it continues "
         "with the two foretastes, units v4f7:7.4.1.2 (vi-ix) and v4f7:7.5.1 (ix-xi)."),
        pages_comment="draft pages iii-xi, including the two foretastes"))
    write(w, "front-matter", simple_unit(
        w, "front-matter", "Front matter (title, copyright, contents and the page after them)", "v4f7", "i-xiv",
        ED7, "unknown", "provisional", [f"{REG}:taocp.html", f"{REG}:err4f7.textxt", f"{REG}:fasc7a.ps.gz"],
        ("taocp.html gives xiv roman pages, exactly the draft's i-xiv (title i, copyright ii, contents xii-xiii, a "
         "picture page xiv). err4f7.textxt:16 keys a new contents item on xiii. The preface (iii-xi) is its own unit."),
        pages_comment="i-xiv from taocp.html, matching the draft"))
    write(w, "index-to-algorithms", simple_unit(
        w, "index-to-algorithms", "Index to Algorithms and Theorems", "v4f7", "262", ED7,
        "unknown", "provisional", [f"{REG}:err4f7.textxt", f"{REG}:fasc7a.ps.gz"],
        "err4f7.textxt:320 keys this index at p.262, the draft's page for it (draft contents p.xiii).",
        pages_comment="errata key and draft agree"))
    write(w, "answers-to-puzzles", simple_unit(
        w, "answers-to-puzzles", "Answers to Puzzles in the Answers", "v4f7", "263", ED7,
        "unknown", "provisional", [f"{REG}:err4f7.textxt", f"{REG}:fasc7a.ps.gz"],
        "err4f7.textxt:321-324 key changes at p.263, the draft's page for this section (draft contents p.xiii).",
        pages_comment="errata keys and draft agree"))
    write(w, "index", simple_unit(
        w, "index", "Index and Glossary", "v4f7", "264-281", ED7, "unknown", "provisional",
        [f"{REG}:err4f7.textxt", f"{REG}:taocp.html", f"{REG}:fasc7a.ps.gz"],
        ("err4f7.textxt:325 keys index changes at 264 'and following'; the draft index runs 264-281 and taocp.html "
         "gives the fascicle 281 arabic pages."),
        pages_comment="start from the errata key, end from the page count"))
    write(w, "breaking-news", simple_unit(
        w, "breaking-news", "Breaking News", "v4f7", "283-289",
        ["Knuth's master copy of v4f7 after the February 2025 first printing (err4f7.textxt:326-341, dated 2026)"],
        "unknown", "provisional", [f"{REG}:err4f7.textxt"],
        ("Not in the first printing, whose arabic pages end at 281 (taocp.html): a back-matter section Knuth adds "
         "after the index for news since the first printing, keyed to exercise numbers (supplementary answers to "
         "exercises 81-417 and answers to new exercises 487-488) and including a reformulated Algorithm L "
         "(err4f7.textxt:334, p.285). Pages from the errata keys only."),
        pages_comment="errata keys 283-289; the section is new"))
    work_record(
        w, "The Art of Computer Programming, Volume 4, Fascicle 7: Constraint Satisfaction",
        ["v4f7:front-matter", "v4f7:preface", "v4f7:7.4.1.2", "v4f7:7.5.1", "v4f7:7.2.2.3",
         "v4f7:index-to-algorithms", "v4f7:answers-to-puzzles", "v4f7:index", "v4f7:breaking-news"],
        "first printing (February 2025) located through err4f7.textxt page keys and the pf7a alpha draft, whose pagination it shares; the printed text itself was not read",
        "1-112 (7.2.2.3 text), exercises 113-157", "158-261", "262 (algorithms and theorems), 264-281",
        [f"{REG}:err4f7.textxt", f"{REG}:err4f7.ps.gz"], "unknown",
        [f"{REG}:taocp.html", f"{REG}:err4f7.textxt", A7],
        ("xiv+281 pp. (taocp.html); the start of the future Volume 4C. Breaking News (283-289) exists only in "
         "Knuth's master copy as recorded by the errata."))


if __name__ == "__main__":
    v4f6()
    v4f7()

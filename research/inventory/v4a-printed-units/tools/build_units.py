#!/usr/bin/env python3
"""Write inventory/units/v4a/ from data/items.tsv, data/segments.tsv, data/section7-pages.tsv and
the err4a / all4a-pre rows. Run after tools/align.py and tools/section7_pages.py, from the
repository root. Every printed page written here is a draft folio carried by a measured segment
offset (provisional), a bracketed range (provisional, exact page unknown), or the page an errata
row names for the item (observed). Nothing beyond the publisher's free sample of Volume 4A is read.
"""
import csv
import glob
import re
import sys
import tomllib
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from align import SECTIONS, text_span  # noqa: E402

DATA = Path("research/inventory/v4a-printed-units/data")
OUT = Path("inventory/units/v4a")
IREF = "research/inventory/v4a-printed-units/data/items.tsv"
SREF = "research/inventory/v4a-printed-units/data/segments.tsv"
PUB = "research/errata/err4a/data/sources.tsv:v4A_pages_i-16.pdf"
ERRS = ["sources/registry.tsv:err4a.textxt", "sources/registry.tsv:all4a-pre.ps.gz"]
EDITION = ("Volume 4A first edition (2011), as corrected through all4a-pre.ps.gz (to 2022) and "
           "err4a.textxt (since 2022); page keys from those errata heads and the publisher's contents")
TITLES = {"7.1.1": "Boolean basics", "7.1.2": "Boolean evaluation",
          "7.1.3": "Bitwise tricks and techniques", "7.1.4": "Binary decision diagrams",
          "7.2.1.1": "Generating all n-tuples", "7.2.1.2": "Generating all permutations",
          "7.2.1.3": "Generating all combinations", "7.2.1.4": "Generating all partitions",
          "7.2.1.5": "Generating all set partitions", "7.2.1.6": "Generating all trees",
          "7.2.1.7": "History and further references"}
PARENT = {s: ("v4a:7" if s.startswith("7.1") else "v4a:7.2.1") for s in TITLES}


def q(s):
    return '"' + str(s).replace("\\", "\\\\").replace('"', '\\"') + '"'


def tsv(path):
    with open(path) as f:
        return list(csv.DictReader(f, delimiter="\t"))


def nums(s):
    return [int(x) for x in re.findall(r"\d+", s)]


def ev(i):
    what = (f"{i['draft']} subsection '{i['draft_item']}'" if i["kind"] == "subsection" else i["draft_item"])
    return f"draft {what} folio {i['draft_page']}; {i['basis']}; {IREF}"


def short(i):
    b = i["basis"]
    if i["standing"] == "observed":
        return "named: " + b[b.rfind("(") + 1:-1] + f" (draft folio {i['draft_page']})"
    if b.startswith("inside segment") and "whose offset" not in b:
        seg, off = b.split()[2], b.split("(offset ")[1].split(",")[0]
        return f"folio {i['draft_page']} {off} ({seg})"
    if b.startswith("between"):
        return f"folio {i['draft_page']}, {b.split(';')[0]}, bracketed"
    return f"folio {i['draft_page']}; {b}"


def simple(sec, title, parent, pages, pnote, notes, extra=None, evidence=None):
    L = [f"id = {q('v4a:' + sec)}", 'work = "v4a"', f"section = {q(sec)}", f"title = {q(title)}",
         f"parent = {q(parent)}", f"pages = {q(pages)}  # {pnote}", f"editions = [{q(EDITION)}]",
         'incorporated_into = "unknown"']
    L += extra or []
    L += ["subsections = []", "algorithms = []", "programs = []", "theorems = []", "figures = []",
          "tables = []", "exercises = { count = \"unknown\", ranges = [] }" if sec == "7" else
          "exercises = { count = 0, ranges = [] }",
          "defines = []", "uses = []", "cross_refs = []", 'standing = "provisional"',
          "evidence = [" + ", ".join(q(e) for e in (evidence or ERRS + [PUB])) + "]",
          f'notes = """{notes}"""']
    (OUT / f"{sec}.toml").write_text("\n".join(L) + "\n")


def main():
    items = tsv(DATA / "items.tsv")
    segs = tsv(DATA / "segments.tsv")
    err = []
    for f in glob.glob("inventory/errata/err4a.textxt/*.tsv") + glob.glob("inventory/errata/all4a-pre.ps.gz/*.tsv"):
        err += tsv(f)
    per_unit = Counter(r["unit"] for r in err)
    OUT.mkdir(parents=True, exist_ok=True)
    spans = {}

    for sec, (draft, fw, start) in SECTIONS.items():
        u = tomllib.load(open(f"inventory/units/{draft}/{sec}.toml", "rb"))
        mine = [i for i in items if i["section"] == sec]
        ms = [s for s in segs if s["section"] == sec]
        exs = [i for i in mine if i["kind"] == "exercise"]
        ans = {i["v4a_item"].replace(":ans-", ":ex-"): i for i in mine if i["kind"] == "answer"}
        t_lo, t_hi = text_span(sec)
        last_text = max(nums(i["printed_page"])[-1] for i in mine if i["region"] == "text")
        end = min(max(last_text, t_lo), t_hi)
        a_pages = sorted(p for i in mine if i["region"] == "answers" for p in nums(i["printed_page"]))
        named_ans = sorted(int(r["page"]) for r in err if r["unit"] == "v4a:" + sec and ":ans-" in r["item"] and r["page"].isdigit())
        a_lo = min(a_pages[:1] + named_ans[:1])
        a_hi = max(a_pages[-1:] + named_ans[-1:])
        spans[sec] = (t_lo, end, a_lo, a_hi)
        tsegs = [s for s in ms if s["region"] == "text"]
        tnote = "; ".join(f"draft {s['dlo']}-{s['dhi']} {int(s['olo']):+d}" for s in tsegs)
        pnote = (f"start from the publisher's contents ({PUB}); end = last draft text folio carried "
                 f"({tnote}), provisional; the next section starts on p.{t_hi}")
        anote = (f"answers carried from draft folios {u['answer_pages']} by {sum(s['region'] == 'answers' for s in ms)} "
                 f"answer segments and named by {len(named_ans)} errata rows; provisional (the contents give only 'Answers 514')")
        L = [f"id = {q('v4a:' + sec)}", 'work = "v4a"', f"section = {q(sec)}", f"title = {q(TITLES[sec])}",
             f"parent = {q(PARENT[sec])}",
             f"pages = {q(f'{t_lo}-{end}')}  # {pnote}",
             f"exercise_pages = {q((nums(exs[0]['printed_page'])[0] if exs else 'unknown'))+''}"[:-1] + f"-{end}\"  # start provisional (first draft exercise carried by the segment offset)",
             f"answer_pages = {q(f'{a_lo}-{a_hi}')}  # {anote}",
             f"editions = [{q(EDITION)}]",
             'incorporated_into = "unknown"',
             f"aligned_from = {q(draft + ':' + sec)}  # the draft unit, page for page within each segment ({SREF})",
             f"fascicle_predecessor = {q(fw + ':' + sec)}  # the printed fascicle unit this hardcover section reprints with corrections (taocp.html; {fw} _work record)"]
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
                for k in ("region", "steps", "note"):
                    if s.get(k):
                        extra += f", {k} = {q(s[k])}"
                L.append(f"  {{ id = {q(i['v4a_item'])}, label = {q(s.get('label', i['draft_item']))}, page = {q(i['printed_page'])}{extra}, draft_item = {q(i['draft_item'])}, standing = {q(i['standing'])}, evidence = {q(ev(i))} }},")
            L.append("]")
        L.append(f"programs = []  # draft programs are recorded on {draft}:{sec}")
        L.append("figures = [")
        for i in mine:
            if i["kind"] == "figure":
                L.append(f"  {{ label = {q('draft ' + i['draft_item'].split(':')[-1])}, page = {q(i['printed_page'])}, draft_item = {q(i['draft_item'])}, standing = {q(i['standing'])}, evidence = {q(ev(i) + '; printed figure number not established (chapter-global numbering, renumbered)')} }},")
        L.append("]")
        L.append("tables = [")
        for i in mine:
            if i["kind"] == "table":
                L.append(f"  {{ id = {q(i['v4a_item'])}, page = {q(i['printed_page'])}, draft_item = {q(i['draft_item'])}, standing = {q(i['standing'])}, evidence = {q(ev(i))} }},")
        L.append("]")
        dcount = len(exs)
        named = sorted({int(re.split(r"[(]", r["item"].split("-")[-1])[0]) for r in err
                        if r["unit"] == "v4a:" + sec and (":ex-" in r["item"] or ":ans-" in r["item"])})
        top = max([dcount] + named)
        note = (f"draft {draft} has {dcount}; the errata name exercises/answers up to {max(named) if named else 'none'}; "
                "every named one with a draft counterpart lies in its section's page span and in draft order (data/anchors.tsv), "
                "so the printed numbering agrees with the draft's over the named range; the printed total is not read")
        extra_new = [n for n in named if n > dcount]
        if extra_new:
            note += f"; numbers {', '.join(map(str, extra_new))} have no draft counterpart, so the printed section has at least {top}"
        L.append(f"exercises = {{ count = \"unknown\", ranges = [{q('1-' + str(top))}], sidecar = {q(str(OUT / (sec + '.exercises.tsv')))}, note = {q(note)} }}  # range: draft numbering extended by errata-named numbers; provisional")
        L.append(f"defines = []  # concepts are recorded against the draft unit {draft}:{sec}; not restated here")
        L.append("uses = []")
        L.append("cross_refs = []")
        L.append('standing = "provisional"')
        L.append("evidence = [" + ", ".join(q(e) for e in ERRS + [f"sources/registry.tsv:fasc{draft[2:]}.ps.gz", PUB, SREF, IREF]) + "]")
        segtxt = "; ".join(f"{s['id']} draft {s['dlo']}-{s['dhi']} -> {s['plo']}-{s['phi']} offset {int(s['olo']):+d}{'' if s['olo'] == s['ohi'] else '..' + s['ohi']} ({s['n']} anchors, {s['standing']})" for s in ms)
        notes = (f"Printed 4A {TITLES[sec]}, located through the {draft} draft by segment offsets measured on err4a and all4a-pre anchors: {segtxt}. "
                 f"{per_unit.get('v4a:' + sec, 0)} errata rows locate in this unit. Item pages are the draft's carried by the segment offset "
                 "unless an errata row names the item (observed); items outside every segment carry a bracketed range. The printed text was not read.")
        notes += EXTRA_NOTES.get(sec, "")
        L.append(f'notes = """{notes}"""')
        (OUT / f"{sec}.toml").write_text("\n".join(L) + "\n")

        cols = ["item", "n", "page", "answer_page", "draft_item", "fascicle_item", "fascicle_page", "standing", "evidence"]
        rows = []
        for e in exs:
            a = ans.get(e["v4a_item"])
            evs = [f"ex {short(e)}"] + ([f"ans {short(a)}"] if a else []) + ["data/items.tsv"]
            rows.append([e["v4a_item"], e["v4a_item"].split("-")[-1], e["printed_page"],
                         a["printed_page"] if a else "unknown", e["draft_item"], e["fascicle_item"],
                         e["fascicle_page"], e["standing"], "; ".join(evs)])
        have = {r[0] for r in rows}
        extra = {}
        for r in err:
            if r["unit"] != "v4a:" + sec or not (":ex-" in r["item"] or ":ans-" in r["item"]):
                continue
            n = re.split(r"[(]", r["item"].split("-")[-1])[0]
            key = f"v4a:{sec}:ex-{n}"
            if key in have:
                continue
            x = extra.setdefault(key, {"n": n, "ex": [], "ans": [], "st": []})
            x["ans" if ":ans-" in r["item"] else "ex"].append(r)
            x["st"].append(r["standing"])
        for key, x in extra.items():
            exp = x["ex"][0]["page"] if x["ex"] else "unknown"
            anp = x["ans"][0]["page"] if x["ans"] else "unknown"
            st = "observed" if "observed" in x["st"] else "provisional"
            evs = "; ".join(f"{r['id']} names {'answer' if r in x['ans'] else 'exercise'} {x['n']} on p.{r['page']}"
                            for r in x["ex"] + x["ans"])
            rows.append([key, x["n"], exp, anp, "none", "", "", st, evs + "; no draft counterpart"])
        rows.sort(key=lambda x: int(x[1]))
        with open(OUT / f"{sec}.exercises.tsv", "w", newline="") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n")
            w.writerow(cols)
            w.writerows(rows)

    # 7.2 and 7.2.1: one-page openings in pf2a folio 1, printed p.281 (contents)
    for sec, title, parent in (("7.2", "Generating all possibilities", "v4a:7"),
                               ("7.2.1", "Generating basic combinatorial patterns", "v4a:7.2")):
        simple(sec, title, parent, "281", f"publisher's contents ({PUB}): 7.2, 7.2.1 and 7.2.1.1 all start on p.281",
               f"Opening text before 7.2.1.1, on p.281 with 7.2.1.1 (contents). Aligned from the pf2a draft unit, where it sits on folio 1 ahead of 7.2.1.1, which carries to 281 at offset +280 (data/segments.tsv 7.2.1.1:text:1). {per_unit.get('v4a:' + sec, 0)} errata rows locate here. The printed text was not read.",
               [f"aligned_from = {q('pf2a:' + sec)}", f"fascicle_predecessor = {q('v4f2:' + sec)}"],
               ERRS + [PUB, "sources/registry.tsv:fasc2a.ps.gz", SREF])

    s7 = tsv(DATA / "section7-pages.tsv")
    obs = [r["printed_page"] for r in s7 if r["standing"] == "observed" and r["first_line_draft_folio"] == r["printed_page"]]
    simple("7", "Combinatorial searching", "v4a", "1-46",
           f"publisher's contents ({PUB}): Chapter 7 p.1, 7.1 and 7.1.1 p.47",
           f"Chapter 7's introduction. Printed pages {obs[0]}-{obs[-1]} (the publisher's free sample) open and close on the same lines as pf0a folios {obs[0]}-{obs[-1]}: offset 0, observed page for page (research/inventory/v4a-printed-units/data/section7-pages.tsv, matched on normalised opening words; nothing transcribed); p.1 is the chapter opening (contents). Beyond p.16 the offset is not established, and pf0a has no unit record, so no item is aligned. Answers: the errata place Chapter 7's answers from p.514 (after the Notes' answers) to about p.534 (research/errata/all4a-pre-resolution/README.md). {per_unit.get('v4a:7', 0)} errata rows locate here.",
           ['answer_pages = "514-534"  # provisional: first and last Chapter 7 answer rows of the errata lists (research/errata/all4a-pre-resolution/README.md)',
            'aligned_from = "pf0a:7"  # page-level only, pp.2-16 (data/section7-pages.tsv); pf0a has no unit record',
            'fascicle_predecessor = "v4f0:7"'],
           ERRS + [PUB, "sources/registry.tsv:fasc0a.ps.gz", "research/inventory/v4a-printed-units/data/section7-pages.tsv"])

    for sec, title, pages in (
            ("front-matter", "Front matter (title, copyright, contents and other roman pages)", "unknown (roman pages i-iv and the contents, xv-xvi in the sample)"),
            ("preface", "Preface", "v-x"),
            ("notes-on-exercises", "Notes on the Exercises", "xi-xiv (xiv: the epigraph page the errata place with the Notes)"),
            ("appendix-a", "Appendix A: Tables of Numerical Quantities", "818-821"),
            ("appendix-b", "Appendix B: Index to Notations", "822-827"),
            ("appendix-c", "Appendix C: Index to Algorithms and Theorems", "828-829"),
            ("appendix-d", "Appendix D: Index to Combinatorial Problems", "830-833"),
            ("index", "Index and Glossary", "834- (end unknown)")):
        simple(sec, title, "v4a", pages, f"publisher's contents start pages ({PUB}); ends = next start minus 1",
               f"Span from the contents start pages in the publisher's free sample of Volume 4A (re-fetched 2026-12-07, digest equal to the err4a pin). {per_unit.get('v4a:' + sec, 0)} errata rows locate here. No draft counterpart is aligned.")

    secs = ["v4a:front-matter", "v4a:preface", "v4a:notes-on-exercises", "v4a:7", "v4a:7.1.1", "v4a:7.1.2",
            "v4a:7.1.3", "v4a:7.1.4", "v4a:7.2", "v4a:7.2.1"] + [f"v4a:7.2.1.{k}" for k in range(1, 8)] + \
           ["v4a:appendix-a", "v4a:appendix-b", "v4a:appendix-c", "v4a:appendix-d", "v4a:index"]
    body = ", ".join(f"{s} {spans[s][0]}-{spans[s][1]}" for s in SECTIONS)
    answ = ", ".join(f"{s} {spans[s][2]}-{spans[s][3]}" for s in SECTIONS)
    offs = ", ".join(f"{s} {int(next(g for g in segs if g['section'] == s and g['region'] == 'text')['olo']):+d}" for s in SECTIONS)
    W = ['id = "v4a"', 'work = "v4a"',
         'title = "The Art of Computer Programming, Volume 4A: Combinatorial Algorithms, Part 1"',
         'edition_recorded = "first edition (2011) located through the err4a.textxt and all4a-pre.ps.gz page keys, the publisher\'s free sample (contents and pages i-16) and the pf0a-pf4b drafts with segment offsets; the rest of the volume is not freely available and was not read"',
         "sections = [" + ", ".join(q(s) for s in secs) + "]",
         f'body_pages = "1-513 (7 1-46; {body}; contents)"',
         f'answers_pages = "514-817 ({answ}; provisional)"',
         'index_pages = "818-833 appendices, 834- index and glossary (contents)"',
         "errata_sources = " + "[" + ", ".join(q(e) for e in ERRS + ["sources/registry.tsv:err4a.ps.gz"]) + "]",
         'incorporated_into = "unknown"', 'standing = "provisional"',
         "evidence = [" + ", ".join(q(e) for e in ERRS + [PUB, SREF]) + "]",
         f'notes = """Volume 4A keeps each draft section\'s text page breaks and resets only its start: one offset per section carries every text anchor with a draft counterpart ({offs}), except one anchor in 7.2.1.6 at +441 (draft folio 16). Answer regions drift by one page in alternation (for example 7.1.1 +483/+484), so unnamed answers between two such segments carry a two-page range. Chapter 7\'s introduction is pf0a page for page on printed pp.2-16. Fascicles 0-4 are incorporated into 4A (taocp.html; their _work records)."""']
    (OUT / "_work.toml").write_text("\n".join(W) + "\n")
    print(spans)


EXTRA_NOTES = {
    "7.1.1": " Algorithm I of the printed text (all4a-pre.ps.gz:71, step I4 on p.70) is the draft's Subroutine I inside Algorithm H's entry (step I4 on draft folio 24, +46).",
    "7.1.3": " Exercise 219 (new, on p.202 per all4a-pre.ps.gz:123) and answers 218-219 have no pf1a counterpart (pf1a has 217).",
    "7.2.1.1": " Steps W1 named on p.291 (all4a-pre.ps.gz:158-159) are the draft's unlettered word-pair procedure on folio 11 (+280); the pf2a record lists no Algorithm W.",
    "7.2.1.3": " Exercise 111 (p.389, all4a-pre.ps.gz:192) has no pf3a counterpart (pf3a has 110).",
    "7.2.1.4": " Answer 73 (p.761, all4a-pre.ps.gz:422) has no pf3b counterpart (pf3b has 72).",
    "7.2.1.5": " Algorithm P (uniformly random set partitions) was inserted on p.428 in 2023 (err4a.textxt:39); it has no draft counterpart.",
    "7.2.1.6": " One anchor, all4a-pre.ps.gz:204 (p.457 line 9, a sentence about equation (33), which the draft displays on folio 16), gives +441 against +440 on both sides; whether the sentence follows (33) onto the next page or the text reflowed locally is not established, so items on draft folios 10-23 carry a bracketed range. Printed figures 61-62 (p.474-475) are numbered for 4A's chapter-global sequence; pf4a's are 36-42.",
}


if __name__ == "__main__":
    main()

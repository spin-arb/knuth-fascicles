#!/usr/bin/env python3
"""Build inventory unit records and data tables from the extractors' outputs.

Inputs (a scratch directory holding the extractor outputs):
  pf8a.json, pf9b.json      prefascicle.py on the rendered pinned PostScript
  v1-appc.tsv ... v3-appc.tsv   appc_index.py on the rendered pinned index sheets
Outputs (repository paths owned by fascicle-inventory--initial-research-surface):
  inventory/units/pf8a/7.2.2.4.toml (+ .exercises.tsv), inventory/units/pf9b/7.2.2.8.toml (+ ...)
  inventory/units/v1|v2|v3/<section>.toml
  research/inventory/initial-research-surface/data/*.tsv|json

Everything a pre-fascicle preface or table of contents states is entered from PREFACE below,
read by hand from the pinned text on 2026-12-04 (locators given); everything else comes from the
extractors. No page, number or code is inferred.
Usage: build_records.py SCRATCH REPO_ROOT
"""

import csv
import json
import pathlib
import sys

INV = "research/inventory/initial-research-surface"
REG = {"pf8a": "sources/registry.tsv:fasc8a.ps.gz", "pf9b": "sources/registry.tsv:fasc9b.ps.gz",
       "v1": "sources/registry.tsv:1-appc.ps.gz", "v2": "sources/registry.tsv:2-appc.ps.gz",
       "v3": "sources/registry.tsv:3-appc.ps.gz"}

# Hand-read from the pinned texts (pf8a zeroth printing rev. -48, 8 May 2026; pf9b of 5 Nov 2026).
PREFACE = {
    "pf8a": {
        "section": "7.2.2.4", "title": "Hamiltonian paths and cycles",
        "parent": "7.2.2", "printing": "zeroth printing (revision -48), 08 May 2026",
        "pages": "1-48", "exercise_pages": "49-71", "answer_pages": "72-125",
        # run-in subsection headings and their pages, from the contents page
        "subsections": [("Hamiltonian paths in antiquity", "2"), ("A greedy heuristic", "6"),
                        ("Path flipping", "9"), ("Searching exhaustively", "11"),
                        ("A census of knight's tours", "18"), ("Dynamic enumeration", "21"),
                        ("Directed and bidirected graphs", "30"), ("SAT encodings", "37"),
                        ("*Color coding (starred)", "42"), ("History", "43"),
                        ("Exercises", "49")],
        # the preface (pp. iii-iv) pairs each main algorithm with a program on programs.html
        "programs": [("B", "SSBIDIHAM"), ("B", "SSDIHAM"), ("C", "HAMSAT"), ("E", "DYNAHAM"),
                     ("E+", "DYNAHAMP"), ("F", "HAM-EULER"), ("H", "SSHAM"),
                     ("W", "BACK-WARNSDORF")],
        # named in the preface and on programs.html, without its own printed header
        "named_only": [("E+", "the Hamiltonian-path counterpart of Algorithm E", "preface p.iv")],
        "research_listed": [161, 205, 210, 225],
        "unsolved_in_answers_listed": [281, 369, 370, 375],
        "credit_wanted": [36, 41, 42, 53, 55, 62, 63, 65, 71, 73, 84, 100, 106, 135, 136, 137,
                          138, 156, 157, 158, 159, 163, 177, 185, 202, 208, 215, 216, 217, 218,
                          223, 242, 246, 247, 270, 271, 275, 279, 285, 286, 287, 290, 300, 302,
                          341, 343, 350, 360, 361, 369, 372],
        "credited_unpublished": {"Nikolai Beluhov": [79]},
        "lists_truncated": True,  # every list in the draft preface ends with ". . ."
        # the contents page also locates the preceding sections in the hardcovers
        "toc_elsewhere": [("7", "4A.1"), ("7.2", "4A.281"), ("7.2.1", "4A.281"),
                          ("7.2.2", "4B.30"), ("7.2.2.1", "4B.65"), ("7.2.2.2", "4B.185"),
                          ("7.2.2.3", "4fasc7.1")],
    },
    "pf9b": {
        "section": "7.2.2.8", "title": "A potpourri of puzzles",
        "parent": "7.2.2", "printing": "draft of 05 November 2026",
        "pages": "1-22", "exercise_pages": "22-28", "answer_pages": "29-42",
        "subsections": [("The Enigma", "1"), ("The Bombes", "6"), ("A secret message", "8"),
                        ("Perfect digital invariants", "11"),
                        ("Skeleton multiplication puzzles", "14"),
                        ("Discrete dissections", "18"), ("Exercises", "22")],
        "programs": [],
        "research_listed": [40, 89],
        "unsolved_in_answers_listed": [],
        "credit_wanted": [2, 3, 4, 9, 12, 18, 19, 27, 28, 30, 38, 39, 42, 51, 57, 65],
        "credited_unpublished": {},
        "lists_truncated": True,
        "toc_elsewhere": [],
    },
}


def q(s):
    return json.dumps(str(s), ensure_ascii=False)


def arr(items):
    return "[" + ", ".join(items) + "]"


def prefascicle(scratch, root, work):
    d = json.loads((scratch / f"{work}.json").read_text(encoding="utf-8"))
    P = PREFACE[work]
    sec = P["section"]
    uid = f"{work}:{sec}"
    ev = REG[work]
    ans = {}
    for a in d["answers"]:
        if "n" in a:
            ans.setdefault(a["n"], a["page"])
    opens = {}
    for m in d["open_markers"]:
        opens.setdefault((m["region"], m["n"]), set()).add(m["marker"])
    # exercises sidecar
    exs = sorted(d["exercises"], key=lambda e: e["n"])
    unit_dir = root / "inventory" / "units" / work
    unit_dir.mkdir(parents=True, exist_ok=True)
    cols = ["item", "n", "page", "rating", "level", "recommended", "answer_page",
            "research_level", "knuth_lists", "open_markers", "standing", "evidence"]
    with open(unit_dir / f"{sec}.exercises.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(cols)
        for e in exs:
            n = e["n"]
            lists = []
            if n in P["research_listed"]:
                lists.append("preface:research-problem")
            if n in P["unsolved_in_answers_listed"]:
                lists.append("preface:unsolved-question-in-answer")
            if n in P["credit_wanted"]:
                lists.append("preface:attribution-wanted")
            for who, ns in P["credited_unpublished"].items():
                if n in ns:
                    lists.append(f"preface:credited-unpublished:{who}")
            om = sorted(opens.get(("exercises", n), set()) | opens.get(("answers", n), set()))
            placeholder = n == 999
            w.writerow([f"{uid}:ex-{n}", n, e["page"], e["rating"], e["level"],
                        "true" if e["recommended"] else "false",
                        ans.get(n, "none found"),
                        "placeholder" if placeholder else ("true" if e["level"] >= 46 else
                                                           ("project" if e["level"] >= 40 else "false")),
                        ";".join(lists), ";".join(om), "observed",
                        f"{ev} p.{e['page']}" + (f"; answer p.{ans[n]}" if n in ans else "")])
    nums = [e["n"] for e in exs if e["n"] != 999]
    gaps = sorted(set(range(1, max(nums) + 1)) - set(nums))
    # algorithms
    alg_items = []
    for a in d["algorithms"]:
        if a["region"] == "answers":
            continue
        steps = ", ".join(s["step"] for s in a["steps"])
        alg_items.append("  { id = %s, label = %s, page = %s, steps = %s, standing = \"observed\", evidence = %s }"
                         % (q(f"{uid}:alg-{a['label']}"), q(f"Algorithm {a['label']} ({a['title'].strip()})"),
                            q(a["page"]), q(steps), q(f"{ev} p.{a['page']}")))
    for lab, what, where in P.get("named_only", []):
        alg_items.append("  { id = %s, label = %s, page = \"unknown\", steps = \"unknown\", standing = \"observed\", evidence = %s }"
                         % (q(f"{uid}:alg-{lab}"), q(f"Algorithm {lab} ({what})"), q(f"{ev} {where}")))
    prog_items = ["  { program = %s, implements = %s, standing = \"observed\", evidence = %s }"
                  % (q(p), q(f"{uid}:alg-{lab}"), q(f"{ev} preface p.iv; sources/registry.tsv:programs.html"))
                  for lab, p in P["programs"]]
    seen, figs = set(), []
    for f in d["figures"]:
        if f["n"] in seen or f["region"] == "answers":
            continue
        seen.add(f["n"])
        figs.append("  { id = %s, page = %s, placeholder = %s }" % (
            q(f"{uid}:fig-{f['n']}"), q(f["page"]), "true" if f["n"] >= 700 else "false"))
    subs = ["  { title = %s, page = %s }" % (q(t), q(p)) for t, p in P["subsections"]]
    refs = sorted({(r["kind"], r["target"]) for r in d["refs"]})
    xrefs = []
    for k, t in refs:
        if k == "exercise" and "." not in t.split("-")[0]:
            continue  # local exercise ranges ("122-125") are internal
        if k == "exercise" and t.split("-")[0] == "7":
            xrefs.append(q(f"exercise 7-{t.split('-')[1]}"))
        else:
            xrefs.append(q(f"{k} {t}"))
    research = [e for e in exs if e["level"] >= 40 and e["n"] != 999]
    lines = [
        f'id = {q(uid)}', f'work = {q(work)}', f'section = {q(sec)}', f'title = {q(P["title"])}',
        f'parent = {q(work + ":" + P["parent"])}', f'pages = {q(P["pages"])}',
        f'exercise_pages = {q(P["exercise_pages"])}', f'answer_pages = {q(P["answer_pages"])}',
        f'editions = [{q(work + " " + P["printing"])}]',
        'incorporated_into = "unknown"  # a pre-fascicle precedes Volume 4C; not yet incorporated',
        "subsections = [", ",\n".join(subs), "]",
        "algorithms = [", ",\n".join(alg_items), "]",
        "programs = [", ",\n".join(prog_items), "]",
        "theorems = []  # none with a printed 'Theorem' header found by the extractor",
        "figures = [", ",\n".join(figs), "]",
        f"tables = [{', '.join(q(uid + ':table-' + str(t['n'])) for t in d['tables'] if t['region'] != 'answers')}]",
        "exercises = { count = %d, ranges = [%s], numbering_gaps = %d, recommended = %d, research_level = [%s], sidecar = %s }"
        % (len(nums), q(f"1-{max(nums)}"), len(gaps), sum(e["recommended"] for e in exs if e["n"] != 999),
           ", ".join(q(f"{e['n']} [{e['rating']}]") for e in research),
           q(f"inventory/units/{work}/{sec}.exercises.tsv")),
        f"defines = {arr(map(q, linked(root, uid, 'defined_in')))}  # concept records whose defined_in cites this unit or its items",
        f"uses = {arr(map(q, linked(root, uid, 'occurs_in')))}  # concept records whose occurs_in cites it",
        f"cross_refs = {arr(xrefs)}",
        'standing = "observed"',
        f"evidence = [{q(ev)}, {q('sources/cache rendering checked by ' + INV + '/LOG.md')}]",
        'notes = """Located from the freely available pre-fascicle (alpha-test) PostScript on Knuth\'s site, '
        f'printed pages of this printing only. Exercise numbers 1-{max(nums)} have {len(gaps)} numbers absent from the printing '
        '(not yet written; listed in the sidecar\'s complement), which is how this draft is printed, not an extraction loss. '
        'Margin notes are Knuth\'s index hints and are kept only in the investigation data. '
        'The preface\'s research, unsolved and attribution lists end with ". . ." and are partial by Knuth\'s own statement."""',
    ]
    if P["toc_elsewhere"]:
        lines.insert(-3, "toc_locates = [" + ", ".join(
            "{ section = %s, at = %s }" % (q(s), q(a)) for s, a in P["toc_elsewhere"]) + "]  # from this work's contents page")
    (unit_dir / f"{sec}.toml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (root / INV / "data" / f"{work}-structure.json").write_text(
        json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return {"work": work, "exercises": len(nums), "gaps": len(gaps), "algorithms": len(alg_items),
            "figures": len(figs), "research": [(e["n"], e["rating"]) for e in research]}


def linked(root, uid, field):
    """Concept ids whose `field` cites the unit or one of its items (inventory/concepts/)."""
    import tomllib
    out = []
    for f in sorted((root / "inventory" / "concepts").glob("*.toml")):
        d = tomllib.loads(f.read_text(encoding="utf-8"))
        if any(x == uid or x.startswith(uid + ":") for x in d.get(field, [])):
            out.append(d["id"])
    return out


def volumes(scratch, root):
    allrows = []
    for v in ("v1", "v2", "v3"):
        with open(scratch / f"{v}-appc.tsv", encoding="utf-8") as fh:
            allrows += list(csv.DictReader(fh, delimiter="\t"))
    with open(root / INV / "data" / "appc-index.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["work", "kind", "section", "label", "item", "pages", "standing", "evidence"])
        for r in allrows:
            w.writerow([r["work"], r["kind"], r["section"], r["label"], item_id(r), r["pages"],
                        "observed", REG[r["work"]]])
    by = {}
    for r in allrows:
        by.setdefault((r["work"], r["section"]), []).append(r)
    for (work, sec), rows in sorted(by.items()):
        d = root / "inventory" / "units" / work
        d.mkdir(parents=True, exist_ok=True)
        groups = {"algorithms": ("algorithm",), "programs": ("program", "subroutine", "coroutine"),
                  "theorems": ("theorem", "lemma", "corollary", "law", "definition")}
        lines = [f'id = {q(work + ":" + sec)}', f'work = {q(work)}', f'section = {q(sec)}',
                 'title = "unknown"  # the index sheet names items, not sections',
                 'parent = "unknown"', 'pages = "unknown"',
                 'editions = ["unknown (the sheet is undated; registry Last-Modified 2011-01-07)"]',
                 'incorporated_into = ""']
        for field, kinds in groups.items():
            items = [r for r in rows if r["kind"] in kinds]
            lines.append(f"{field} = [")
            lines.append(",\n".join(
                "  { id = %s, label = %s, page = %s, standing = \"observed\", evidence = %s }"
                % (q(item_id(r)), q(f"{r['kind'].capitalize()} {r['section']}{r['label']}"),
                   q(r["pages"]), q(f"{REG[work]} (Appendix C index)")) for r in items))
            lines.append("]")
        lines += ['exercises = { count = "unknown", ranges = [] }', "defines = []", "uses = []",
                  "cross_refs = []", 'standing = "observed"', f"evidence = [{q(REG[work])}]",
                  'notes = """Item list from Knuth\'s "Index to Algorithms and Theorems" for this volume. '
                  'Every algorithm, program and theorem the index names for this section is listed; items the index '
                  'omits (and the section title and span) are unknown from this source."""']
        (d / f"{sec}.toml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(allrows), len(by)


def item_id(r):
    prefix = {"algorithm": "alg", "program": "prog", "theorem": "thm", "lemma": "lemma",
              "corollary": "cor", "law": "law", "definition": "def", "subroutine": "sub",
              "coroutine": "corout"}.get(r["kind"], r["kind"])
    return f"{r['work']}:{r['section']}:{prefix}-{r['label']}"


if __name__ == "__main__":
    scratch, root = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    (root / INV / "data").mkdir(parents=True, exist_ok=True)
    for w in ("pf8a", "pf9b"):
        print(prefascicle(scratch, root, w))
    print("index entries, sections:", volumes(scratch, root))

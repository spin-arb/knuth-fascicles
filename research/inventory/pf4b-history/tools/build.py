#!/usr/bin/env python3
"""Write inventory/units/pf4b/7.2.1.7.toml and its exercise sidecar from data/structure.json.

Locators and cross-references come from structure.json (tools/structure.py); the concept links in
`uses` are a fixed list recorded with their page evidence in LOG.md. No running text of
the draft is written. Usage: build.py STRUCTURE.json OUT_DIR
"""
import json
import os
import sys
import tomllib

SRC = "sources/registry.tsv:fasc4b.ps.gz"
U = "pf4b:7.2.1.7"
HEAD_TITLES = {"The work of N": "The work of Nārāyaṇa", "7.2.1.7. History and further references.": "7.2.1.7. History and further references"}
CREDIT = {2, 8, 10, 17, 20, 26, 27}       # preface p.iv: who deserves credit?
UNRESOLVED = {6}                          # preface p.iv: answer poses two unresolved historical problems
USES = ["de-bruijn-cycle", "plain-changes", "combination", "multiset-combination", "set-partition",
        "stirling-subset-number", "integer-partition", "catalan-number", "nested-parentheses",
        "restricted-growth-string"]

def q(s):
    return json.dumps(s, ensure_ascii=False)


def level(r):
    return int(r.lstrip("HM"))


def unit(st):
    ex = st["exercises"]
    heads = ["  { title = %s, page = %s, level = 1, evidence = %s }" % (
        q(HEAD_TITLES.get(h["head"], h["head"].rstrip("."))), q(str(h["page"])), q("%s run-in heading p.%d" % (SRC, h["page"])))
        for h in st["run_in_heads"]]
    heads.append('  { title = "Exercises", page = %s, level = 1, evidence = %s }' % (
        q(str(st["exercise_pages"][0])), q("%s exercises begin p.%d" % (SRC, st["exercise_pages"][0]))))
    n = st["answer_algorithms"]["N"]
    figs = ['  { id = "%s:fig-%s", page = "%s", region = "main" }' % (U, k, v) for k, v in sorted(st["figures"].items(), key=lambda x: int(x[0]))]
    tabs = ['  { id = "%s:table-%s", page = "%s" }' % (U, k, v) for k, v in sorted(st["tables"].items(), key=lambda x: int(x[0]))]
    rl = ["%d [%s]" % (e["n"], e["rating"]) for e in ex if level(e["rating"]) >= 40]
    neq = max(map(int, st["equations"]))
    L = ['id = "%s"' % U, 'work = "pf4b"', 'section = "7.2.1.7"', 'title = "History and further references"',
         'parent = "pf4b:7.2.1"',
         'pages = "%d-%d"' % (st["text_pages"][0], st["text_pages"][1]),
         'exercise_pages = "%d-%d"' % tuple(st["exercise_pages"]),
         'answer_pages = "%d-%d"' % tuple(st["answer_pages"]),
         'index_pages = "%d-%d"' % tuple(st["index_pages"]),
         'editions = ["pf4b pre-fascicle 4b, zeroth printing (revision 7), 28 October 2005 (title verso; copyright 2004; preface dated 12 October 2004)"]',
         'incorporated_into = "v4a:7.2.1.7"  # provisional; basis: title page \'A draft of Section 7.2.1.7\', section-number match, and Volume 4 Fascicle 4 (2006) covering 7.2.1.6-7.2.1.7 (frontier/surface.tsv); Volume 4A pagination not established',
         "subsections = [", ",\n".join(heads), "]",
         "algorithms = [",
         '  { id = "%s:alg-N", label = "Algorithm N", page = "%d", steps = "%s", region = "answers", answer = %d, note = "untitled, stated in the answer; compositions of n into parts at most q (exercise 16, credited in its statement to Narayana Pandita, 1356)", standing = "observed", evidence = "%s p.%d" }' % (
             U, n["first_page"], ", ".join(n["steps"]), n["answer"], SRC, n["first_page"]),
         "]", "programs = []", "theorems = []",
         "figures = [", ",\n".join(figs), "]",
         "tables = [", ",\n".join(tabs), "]",
         'exercises = { count = %d, ranges = ["1-%d"], numbering_gaps = 0, recommended = %d, research_level = [%s], sidecar = "inventory/units/pf4b/7.2.1.7.exercises.tsv" }' % (
             len(ex), len(ex), sum(e["recommended"] for e in ex), ", ".join(q(x) for x in rl)),
         'equations = { count = %d, ranges = ["1-%d"], note = "displayed equation numbers (1)-(%d) in the main text, located by page in research/inventory/pf4b-history/data/structure.json" }' % (neq, neq, neq),
         "defines = []",
         "uses = [%s]" % ", ".join(q(x) for x in USES),
         "cross_refs = [%s]" % ", ".join(q(x) for x in st["cross_refs"]),
         'standing = "observed"',
         'evidence = ["%s", "rendering and extraction method: research/inventory/pf4b-history/LOG.md"]' % SRC,
         'notes = """Located from the freely available pre-fascicle 4b on Knuth\'s site; every page is this draft\'s own pagination (printed page = PDF page - 5 for pages 0-37), not Volume 4A\'s or Fascicle 4\'s. The title page calls the draft \'History of combinatorial generation\'; the section heading and running heads read \'History and further references\'. A historical survey: it names no algorithm of its own in the text (the one lettered algorithm, N, is in answer 16), and its run-in paragraphs trace n-tuples, permutations, combinations, set and integer partitions and trees from early sources to after 1950. Figures are numbered 44-47 (no Fig. 43 appears in this draft); the unnumbered displays of hexagram and meter lists are counted only where equation-numbered. defines is empty: the section introduces no concept not already recorded; uses lists recorded concepts whose history the text discusses (pages in LOG.md)."""',
         ""]
    text = "\n".join(L)
    tomllib.loads(text)
    return text


def sidecar(st):
    ans = {int(k): v for k, v in st["answers"].items()}
    rows = ["item\tn\tpage\trating\tlevel\trecommended\tanswer_page\tresearch_level\tknuth_lists\topen_markers\tstanding\tevidence"]
    for e in st["exercises"]:
        n = e["n"]
        kl = "credit query (preface p.iv)" if n in CREDIT else ("unresolved historical problems posed in the answer (preface p.iv)" if n in UNRESOLVED else "")
        a = ans.get(n)
        rows.append("\t".join([f"{U}:ex-{n}", str(n), str(e["page"]), e["rating"], str(level(e["rating"])),
                               str(e["recommended"]).lower(), str(a) if a is not None else "none printed",
                               str(level(e["rating"]) >= 40).lower(), kl, "", "observed",
                               f"{SRC} p.{e['page']}" + (f"; answer p.{a}" if a is not None else "")]))
    return "\n".join(rows) + "\n"


def main():
    st = json.load(open(sys.argv[1]))
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "7.2.1.7.toml"), "w").write(unit(st))
    open(os.path.join(out, "7.2.1.7.exercises.tsv"), "w").write(sidecar(st))


if __name__ == "__main__":
    main()

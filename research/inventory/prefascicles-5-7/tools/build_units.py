#!/usr/bin/env python3
"""Unit records and exercise sidecars for pre-fascicles 5a, 5b, 5c, 6a, 7a.

Inputs (in SCRATCH, all derived locally from the pinned PostScript, see ../LOG.md):
  pf<w>.json      initial-research-surface/tools/prefascicle.py structure (folios, regions,
                  exercises, answers, titled algorithms, figures, tables, references)
  heads<w>.tsv    tools/subheads.py run-in subsection headings
  blocks<w>.json  tools/stepblocks.py step blocks in every region
  bold<w>.tsv     tools/psbold.py bold runs (theorem, lemma, corollary, definition labels)
  fasc<w>.raw.txt pdftotext -raw (variant names such as C$, L', C+)
Everything Knuth's preface or contents page states (preface lists, contents entries,
section statements) is entered in WORKS below with its page, transcribing only numbers,
Knuth's own short names and headings.

Usage: build_units.py SCRATCH REPO_ROOT
"""
import csv, json, pathlib, re, sys

INV = "research/inventory/prefascicles-5-7"

def q(s):
    return json.dumps(str(s), ensure_ascii=False)

def arr(xs):
    xs = list(xs)
    return "[" + ", ".join(xs) + "]"

def nums(spec):
    out = []
    spec = re.sub(r"\([^)]*\)", "", spec)  # parts such as 137(b,c,d) count as the exercise
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        part = re.sub(r"\(.*\)", "", part)
        if "-" in part:
            a, b = part.split("-")
            out += list(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    return out

WORKS = {
    "pf5a": dict(
        file="fasc5a.ps.gz", sec="mpr", title="Mathematical Preliminaries Redux", parent="",
        printing="alpha-test pre-fascicle dated September 11, 2019 (title page)",
        pages="1-12", exercise_pages="12-26", answer_pages="27-50 (opening page unnumbered; next folio 28)",
        incorporated="v4f5:mpr",
        incorporated_basis="preface p.iii: material 'that I plan to include at the beginning of Volume 4B'; p.v: Volume 4B 'begins with a special section entitled Mathematical Preliminaries Redux', abbreviated MPR. The fascicle-5 identifier is by date and title match (provisional).",
        research="", unsolved="", credit="6, 8, 9, 19, 32, 33, 38, 73, 88, 96, 131", credited={},
        lists_partial=False, preface_pages="iii-v",
        unnumbered_note="An unnumbered section; Knuth's abbreviation for it is MPR (p.v). The section id 'mpr' is ours."),
    "pf5b": dict(
        file="fasc5b.ps.gz", sec="7.2.2", title="Backtrack programming", parent="7.2",
        printing="alpha-test pre-fascicle dated September 11, 2019 (title page)",
        pages="1-27", exercise_pages="27-35", answer_pages="36-53",
        incorporated="v4f5:7.2.2",
        incorporated_basis="preface p.iii: 'this portion of fascicle 5 previews the opening pages of Section 7.2.2', entitled 'Backtrack programming'.",
        research="15", unsolved="7, 9, 46, 48", credit="29, 32, 36(b), 38, 47, 52, 53, 61, 62, 63, 67, 75-78",
        credited={}, lists_partial=True, preface_pages="iii-v"),
    "pf5c": dict(
        file="fasc5c.ps.gz", sec="7.2.2.1", title="Dancing links", parent="7.2.2",
        printing="alpha-test pre-fascicle dated September 11, 2019 (title page)",
        pages="1-60", exercise_pages="60-119", answer_pages="120-255",
        incorporated="v4f5:7.2.2.1",
        incorporated_basis="preface p.iii: 'this portion of fascicle 5 previews Section 7.2.2.1', entitled 'Dancing links'.",
        research="37, 56, 73, 183, 190, 351, 417",
        unsolved="38, 39(a), 64, 67, 108, 110, 144, 152, 156, 173, 215, 228, 247, 260, 262, 309, 323, 331, 346, 358, 369, 372, 374, 381, 408, 411, 414, 416, 425, 428, 445",
        credit="1, 2, 4, 19, 20, 21, 22, 23, 24, 26, 27, 28, 29, 30, 32, 34, 36, 54, 62, 66, 68, 69, 71, 83, 84, 85, 94, 95, 96, 97, 98, 99, 100, 109, 114, 117, 118, 125, 137(b,c,d), 140, 141(b), 142, 144, 145, 146, 147, 148, 152, 157, 158, 160, 162, 169, 170, 171, 175, 176, 177, 178, 184, 185, 187, 188, 191, 197, 201, 207, 212, 217, 249, 273, 275, 278, 280, 289, 294, 300, 301, 303(d), 307, 308, 309, 310, 311, 313, 317, 319, 320, 321, 328, 329, 330, 331, 339, 342, 346(a,b,c), 362, 363, 364, 365, 366, 367, 370, 371, 373, 376, 381, 383, 384, 386, 387, 392, 393, 394, 395, 401, 405, 411, 413, 424, 427, 429, 434, 438, 442, 443, 444, 445, 446, 448, 449",
        credited={"answers:Pemantle/Pittel/Randall/Katz": "39, 262, 394"},
        lists_partial=False, preface_pages="iii-iv"),
    "pf6a": dict(
        file="fasc6a.ps.gz", sec="7.2.2.2", title="Satisfiability", parent="7.2.2",
        printing="alpha-test pre-fascicle dated September 23, 2015 (title page)",
        pages="1-132", exercise_pages="133-184", answer_pages="185-291",
        incorporated="v4f6:7.2.2.2",
        incorporated_basis="preface p.iii: 'this long pre-fascicle contains Section 7.2.2.2'; contents p.viii. The fascicle-6 identifier is by section number and date (provisional).",
        research="5, 39, 112, 193, 194, 236, 283, 516",
        unsolved="18, 19, 68, 84, 105(c,e), 111, 132, 183, 194, 204, 205, 316, 335, 351, 360, 365, 372, 397, 409(c), 476, 480, 486, 487, 488, 501, 511, 515",
        credit="18, 19, 20, 21, 22, 24, 29, 38(b), 62, 63, 65(b), 74, 84(c,d,e), 101, 108, 132, 133, 149, 151, 161, 162, 177, 180, 181, 188, 191, 204(b,c,d), 206, 207, 208, 220, 228, 229, 232, 239, 242, 252, 259, 270, 272, 273, 279, 280, 282, 300, 305, 310, 311, 312, 327, 328, 329, 334, 335, 336(b), 337, 343, 349, 357, 358, 361, 390, 396, 399(c), 404, 406, 410, 411, 414, 419, 423, 427, 432, 433, 435, 439, 462, 463, 464, 465, 470, 472, 473, 475(d,e,f,g), 476, 479, 495, 498",
        credited={"Heule": "170"}, extra_unsolved={"223": "preface p.iv: unsolved although rated 40"},
        lists_partial=True, preface_pages="iii-vi",
        contents_page="viii",
        contents=[("Example applications", "4"), ("Backtracking algorithms", "27"), ("Random clauses", "47"),
                  ("Resolution of clauses", "54"), ("Clause-learning algorithms", "60"),
                  ("Monte Carlo algorithms", "77"), ("The Local Lemma", "81"),
                  ("*Message-passing algorithms", "90"), ("*Preprocessing of clauses", "95"),
                  ("Encoding constraints into clauses", "97"), ("Unit propagation and forcing", "103"),
                  ("Symmetry breaking", "105"), ("Satisfiability-preserving maps", "107"),
                  ("One hundred test cases", "113"), ("Tuning the parameters", "124"),
                  ("Exploiting parallelism", "128"), ("History", "129"), ("Exercises", "133")],
        head_fixes={"26": "SAT examples—summary", "27": "Backtracking for SAT", "47": "Random satisfiability",
                    "51": "Analysis of random 2SAT", "60": "SAT solving via resolution",
                    "62": "Conflict driven clause learning", "69": "Certificates of unsatisfiability",
                    "107": "Satisfiability-preserving maps"},
        index_page="292",
        index_items=[("alg", "A′", "208-209"), ("alg", "E", "176"), ("alg", "F", "205"), ("alg", "K", "216-217"),
                     ("alg", "L′", "212"), ("alg", "P′", "241"), ("prog", "P′", "242"), ("alg", "R", "146"),
                     ("alg", "T", "249-250")],
        toc=[("7", "0"), ("7.2", "0"), ("7.2.1", "0"), ("7.2.2", "0"), ("7.2.2.1", "0")]),
    "pf7a": dict(
        file="fasc7a.ps.gz", sec="7.2.2.3", title="Constraint satisfaction", parent="7.2.2",
        printing="alpha-test pre-fascicle dated December 5, 2024 (title page)",
        pages="1-112", exercise_pages="113-157", answer_pages="158-261",
        incorporated="v4f7:7.2.2.3",
        incorporated_basis="preface p.iii: 'this portion of fascicle 7 previews Section 7.2.2.3', the first section of Volume 4C.",
        research="37, 48, 66, 81, 84, 96, 106, 119, 138, 147, 231, 474, 476",
        unsolved="36, 63, 90, 93, 94, 98(d), 104(e), 119, 134, 145, 155, 211, 227, 233, 277(b), 281, 296, 306(e,f), 351, 357, 390, 462, 475, 484",
        credit="27, 28, 29, 30, 31, 32, 34, 35, 36, 37, 39, 46, 47, 49, 50, 51, 52, 53, 54, 55, 56, 57, 59, 60, 61, 62, 68, 75, 88, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 107, 108, 110, 115, 116, 117, 118, 123, 126, 127, 128, 129, 132, 137(c), 138, 143, 146, 155, 158, 164, 165, 166, 169, 173, 187, 189, 190, 200, 205, 212, 216, 217, 222, 223, 226, 241, 248, 255, 256, 257, 258, 265, 277, 280, 284, 285, 286, 287, 288, 290, 291, 306, 328, 351, 359, 371, 379, 383, 385, 387, 388, 390, 392, 399, 400, 401, 402, 403, 404, 407, 408, 410, 411, 412, 413, 421, 422, 423, 438, 439, 441, 444, 446, 447, 452, 453, 454(a), 456, 457, 464, 469, 475, 480, 481, 482, 483, 484",
        credited={"Ira Gessel": "25", "Nikolai Beluhov": "117"},
        lists_partial=False, preface_pages="iii-xi",
        contents_page="xii-xiii",
        contents=[("Related models", "2"), ("*Statistical mechanics", "4"), ("A simple example", "6"),
                  ("Automating automobiles", "7"), ("Line labeling in computer vision", "9"),
                  ("Graph labeling", "16"), ("*Graceful digraphs", "24"), ("Graph embedding", "28"),
                  ("*Supplemental labels and graphs", "35"), ("Special cases of subgraph isomorphism", "37"),
                  ("Solving a CSP", "38"), ("Translating CSP to SAT", "39"),
                  ("SAT encodings of general relations", "46"), ("Consistency", "48"), ("Efficiency", "54"),
                  ("Representing the domains", "56"), ("*Dancing cells", "61"),
                  ("*Dynamic variable ordering heuristics", "65"), ("*Maintaining XCC supports", "69"),
                  ("Performance on benchmarks", "73"), ("*Sparse-set methods for MCC problems", "76"),
                  ("Tractable families of CSPs", "79"), ("Implicational constraints", "80"),
                  ("Max-closed constraints", "82"), ("CRC constraints", "84"), ("Polymorphisms", "86"),
                  ("The indicator problem", "87"), ("NP-complete families of CSPs", "90"),
                  ("*Polarities and clones", "92"), ("*The dichotomy theorem", "96"),
                  ("*Exploiting a polymorphism", "99"), ("*Visiting all solutions", "106"),
                  ("A brief history", "107"), ("For further reading", "111"), ("Exercises", "113")],
        index_page="262",
        index_items=[("alg", "C+", "227"), ("alg", "O+", "233")],
        page_overrides={"B": "227-228"},  # the draft's index p.262; the step list starts on p.228
        toc=[("7", "4A.1"), ("7.2", "4A.281"), ("7.2.1", "4A.281"), ("7.2.2", "4B.30"),
             ("7.2.2.1", "4B.65"), ("7.2.2.2", "4B.185")]),
}

# Items printed in pf7a's preface as foretastes of later sections (pp.vi-xi), listed in its own
# Index to Algorithms and Theorems (p.262) under those sections.
FORETASTES = {
    "7.4.1.2": dict(title="Depth-first search", title_basis="p.vi-vii: 'Section 7.4.1.2 (“Depth-first search”), according to present plans'",
                    pages="vi-ix", parent="7.4.1",
                    items=[("lemma", "S", "vii"), ("cor", "S", "vii"), ("thm", "T", "viii"), ("alg", "T", "viii-ix")],
                    alg_title="Strong components", note="Knuth adds that more details are in pre-fascicle 12a (fasc12a.ps.gz), not pinned here."),
    "7.5.1": dict(title="Bipartite matching", title_basis="p.ix: 'Section 7.5.1 (“Bipartite matching”), according to present plans'",
                  pages="ix-xi", parent="7.5",
                  items=[("alg", "H", "x-xi"), ("thm", "H", "xi"), ("cor", "K", "xi")],
                  alg_title="Maximum bipartite matching", note=""),
}

PREFIX = {"Theorem": "thm", "Lemma": "lemma", "Corollary": "cor", "Definition": "def"}


def load(scratch, w):
    f = w[2:]
    d = json.load(open(scratch / f"pf{f}.json", encoding="utf-8"))
    blocks = json.load(open(scratch / f"blocks{f}.json", encoding="utf-8"))
    heads = list(csv.DictReader(open(scratch / f"heads{f}.tsv", encoding="utf-8"), delimiter="\t"))
    bold = [l.rstrip("\n").split("\t") for l in open(scratch / f"bold{f}.tsv", encoding="utf-8")]
    raw = open(scratch / f"fasc{f}.raw.txt", encoding="utf-8").read().split("\f")
    return d, blocks, heads, bold, raw


def variant_mentions(raw, fol, sec, known):
    """First page of every 'Algorithm L<suffix>' of this section not already located by steps."""
    out = {}
    for i, t in enumerate(raw, 1):
        page, region = fol.get(i, ("unknown", "unknown"))
        if region == "index":
            continue
        for m in re.finditer(r"Algorithms? ((?:\d+(?:\.\d+)*)?)([A-Z])(\$|\+|′|0(?![\d.])|\*)?(?![a-z])",
                             t.replace("\n", " ")):
            if m.group(1) and m.group(1) != sec:
                continue
            lab = m.group(2) + (m.group(3) or "").replace("0", "′")
            if not re.match(r"^\d+$", page):
                continue  # preface foretastes of other sections are separate units
            if lab not in known and lab not in out:
                out[lab] = (page, region)
    return out


def build(scratch, root, w):
    P = WORKS[w]
    d, blocks, heads, bold, raw = load(scratch, w)
    sec, ev = P["sec"], f"sources/registry.tsv:{P['file']}"
    uid = f"{w}:{sec}"
    fol = {p["pdf_page"]: (p["page"], p["region"]) for p in d["pages"]}
    unit_dir = root / "inventory" / "units" / w
    unit_dir.mkdir(parents=True, exist_ok=True)

    # --- subsections
    subs = []
    if P.get("contents"):
        for t, p in P["contents"]:
            subs.append((t, p, 1, f"contents p.{P['contents_page']}"))
    fixes = P.get("head_fixes", {})
    contents_titles = {t.lstrip("*").lower() for t, _ in P.get("contents", [])}
    for h in heads:
        if h["region"] != "front" or not re.match(r"^\d+$", h["page"]):
            continue
        t = h["heading"].replace(" [spacing unrecovered]", "").rstrip(".")
        if h["page"] in fixes:
            t = fixes[h["page"]]
        if h["heading"].endswith("[spacing unrecovered]") and h["page"] not in fixes and P.get("contents"):
            # recovered from the contents page instead
            continue
        if t.startswith("Transformation") or t.startswith("Definition"):
            continue
        if P.get("contents"):
            if t.lstrip("*").lower() in contents_titles:
                continue
            if w == "pf7a":
                continue  # pf7a's contents lists every run-in heading of the main text
        subs.append((t, h["page"], 2 if P.get("contents") else 1, f"run-in heading p.{h['page']}"))
    subs.sort(key=lambda s: (int(s[1]), s[2]))
    if not P.get("contents"):
        subs.append(("Exercises", P["exercise_pages"].split("-")[0], 1, f"exercises begin p.{P['exercise_pages'].split('-')[0]}"))

    # --- algorithms: titled headers (main text) merged with step blocks (all regions)
    titled = {}
    for a in d["algorithms"]:
        if a["region"] == "answers" or not re.match(r"^\d+$", a["page"]):
            continue
        titled.setdefault(a["label"], a)
    algs, seen = [], set()
    for b in blocks:
        if not b["complete_from_1"] or len(b["steps"]) < 2 or b["region"] in ("index",):
            continue
        if not re.match(r"^\d+$", b["first_page"]):
            continue  # preface foretastes are separate units
        lab = b["label"]
        key = (lab, b["region"] if b["region"] != "front" else "front")
        if lab in seen and b["region"] == "front":
            continue
        a = titled.get(lab) if b["region"] == "front" else None
        title = a["title"].strip() if a else "untitled (stated within an exercise or answer)"
        page = a["page"] if a else b["first_page"]
        span = page if b["last_page"] == page else f"{page}-{b['last_page']}"
        if lab in P.get("page_overrides", {}):
            span = P["page_overrides"][lab]
        steps = ", ".join(f"{lab[0]}{s['n']}*" if s.get("star") else f"{lab}{s['n']}" for s in b["steps"])
        algs.append(dict(label=lab, title=title, page=span, steps=steps, region=b["region"],
                         standing="observed", evidence=f"{ev} p.{span}"))
        seen.add(lab)
    for lab, a in titled.items():
        if lab not in seen:
            algs.append(dict(label=lab, title=a["title"].strip(), page=a["page"],
                             steps=", ".join(s["step"] for s in a["steps"]) or "unknown", region="front",
                             standing="observed", evidence=f"{ev} p.{a['page']}"))
            seen.add(lab)
    for kind, lab, pages in P.get("index_items", []):
        if kind == "alg" and lab not in seen:
            algs.append(dict(label=lab, title="untitled (listed in the draft's Index to Algorithms and Theorems)",
                             page=pages, steps="unknown", region="answers" if int(pages.split("-")[0]) >= int(P["answer_pages"].split("-")[0]) else "exercises",
                             standing="observed", evidence=f"{ev} p.{P['index_page']} (Index to Algorithms and Theorems)"))
            seen.add(lab)
    for lab, (page, region) in variant_mentions(raw, fol, sec, seen).items():
        algs.append(dict(label=lab, title="variant named in the text; no step list of its own located",
                         page=page, steps="unknown", region=region, standing="observed",
                         evidence=f"{ev} p.{page} (first mention)"))
        seen.add(lab)

    def alg_line(a):
        aid = f"{uid}:alg-{a['label']}" if a["region"] == "front" or not any(
            x["label"] == a["label"] and x is not a and x["region"] == "front" for x in algs) else f"{uid}:alg-{a['label']}@{a['page']}"
        extra = "" if a["region"] == "front" else f", region = {q(a['region'])}"
        return ("  { id = %s, label = %s, page = %s, steps = %s%s, standing = %s, evidence = %s }"
                % (q(aid), q(f"Algorithm {a['label']} ({a['title']})" if not a["title"].startswith(("untitled", "variant")) else f"Algorithm {a['label']}"),
                   q(a["page"]), q(a["steps"]), extra + ("" if not a["title"].startswith(("untitled", "variant")) else f", note = {q(a['title'])}"),
                   q(a["standing"]), q(a["evidence"])))

    # --- theorems, lemmas, corollaries, definitions (bold labels in the main text)
    thms = []
    for row in bold:
        if len(row) < 2:
            continue
        m = re.match(r"^(Theorem|Lemma|Corollary|Definition)([A-Z][+′']?)\.?$", row[1].strip())
        if not m:
            continue
        page, region = fol.get(int(row[0]), ("unknown", "unknown"))
        if not re.match(r"^\d+$", page):
            continue
        thms.append((PREFIX[m.group(1)], m.group(1), m.group(2), page, region))
    thm_lines = ["  { id = %s, label = %s, page = %s, standing = \"observed\", evidence = %s }"
                 % (q(f"{uid}:{p}-{l}"), q(f"{k} {l}"), q(pg), q(f"{ev} p.{pg}")) for p, k, l, pg, r in thms]
    for kind, lab, pages in P.get("index_items", []):
        if kind == "prog":
            thm_lines  # programs handled below

    # --- programs named in the draft (MMIX/pseudocode "Program" items from the index)
    progs = ["  { id = %s, label = %s, page = %s, standing = \"observed\", evidence = %s }"
             % (q(f"{uid}:prog-{lab}"), q(f"Program {lab}"), q(pages), q(f"{ev} p.{P['index_page']} (Index to Algorithms and Theorems)"))
             for kind, lab, pages in P.get("index_items", []) if kind == "prog"]

    # --- figures and tables (main text and exercises)
    seenf, figs = set(), []
    for f in d["figures"]:
        if f["n"] in seenf or f["region"] in ("answers", "index") or not re.match(r"^\d+$", str(f["page"])):
            continue
        seenf.add(f["n"])
        figs.append("  { id = %s, page = %s, region = %s }" % (q(f"{uid}:fig-{f['n']}"), q(f["page"]), q(f["region"])))
    seent, tabs = set(), []
    for t in d["tables"]:
        if t["n"] in seent or t["region"] in ("answers", "index"):
            continue
        seent.add(t["n"])
        tabs.append("  { id = %s, page = %s }" % (q(f"{uid}:table-{t['n']}"), q(t["page"])))

    # --- exercises sidecar
    ans = {}
    for a in d["answers"]:
        if "n" in a:
            ans.setdefault(a["n"], a["page"])
    opens = {}
    for m in d["open_markers"]:
        opens.setdefault((m["region"], m["n"]), set()).add(m["marker"])
    lists = {"preface:research-problem": nums(P["research"]), "preface:unsolved-question-in-answer": nums(P["unsolved"]),
             "preface:attribution-wanted": nums(P["credit"])}
    for who, ns in P["credited"].items():
        lists[f"preface:credited-unpublished:{who}"] = nums(ns)
    for n, why in P.get("extra_unsolved", {}).items():
        lists.setdefault("preface:unsolved-not-research-rated", []).append(int(n))
    # three located methods, merged: prefascicle.py line grouping, ex_heads.py word scan,
    # and a layout-text scan; a number counts once, at its first located head
    f = w[2:]
    words = json.load(open(scratch / f"exh{f}.json", encoding="utf-8"))
    layout = open(scratch / f"fasc{f}.layout.txt", encoding="utf-8").read().split("\f")
    lay = []
    first = min((e for e in d["exercises"] if e["n"] != 999), key=lambda e: e["n"])["page"]
    for i, t in enumerate(layout, 1):
        page, region = fol.get(i, ("unknown", "unknown"))
        if region != "exercises" and page != first:
            continue  # the exercises can begin part-way down the last text page
        for line in t.splitlines():
            m = re.match(r"^\s*(x\s+)?(\d{1,3})\.\s*\[\s*(HM|M)?\s*(\d{2})\s*\]", line)
            if m:
                lay.append({"n": int(m.group(2)), "page": page, "rating": (m.group(3) or "") + m.group(4),
                            "level": int(m.group(4)), "math": m.group(3) or "", "recommended": bool(m.group(1))})
    merged = {}
    for src in (d["exercises"], words, lay):
        for e in src:
            if e["n"] == 999 or not re.match(r"^\d+$", str(e["page"])):
                continue  # 999 is Knuth's placeholder number
            if e["n"] not in merged:
                merged[e["n"]] = dict(e)
            elif e["recommended"] and merged[e["n"]]["page"] == e["page"]:
                merged[e["n"]]["recommended"] = True
    exs = [merged[n] for n in sorted(merged)]
    cols = ["item", "n", "page", "rating", "level", "recommended", "answer_page", "research_level",
            "knuth_lists", "open_markers", "standing", "evidence"]
    with open(unit_dir / f"{sec}.exercises.tsv", "w", encoding="utf-8", newline="") as fh:
        wr = csv.writer(fh, delimiter="\t", lineterminator="\n")
        wr.writerow(cols)
        for e in exs:
            n = e["n"]
            ls = [k for k, v in lists.items() if n in v]
            om = sorted(opens.get(("exercises", n), set()) | opens.get(("answers", n), set()))
            wr.writerow([f"{uid}:ex-{n}", n, e["page"], e["rating"], e["level"],
                         "true" if e["recommended"] else "false", ans.get(n, "none found"),
                         "true" if e["level"] >= 46 else ("project" if e["level"] >= 40 else "false"),
                         ";".join(ls), ";".join(om), "observed",
                         f"{ev} p.{e['page']}" + (f"; answer p.{ans[n]}" if n in ans else "")])
    ns = [e["n"] for e in exs]
    gaps = sorted(set(range(1, max(ns) + 1)) - set(ns)) if ns else []
    research = [e for e in exs if e["level"] >= 40]
    unrated_research = [n for n in nums(P["research"]) if n not in {e["n"] for e in exs if e["level"] >= 46}]

    # --- cross references to other sections (main text, exercises and answers)
    refs = sorted({(r["kind"], r["target"]) for r in d["refs"]})
    xrefs = []
    for k, t in refs:
        if k == "exercise" and "." not in t.split("-")[0]:
            continue
        if k in ("section", "algorithm", "theorem") and (t == sec or t.startswith(sec) and k != "section" and t[len(sec):].isalpha()):
            continue
        xrefs.append(q(f"{k} {t}"))

    # --- concepts already recorded under Knuth's identifier of an algorithm printed here
    concepts = []
    cdir = root / "inventory" / "concepts"
    for a in algs:
        if a["region"] != "front" or sec == "mpr":
            continue
        cid = "algorithm-" + sec.replace(".", "-") + a["label"].lower().replace("$", "-dollar").replace("+", "-plus").replace("′", "-prime")
        if (cdir / f"{cid}.toml").exists():
            concepts.append(q(cid))

    inc_comment = P["incorporated_basis"].replace('"', "'")
    lines = [
        f"id = {q(uid)}", f"work = {q(w)}", f"section = {q(sec)}", f"title = {q(P['title'])}",
        f"parent = {q(w + ':' + P['parent']) if P['parent'] else q('')}",
        f"pages = {q(P['pages'])}", f"exercise_pages = {q(P['exercise_pages'])}", f"answer_pages = {q(P['answer_pages'])}",
        f"editions = [{q(w + ' ' + P['printing'])}]",
        f"incorporated_into = {q(P['incorporated'])}  # provisional; basis: {inc_comment}",
        "subsections = [",
        ",\n".join("  { title = %s, page = %s, level = %d, evidence = %s }" % (q(t), q(p), lv, q(f"{ev} {e}"))
                   for t, p, lv, e in subs), "]",
        "algorithms = [", ",\n".join(alg_line(a) for a in algs), "]",
        "programs = [", ",\n".join(progs), "]",
        "theorems = [", ",\n".join(thm_lines), "]",
        "figures = [", ",\n".join(figs), "]",
        "tables = [", ",\n".join(tabs), "]",
        "exercises = { count = %d, ranges = [%s], numbering_gaps = %d, recommended = %d, research_level = [%s], sidecar = %s }"
        % (len(ns), q(f"1-{max(ns)}") if ns else "", len(gaps), sum(e["recommended"] for e in exs),
           ", ".join(q(f"{e['n']} [{e['rating']}]") for e in research), q(f"inventory/units/{w}/{sec}.exercises.tsv")),
        f"defines = {arr(concepts)}  # existing concept records named by Knuth's identifier of an algorithm printed here",
        "uses = []  # not yet linked",
        f"cross_refs = {arr(xrefs)}",
    ]
    if P.get("toc"):
        lines.append("toc_locates = [" + ", ".join("{ section = %s, at = %s }" % (q(s), q(a)) for s, a in P["toc"])
                     + f"]  # from this work's contents page (p.{P['contents_page']}); '0' is Knuth's placeholder")
    lines += [
        'standing = "observed"',
        f"evidence = [{q(ev)}, {q('rendering and extraction method: ' + INV + '/LOG.md')}]",
        'notes = """' + " ".join(filter(None, [
            "Located from the freely available alpha-test pre-fascicle on Knuth's site; every page is this draft's own pagination, not the published fascicle's.",
            P.get("unnumbered_note", ""),
            f"Exercise numbers 1-{max(ns)} have {len(gaps)} numbers absent from the extraction (sidecar lists those present)." if ns and gaps else "",
            ("Preface lists (pp.%s) end with '. . .' and are partial by Knuth's own statement." % P["preface_pages"]) if P["lists_partial"] else "",
            ("Preface research-problem numbers without a 46+ rating in this printing: %s." % ", ".join(map(str, unrated_research))) if unrated_research else "",
            "Algorithms stated inside exercises or answers carry region and are located by their step lists; titles are recorded only where Knuth prints one.",
        ])) + '"""',
    ]
    (unit_dir / f"{sec}.toml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return dict(work=w, subsections=len(subs), algorithms=len(algs), theorems=len(thm_lines), programs=len(progs),
                figures=len(figs), tables=len(tabs), exercises=len(ns), gaps=len(gaps), research=len(research),
                xrefs=len(xrefs), defines=len(concepts))


def foretastes(root):
    ev = "sources/registry.tsv:fasc7a.ps.gz"
    out = []
    for sec, F in FORETASTES.items():
        uid = f"pf7a:{sec}"
        items = {"alg": [], "thm": []}
        for kind, lab, pg in F["items"]:
            if kind == "alg":
                items["alg"].append("  { id = %s, label = %s, page = %s, steps = \"see step list\", standing = \"observed\", evidence = %s }"
                                    % (q(f"{uid}:alg-{lab}"), q(f"Algorithm {lab} ({F['alg_title']})"), q(pg), q(f"{ev} p.{pg}; Index to Algorithms and Theorems p.262")))
            else:
                word = {"thm": "Theorem", "lemma": "Lemma", "cor": "Corollary"}[kind]
                items["thm"].append("  { id = %s, label = %s, page = %s, standing = \"observed\", evidence = %s }"
                                    % (q(f"{uid}:{kind}-{lab}"), q(f"{word} {lab}"), q(pg), q(f"{ev} p.{pg}; Index to Algorithms and Theorems p.262")))
        lines = [f"id = {q(uid)}", 'work = "pf7a"', f"section = {q(sec)}",
                 f"title = {q(F['title'])}  # planned title; {F['title_basis']}",
                 f"parent = {q('pf7a:' + F['parent'])}", f"pages = {q(F['pages'])}  # preface pages of pf7a",
                 'editions = ["pf7a alpha-test pre-fascicle dated December 5, 2024 (title page)"]',
                 'incorporated_into = "unknown"  # a foretaste printed in the preface of a draft of 7.2.2.3',
                 "algorithms = [", ",\n".join(items["alg"]), "]", "programs = []",
                 "theorems = [", ",\n".join(items["thm"]), "]",
                 'exercises = { count = "unknown", ranges = [] }', "defines = []", "uses = []",
                 'cross_refs = ["section 7.2.2.3"]', 'standing = "observed"',
                 f"evidence = [{q(ev)}, {q('rendering and extraction method: ' + INV + '/LOG.md')}]",
                 'notes = """Not the section itself: an excerpt Knuth prints in the preface of pre-fascicle 7a ("A foretaste of Section %s") because 7.2.2.3 refers forward to it. Pages are roman preface pages of pf7a. %s"""' % (sec, F["note"])]
        d = root / "inventory" / "units" / "pf7a"
        (d / f"{sec}.toml").write_text("\n".join(lines) + "\n", encoding="utf-8")
        out.append(uid)
    return out


if __name__ == "__main__":
    scratch, root = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    for w in WORKS:
        print(build(scratch, root, w))
    print(foretastes(root))

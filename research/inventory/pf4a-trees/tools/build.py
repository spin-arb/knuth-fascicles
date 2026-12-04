#!/usr/bin/env python3
"""Write the unit record, exercise sidecar and concept records for pf4a:7.2.1.6, after checking.

Checks (any failure aborts before writing):
  * every msc2020 code is in the pinned MSC_2020.csv (label copied into the facet evidence);
    every acm-ccs-2012 code is an rdf:about of the pinned CCS SKOS file (label path copied);
    every OEIS number has a fetched entry JSON (name copied); every wikidata/wikipedia facet is a
    binding of the pinned SPARQL response (data/wikidata-enwiki-titles-pf4a.json);
  * every relation target is one of these records or an existing concept file;
  * every "exercise N p.P" agrees with the located exercise heads, every "answer N p.P" lies in
    answer N's page span, every "eq. (N)" cited lies on or near the statement's page;
  * every page lies in the draft's range; the output parses as TOML.

Usage: build.py STRUCTURE.json RAW.txt MSC_CSV CCS_XML OEIS_DIR REPO_ROOT
"""
import csv
import json
import os
import re
import sys
import tomllib
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import concept_data as D  # noqa: E402

SRC = "sources/registry.tsv:fasc4a.ps.gz"
MSC_SHA = "f7c889354c20"
CCS_SHA = "49f791172553"
WD_FILE = "research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json"
EDITION = "pf4a pre-fascicle 4a, zeroth printing (revision 15), 28 October 2005 (title verso; copyright 2004)"


def q(s):
    return json.dumps(s, ensure_ascii=False)


def authorities(msc_csv, ccs_xml, oeis_dir, root):
    msc = {}
    with open(msc_csv, encoding="latin-1") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            msc[row["code"].strip('"')] = row["text"].strip('"')
    ns = {"rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#", "skos": "http://www.w3.org/2004/02/skos/core#"}
    tree = ET.parse(ccs_xml).getroot()
    lab, up = {}, {}
    for cpt in tree.findall("skos:Concept", ns):
        i = cpt.get("{%s}about" % ns["rdf"])
        lab[i] = cpt.find("skos:prefLabel", ns).text
        b = cpt.find("skos:broader", ns)
        if b is not None:
            up[i] = b.get("{%s}resource" % ns["rdf"])

    def path(i):
        out = []
        while i:
            out.append(lab[i])
            i = up.get(i)
        return " → ".join(reversed(out))
    oeis = {}
    for fn in os.listdir(oeis_dir):
        d = json.load(open(os.path.join(oeis_dir, fn)))
        d = d if isinstance(d, list) else d.get("results")
        oeis[fn[:7]] = d[0]["name"]
    wd = json.load(open(os.path.join(root, WD_FILE)))
    titles = {b["title"]["value"]: b["item"]["value"].rsplit("/", 1)[1] for b in wd["results"]["bindings"]}
    return msc, lab, path, oeis, titles


def facet_evidence(fc, msc, lab, path, oeis, titles):
    s, code = fc["scheme"], fc["code"]
    if s == "msc2020":
        if code not in msc:
            sys.exit("MSC code missing: " + code)
        return "code and label '%s' read in MSC_2020.csv (msc2020.org, sha256 %s…, 2026-12-04); match strength is a classification judgement" % (re.sub(r"\\\(|\\\)", "", msc[code]), MSC_SHA)
    if s == "acm-ccs-2012":
        if code not in lab:
            sys.exit("CCS code missing: " + code)
        return "concept '%s' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 %s…, 2026-12-04); match strength is a classification judgement" % (path(code), CCS_SHA)
    if s == "oeis":
        if code not in oeis:
            sys.exit("OEIS entry not fetched: " + code)
        return "entry name '%s' read at oeis.org (JSON, 2026-12-04); match strength is a classification judgement" % oeis[code][:120]
    if s == "wikidata":
        if code not in titles.values():
            sys.exit("QID not in pinned SPARQL response: " + code)
        t = [k for k, v in titles.items() if v == code][0]
        return "Wikidata item for the English Wikipedia article '%s' (Wikidata Query Service, %s); match strength is a classification judgement" % (t, WD_FILE)
    if s == "wikipedia":
        t = code[3:]
        if t not in titles:
            sys.exit("Wikipedia title not in pinned SPARQL response: " + t)
        return "article title confirmed as a sitelink of %s in %s; match strength is a classification judgement" % (titles[t], WD_FILE)
    sys.exit("unknown scheme " + s)


def check_citations(rec, st):
    ex = {e["n"]: e["page"] for e in st["exercises"]}
    ans = {int(k): v for k, v in st["answers"].items()}
    nums = sorted(ans)

    def span(n):
        i = nums.index(n)
        return ans[n], (ans[nums[i + 1]] if i + 1 < len(nums) else 75)
    errs = []
    for it in rec["content"]:
        blob = it["ev"]
        for m in re.finditer(r"exercises? ([\d, -]+?) p\.(\d+)(?:-(\d+))?", blob):
            ns = [int(x) for x in re.findall(r"\d+", m[1])]
            if "-" in m[1] and len(ns) == 2:
                ns = list(range(ns[0], ns[1] + 1))
            lo, hi = int(m[2]), int(m[3] or m[2])
            for n in ns:
                if not lo <= ex[n] <= hi:
                    errs.append("%s: exercise %d is on p.%d, cited p.%s" % (rec["id"], n, ex[n], m[2] + ("-" + m[3] if m[3] else "")))
        for m in re.finditer(r"answers? (\d+)(?:\([a-z,]+\))? pp?\.(\d+)", blob):
            n, p = int(m[1]), int(m[2])
            a, b = span(n)
            if not a <= p <= b:
                errs.append("%s: answer %d spans pp.%d-%d, cited p.%d" % (rec["id"], n, a, b, p))
        for m in re.finditer(r"eqs?\. \((\d+)\)(?:-\((\d+)\))?", blob):
            for n in range(int(m[1]), int(m[2] or m[1]) + 1):
                pe = st["equations"][str(n)]
                if abs(pe - it["p"]) > 2 and not re.search(r"p\.%d" % pe, blob):
                    errs.append("%s: eq. (%d) is on p.%d, statement at p.%d" % (rec["id"], n, pe, it["p"]))
        if not 0 <= it["p"] <= 75:
            errs.append("%s: page %s out of range" % (rec["id"], it["p"]))
    return errs


def concept_toml(rec, auth, existing):
    msc, lab, path, oeis, titles = auth
    lines = ["id = " + q(rec["id"]), "label = " + q(rec["label"]),
             "aliases = [" + ", ".join(q(a) for a in rec.get("aliases", [])) + "]",
             "type = " + q(rec["type"]), 'summary = """%s"""' % rec["summary"].replace("\\", "\\\\"),
             "defined_in = [%s]" % q(D.SEC), "occurs_in = []", "content = ["]
    items = []
    for it in rec["content"]:
        ev = "%s p.%d" % (SRC, it["p"]) + ("; " + it["ev"] if it["ev"] else "")
        items.append("  { kind = %s, text = %s, at = %s, standing = \"observed\", evidence = %s }" % (q(it["kind"]), q(it["text"]), q("pf4a:p%d" % it["p"]), q(ev)))
    lines += [",\n".join(items), "]", "relations = ["]
    rels = []
    for rl in rec["relations"]:
        if rl["to"] not in existing:
            sys.exit("%s: relation target %s missing" % (rec["id"], rl["to"]))
        rels.append("  { rel = %s, to = %s, standing = \"observed\", evidence = %s }" % (q(rl["rel"]), q(rl["to"]), q(rl["ev"] + " (" + SRC + ")")))
    lines += [",\n".join(rels), "]", "facets = ["]
    fcs = []
    for fc in rec["facets"]:
        fcs.append("  { scheme = %s, code = %s, match = %s, standing = \"provisional\", evidence = %s }" % (q(fc["scheme"]), q(fc["code"]), q(fc["match"]), q(facet_evidence(fc, *auth))))
    lines += [",\n".join(fcs), "]", 'merged_into = ""', ""]
    text = "\n".join(lines)
    tomllib.loads(text)
    return text


def cross_refs(raw):
    pages = raw.split("\f")
    body = "\n".join(pages[5:51]).replace("{", "-")
    body = re.sub(r"-\n", "-", body)
    refs = set()
    for m in re.finditer(r"\b(Section|exercise|Eq\.|Algorithm|Theorem|Lemma) (\d\.\d[\d.]*[A-Z]?(?:-\(?\d+\)?)?)", body):
        t = m[2].rstrip(".")
        if t.count(")") > t.count("("):
            t = t[:-1]
        if m[1] in ("Section",) and "-" in t:
            continue
        if re.match(r"^7\.2\.1\.6", t):
            continue
        refs.add("%s %s" % (m[1].lower().replace("eq.", "eq."), t))
    return sorted(refs)


def unit_toml(st, raw, ids):
    S = st
    algs = [
        ("P", "Nested parentheses in lexicographic order", "3", "P1, P2, P3, P4, P5"),
        ("B", "Binary trees", "4", "B1, B2, B3, B4, B5"),
        ("N", "Near-perfect nested parentheses", "6", "N1, N2, N3, N4, N5"),
        ("L", "Linked binary trees by rotations", "8", "L1, L2, L3, L4, L5"),
        ("U", "Unrank a string of nested parentheses", "12", "U1, U2, U3, U4"),
        ("W", "Uniformly random strings of nested parentheses", "13", "W1, W2, W3, W4"),
        ("R", "Growing a random binary tree", "17", "R1, R2, R3"),
        ("H", "Learning a monotone Boolean function", "20", "H1, H2, H3, H4"),
        ("O", "Oriented forests", "22", "O1, O2, O3, O4, O5"),
        ("S", "All spanning trees", "24-25", "S1, S2, S3, S4, S5, S6, S7, S8, S9"),
        ("Q", "Prepostorder successor in a triply linked forest", "30-31", "Q1, Q2, Q3, Q4, Q5, Q6, Q7"),
    ]
    ans_alg = [
        ("Z", "Z1, Z2, Z3, Z4, Z5", "index codes z1...zn of nested parentheses (exercise 2, after S. Zaks)"),
        ("T", "T1, T2, T3, T4, T5", "preorder degree sequences of ternary trees (exercise 20(b))"),
        ("G", "G1, G2, G3, G4, G5, G6", "trees with a given degree distribution (exercise 21, Zaks and Richards)"),
        ("K", "K1, K2, K3, K4, K5, K6", "binary trees in colex order of run lengths (exercise 22, J. Korsh)"),
        ("M", "M1, M2, M3, M4, M5", "prune-and-graft Gray code for binary trees (exercise 25)"),
        ("A", "A1, A2, A3, A4", "balanced string to nested string (exercise 60(b))"),
        ("I", "I1, I2, I3, I4, I5, I6", "inverse map for balanced strings of given defect (exercise 60(c))"),
        ("X", "X1, X2, X3, X4, X5", "rightmost elements of Christmas tree rows (exercise 77)"),
        ("F", "F1, F2, F3, F4, F5, F6", "revolving-door spanning or near trees of series-parallel graphs (exercise 99)"),
    ]
    sub = [("7.2.1.6. Generating all trees", 0), ("*Gray codes for trees", 6), ("The number of trees", 10), ("Random trees", 12),
           ("*Chains of subsets", 17), ("Oriented trees and forests", 21), ("Spanning trees", 22), ("*Series-parallel graphs", 25),
           ("*Refinements of Algorithm S", 27), ("A general quasi-Gray code", 29), ("Exercises", 31)]
    L = ['id = "pf4a:7.2.1.6"', 'work = "pf4a"', 'section = "7.2.1.6"', 'title = "Generating all trees"', 'parent = "pf4a:7.2.1"',
         'pages = "0-31"', 'exercise_pages = "31-45"', 'answer_pages = "46-75"', 'index_pages = "76-81"',
         "editions = [%s]" % q(EDITION),
         'incorporated_into = "v4a:7.2.1.6"  # provisional; basis: title page \'A draft of Section 7.2.1.6: Generating all trees\' and section-number match; Volume 4A pagination not established',
         "subsections = ["]
    L.append(",\n".join("  { title = %s, page = \"%d\", level = 1, evidence = %s }" % (q(t), p, q("%s run-in heading p.%d" % (SRC, p) if t != "Exercises" else "%s exercises begin p.31" % SRC)) for t, p in sub))
    L += ["]", "algorithms = ["]
    items = ["  { id = \"pf4a:7.2.1.6:alg-%s\", label = %s, page = \"%s\", steps = \"%s\", standing = \"observed\", evidence = %s }" % (a, q("Algorithm %s (%s)" % (a, t)), p, s, q("%s p.%s" % (SRC, p))) for a, t, p, s in algs]
    for a, steps, note in ans_alg:
        o = S["answer_algorithms"][a]
        pg = "%d" % o["first_page"] if o["first_page"] == o["last_page"] else "%d-%d" % (o["first_page"], o["last_page"])
        items.append("  { id = \"pf4a:7.2.1.6:alg-%s\", label = \"Algorithm %s\", page = \"%s\", steps = \"%s\", region = \"answers\", answer = %d, note = %s, standing = \"observed\", evidence = %s }" % (a, a, pg, steps, o["answer"], q("untitled, stated in the answer; " + note), q("%s p.%s" % (SRC, pg))))
    L.append(",\n".join(items))
    L += ["]", "programs = []", "theorems = [",
          '  { id = "pf4a:7.2.1.6:thm-S", label = "Theorem S (cube of a connected graph is Hamiltonian; Sekanina)", page = "30", standing = "observed", evidence = %s }' % q(SRC + " p.30"),
          "]", "figures = ["]
    L.append(",\n".join("  { id = \"pf4a:7.2.1.6:fig-%s\", page = \"%d\", region = \"%s\" }" % (k, v, "main" if v <= 31 else "exercises") for k, v in sorted(S["figures"].items(), key=lambda x: int(x[0]))))
    L += ["]", "tables = ["]
    L.append(",\n".join("  { id = \"pf4a:7.2.1.6:table-%s\", page = \"%d\" }" % (k, v) for k, v in sorted(S["tables"].items(), key=lambda x: int(x[0]))))
    exs = S["exercises"]
    research = ["%d [%s]" % (e["n"], e["rating"]) for e in exs if int(e["rating"][-2:]) >= 40]
    L += ["]", "exercises = { count = %d, ranges = [\"1-%d\"], numbering_gaps = 0, recommended = %d, research_level = [%s], sidecar = \"inventory/units/pf4a/7.2.1.6.exercises.tsv\" }" % (len(exs), exs[-1]["n"], sum(e["recommended"] for e in exs), ", ".join(q(x) for x in research)),
          "equations = { count = %d, ranges = [\"1-%d\"], note = \"displayed equation numbers (1)-(%d) in the main text, located by page in research/inventory/pf4a-trees/data/structure.json; concept records cite them by number\" }" % (len(S["equations"]), len(S["equations"]), len(S["equations"])),
          "defines = [%s]" % ", ".join(q(i) for i in ids),
          'uses = ["combination", "near-perfect-combination-scheme", "plain-changes", "gray-binary-code", "restricted-growth-string", "set-partition", "sideways-addition", "dancing-links", "revolving-door-gray-code", "focus-pointers", "loopless-generation", "hamiltonian-cycle-problem"]',
          "cross_refs = [%s]" % ", ".join(q(x) for x in cross_refs(raw)),
          'standing = "observed"',
          'evidence = ["%s", "rendering and extraction method: research/inventory/pf4a-trees/LOG.md"]' % SRC,
          'notes = """Located from the freely available pre-fascicle 4a on Knuth\'s site; every page is this draft\'s own pagination (printed page = PDF page - 6 for pages 0-81), not Volume 4A\'s. The section opens on p.0 after the chapter\'s running head. Answer 101 (rated 46) has no printed answer. Algorithms G, A and I in the answers are located but not condensed into concept records."""',
          ""]
    text = "\n".join(L)
    tomllib.loads(text)
    return text


def sidecar(st):
    ans = {int(k): v for k, v in st["answers"].items()}
    rows = ["item\tn\tpage\trating\tlevel\trecommended\tanswer_page\tresearch_level\tknuth_lists\topen_markers\tstanding\tevidence"]
    for e in st["exercises"]:
        a = ans.get(e["n"])
        lvl = int(e["rating"][-2:])
        rows.append("\t".join(["pf4a:7.2.1.6:ex-%d" % e["n"], str(e["n"]), str(e["page"]), e["rating"], str(lvl),
                               "true" if e["recommended"] else "false", str(a) if a is not None else "none printed",
                               "true" if lvl >= 40 else "false", "", "", "observed",
                               "%s p.%d; answer %s" % (SRC, e["page"], "p.%d" % a if a is not None else "none printed")]))
    return "\n".join(rows) + "\n"


def main():
    st_path, raw_path, msc_csv, ccs_xml, oeis_dir, root = sys.argv[1:7]
    st = json.load(open(st_path))
    raw = open(raw_path, encoding="utf-8").read()
    auth = authorities(msc_csv, ccs_xml, oeis_dir, root)
    ids = [r["id"] for r in D.RECORDS]
    assert len(ids) == len(set(ids))
    existing = set(ids) | {f[:-5] for f in os.listdir(os.path.join(root, "inventory/concepts"))}
    errs = []
    for rec in D.RECORDS:
        errs += check_citations(rec, st)
    if errs:
        sys.exit("\n".join(errs))
    out = {r["id"]: concept_toml(r, auth, existing) for r in D.RECORDS}
    unit = unit_toml(st, raw, ids)
    os.makedirs(os.path.join(root, "inventory/units/pf4a"), exist_ok=True)
    open(os.path.join(root, "inventory/units/pf4a/7.2.1.6.toml"), "w").write(unit)
    open(os.path.join(root, "inventory/units/pf4a/7.2.1.6.exercises.tsv"), "w").write(sidecar(st))
    for i, t in out.items():
        open(os.path.join(root, "inventory/concepts/%s.toml" % i), "w").write(t)
    n_c = sum(len(r["content"]) for r in D.RECORDS)
    n_r = sum(len(r["relations"]) for r in D.RECORDS)
    from collections import Counter
    fc = Counter(f["scheme"] for r in D.RECORDS for f in r["facets"])
    kc = Counter(c["kind"] for r in D.RECORDS for c in r["content"])
    print("records %d, content %d %s, relations %d, facets %d %s" % (len(out), n_c, dict(kc), n_r, sum(fc.values()), dict(fc)))


if __name__ == "__main__":
    main()

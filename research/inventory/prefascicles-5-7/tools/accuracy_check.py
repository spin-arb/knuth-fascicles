#!/usr/bin/env python3
"""Seeded random accuracy check of the unit records against pdftotext -layout page text.

Samples K assertions (exercise page/rating/recommended/answer page, algorithm, theorem and
subsection pages) from the five unit records and re-reads each on the printed page of the
-layout rendering (an independent path from the bbox, raw and PostScript readings used to
build the records). Prints one verdict line per assertion.

Usage: accuracy_check.py SCRATCH REPO_ROOT SEED K
"""
import csv, json, pathlib, random, re, sys, tomllib

def main():
    scratch, root, seed, k = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    units = {"pf5a": "mpr", "pf5b": "7.2.2", "pf5c": "7.2.2.1", "pf6a": "7.2.2.2", "pf7a": "7.2.2.3"}
    pool = []
    for w, sec in units.items():
        u = tomllib.loads((root / f"inventory/units/{w}/{sec}.toml").read_text())
        for e in csv.DictReader(open(root / f"inventory/units/{w}/{sec}.exercises.tsv"), delimiter="\t"):
            pool.append((w, "exercise", e))
        for a in u["algorithms"]:
            if a["steps"] != "unknown":
                pool.append((w, "algorithm", a))
        for t in u["theorems"]:
            pool.append((w, "theorem", t))
        for s in u["subsections"]:
            if s["title"] != "Exercises" and s.get("level", 1) >= 1:
                pool.append((w, "subsection", s))
    rnd = random.Random(seed)
    # stratified: K/2 exercises, the rest split evenly over algorithms, theorems, subsections
    by = {}
    for item in pool:
        by.setdefault(item[1], []).append(item)
    rest = (k - k // 2) // 3
    sample = rnd.sample(by["exercise"], k - 3 * rest)
    for kind in ("algorithm", "theorem", "subsection"):
        sample += rnd.sample(by[kind], rest)
    agree = 0
    for w, kind, a in sample:
        f = w[2:]
        st = json.load(open(scratch / f"pf{f}.json"))
        lay = open(scratch / f"fasc{f}.layout.txt", encoding="utf-8").read().split("\f")
        bypage = {}
        for p in st["pages"]:
            bypage.setdefault(p["page"], []).append(lay[p["pdf_page"] - 1])
        def text(pg):
            return "\n".join(bypage.get(str(pg), []))
        ok, why = False, ""
        if kind == "exercise":
            n, pg, rat, rec, ap = a["n"], a["page"], a["rating"], a["recommended"] == "true", a["answer_page"]
            m = re.search(r"(?m)^\s*(x\s+)?%s\.\s*\[\s*%s\s*\]" % (n, re.escape(rat).replace("M", r"M\s*")), text(pg))
            ok = bool(m) and (bool(m.group(1)) == rec)
            if ok and ap.isdigit():
                ok = bool(re.search(r"(?m)^\s*%s\.\s" % n, text(ap)))
                why = f"answer head on p.{ap}: {ok}"
            claim = f"ex {n} p.{pg} [{rat}] rec={rec} ans={ap}"
            why = why or f"head found: {bool(m)}"
        elif kind == "algorithm":
            lab, pg = a["id"].split(":alg-")[1].split("@")[0], a["page"].split("-")[0]
            ok = bool(re.search(r"(?m)Algorithm %s\s*\(|^\s*%s1\.\s*\[" % (re.escape(lab), re.escape(lab)), text(pg)))
            claim, why = f"{a['label'][:40]} p.{a['page']}", "header or first step on page"
        elif kind == "theorem":
            pg = a["page"]
            ok = bool(re.search(r"(?m)^\s*%s\." % re.escape(a["label"]), text(pg)))
            claim, why = f"{a['label']} p.{pg}", "label at line start"
        else:
            pg, t = a["page"], a["title"].lstrip("*")
            pat = r"\s*".join(re.escape(c) for c in t.replace(" ", "")[:18])
            ok = bool(re.search(pat, text(pg).replace("\n", " ")))
            claim, why = f"subsection '{a['title']}' p.{pg}", "heading text on page"
        agree += ok
        print(f"{'AGREE' if ok else 'DISAGREE'}\t{w}\t{kind}\t{claim}\t{why}")
    print(f"{agree}/{k} agree (seed {seed})")

if __name__ == "__main__":
    main()

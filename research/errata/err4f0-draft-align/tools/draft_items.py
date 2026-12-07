#!/usr/bin/env python3
"""Item pages (exercise heads, answer heads, algorithm and step heads) of a pre-fascicle draft.

Input: pages.json from research/inventory/v1f1-mmix-draft/tools/pagetext.py, run on a PDF
rendered locally (gs pdfwrite) from the pinned, digest-checked fasc0?.ps.gz. A reading aid:
records cite the pinned PostScript by printed page. Output is the JSON shape that
research/inventory/prefascicles-2a-2b/tools/errata_align.py reads, plus algorithm heads.

Rules (frozen before running):
  - exercise region starts at the first page with a line exactly "EXERCISES"; answer region at
    the first later page whose running head contains "ANSWERS TO EXERCISES".
  - exercise head: a line starting with an optional recommended mark, N. [rating] (rating as in
    structure_pages.py); accepted only if N = previous accepted N + 1 (numbering has no gaps).
  - answer head: a line starting "N. " in the answer region, N an exercise number, accepted only
    if N > previous accepted answer and N <= previous + 12; the first page of each accepted head.
  - step head: "X9. [" anywhere; algorithm head: "Algorithm X (title)." anywhere.
Knuth's numbers, labels and names only; no text is written out.
  - --index-offset K (pf0a): pagetext.py reads the section number at the right of an odd page's
    running head ("7 COMBINATORIAL ALGORITHMS (F0A) 3") as the page number. With K, a page at
    PDF index i >= K+1 is numbered i - K, after asserting that every page whose running head
    carries a folio (first token on even pages, last token on odd) agrees with that rule.
Usage: draft_items.py PAGES_JSON [--index-offset K] > items.json
"""
import json
import re
import sys

EX = re.compile(r"^(?:\S\s+)?(\d{1,3})\.\s*\[\s*(?:HM|M)?\s*\d{1,2}\s*\]")
ANS = re.compile(r"^(\d{1,3})\.\s")
ALG = re.compile(r"^Algorithm\s*([A-Z])\s*\((.+?)\s*\)\.")
STEP = re.compile(r"^([A-Z]\d{1,2})\.\s*\[")


def main(path, *opt):
    pages = json.load(open(path))
    if opt:
        k = int(opt[1])
        for pg in pages:
            if pg["index"] > k:
                toks = pg["text"].splitlines()[0].split() if pg["text"].strip() else []
                folio = toks[-1] if pg["index"] % 2 == 0 and toks else (toks[0] if toks else "")
                if folio.isdigit():
                    assert int(folio) == pg["index"] - k, (pg["index"], folio)
                pg["printed"] = str(pg["index"] - k)
    ex, ans, algs, steps = [], {}, [], []
    region, last_ex, last_ans = "text", 0, 0
    for pg in pages:
        lines = [l.strip() for l in pg["text"].splitlines()]
        p = pg["printed"]
        if region == "exercises" and lines and "ANSWERS TO EXERCISES" in lines[0]:
            region = "answers"
        for l in lines:
            if region == "text" and l == "EXERCISES":
                region = "exercises"
                continue
            if region == "exercises":
                m = EX.match(l)
                if m and int(m.group(1)) == last_ex + 1:
                    last_ex += 1
                    ex.append({"n": last_ex, "page": p})
            elif region == "answers":
                m = ANS.match(l)
                if m:
                    n = int(m.group(1))
                    if last_ans < n <= min(last_ans + 12, last_ex):
                        last_ans = n
                        ans[str(n)] = p
            m = ALG.match(l)
            if m:
                algs.append({"letter": m.group(1), "page": p, "region": region})
            m = STEP.match(l)
            if m:
                steps.append({"step": m.group(1), "page": p, "region": region})
    out = {"exercises": ex, "answers": {"all": {"first_page": ans}},
           "algorithms": [{"steps": steps}], "algorithm_heads": algs}
    json.dump(out, sys.stdout, indent=0)
    print("exercises %d (last %d), answers %d, steps %d, algorithms %s" % (
        len(ex), last_ex, len(ans), len(steps), [(a["letter"], a["page"]) for a in algs]), file=sys.stderr)


if __name__ == "__main__":
    main(*sys.argv[1:])

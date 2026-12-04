#!/usr/bin/env python3
"""Located structure of a bitmap-font pre-fascicle draft from repaired page text.

Inputs: pages.json from research/inventory/v1f1-mmix-draft/tools/pagetext.py (pdfium text with
the c/fl and ligature repairs), and bold runs from .../v1f1-mmix-draft/tools/psfonts.py.
Same rules as research/inventory/prefascicles-8b-9c-12a-14a/tools/prefascicle2.py: section
run-in heads, EXERCISES regions, exercise heads (rating, recommended mark), answers accepted only
for numbers whose exercise head was found (ascending, per SECTION block), algorithms and steps,
figures (first occurrence), tables; bold heads placed on the printed page whose text has a line
starting with them. Output JSON to stdout; Knuth's numbers, labels and names only.

Copied from research/inventory/prefascicles-2a-2b/tools/structure_pages.py with one change:
an answer number alone on its line (pf3b answer 7.2.1.4-1) is accepted as a head.

Usage: structure_pages.py PAGES_JSON BOLD_JSON > structure.json
"""
import json
import re
import sys

SEC_HEAD = re.compile(r"^(7(?:\.\d+)+)\.\s+([A-Z][^.]*?)(?:\.|$)")
EX = re.compile(r"^(\S\s+)?(\d{1,3})\.\s*\[\s*(HM|M)?\s*(\d{1,2})\s*\]")
ANS = re.compile(r"^(\d{1,3})\.(?:\s|$)")  # an answer head may stand alone on its line
ALG = re.compile(r"^Algorithm\s*([A-Z][′'´]?)\s*\((.+?)\s*\)\.")
STEP = re.compile(r"^([A-Z]\d{1,2}[′'´]?)\.\s*\[")
FIG = re.compile(r"^Fig\.\s*(\d+)\.")
TAB = re.compile(r"^Table\s+(\d+)\s*$")


def main(pages_path, bold_path):
    P = json.load(open(pages_path))
    res = {"pages": [], "sections": [], "exercises": [], "answers": {}, "algorithms": [],
           "figures": [], "tables": [], "heads": []}
    region, sec, ans_sec, last_ans, cur_alg = "front", None, None, 0, None
    texts = []
    for p in P:
        pg = p["printed"] if p["printed"] != "unknown" else "pdf%d" % (p["index"] + 1)
        lines = [l.strip() for l in p["text"].split("\n") if l.strip()]
        texts.append((pg, lines))
        for l in lines:
            if "ANSWERS TO EXERCISES" in l:
                region = "answers"
            m = re.match(r"^SECTION\s+(7(?:\.\d+)+)$", l)
            if m and region == "answers":
                ans_sec, last_ans = m.group(1), 0
                res["answers"].setdefault(ans_sec, {"start": pg, "first_page": {}})
                continue
            if region == "answers" and l.startswith("INDEX"):
                region = "index"
            if region in ("front", "body", "exercises") and pg[0].isdigit():
                m = SEC_HEAD.match(l)
                if m and m.group(1) not in [s["section"] for s in res["sections"]]:
                    res["sections"].append({"section": m.group(1), "title": m.group(2).strip(),
                                            "page": pg})
                    sec, region = m.group(1), "body"
                if l.startswith("EXERCISES") and sec:
                    region = "exercises"
                    res["sections"][-1].setdefault("exercises_page", pg)
                m = EX.match(l)
                if m and region == "exercises":
                    res["exercises"].append({"section": sec, "n": int(m.group(2)),
                                             "rating": (m.group(3) or "") + m.group(4),
                                             "level": int(m.group(4)),
                                             "recommended": bool(m.group(1)), "page": pg,
                                             "dummy": int(m.group(2)) in (99, 999) and m.group(4) == "00"})
                m = ALG.match(l)
                if m:
                    cur_alg = {"letter": m.group(1), "title": m.group(2), "page": pg,
                               "section": sec, "region": region, "steps": []}
                    res["algorithms"].append(cur_alg)
                m = STEP.match(l)
                if m and cur_alg and m.group(1)[0] == cur_alg["letter"][0]:
                    if m.group(1) not in [s["step"] for s in cur_alg["steps"]]:
                        cur_alg["steps"].append({"step": m.group(1), "page": pg})
                m = FIG.match(l)
                if m and m.group(1) not in [str(f["n"]) for f in res["figures"]]:
                    res["figures"].append({"n": int(m.group(1)), "page": pg, "section": sec})
                m = TAB.match(l)
                if m:
                    res["tables"].append({"n": int(m.group(1)), "page": pg, "section": sec})
            elif region == "answers" and ans_sec:
                m = ANS.match(l)
                if m:
                    k = int(m.group(1))
                    known = {e["n"] for e in res["exercises"] if e["section"] == ans_sec}
                    if k > last_ans and (k in known or k in (99, 999)):
                        res["answers"][ans_sec]["first_page"].setdefault(str(k), pg)
                        last_ans = k
        res["pages"].append({"index": p["index"], "page": pg, "region": region, "section": sec})
    seen = set()
    for sheet in json.load(open(bold_path)):
        for r in sheet["bold"]:
            t = r["text"].strip()
            if r["size"] < 10 or r["font"].startswith("cmssbx") or t in seen:
                continue
            seen.add(t)
            key = re.sub(r"\s+", "", t)
            if len(key) < 4 or re.fullmatch(r"[A-Z]\d+\.|[\d\s]+|C-\d+|[A-Z]+-\s*\d+", t):
                continue
            pages = [pg for pg, lines in texts
                     if any(re.sub(r"\s+", "", l).startswith(key) for l in lines)]
            res["heads"].append({"text": t, "pages": pages})
    json.dump(res, sys.stdout, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(*sys.argv[1:3])

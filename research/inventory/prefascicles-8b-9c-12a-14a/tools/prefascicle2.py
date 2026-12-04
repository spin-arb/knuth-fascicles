#!/usr/bin/env python3
"""Located structure of a modern pre-fascicle, one or several sections per draft.

Input: a PDF rendered locally from a pinned, digest-checked pre-fascicle PostScript
(`gs -sDEVICE=pdfwrite`), plus the bold heads of tools/psheads.py. Each page is read with
`pdftotext -raw` (content-stream order) cropped to the main column (x < 430pt), so Knuth's margin index
notes do not reach the line patterns. This replaces the bbox line-grouping of
initial-research-surface/tools/prefascicle.py, which dropped some exercise heads (pf9c 2, 3, 30,
31, 34) because their baselines were grouped with neighbouring lines.

Output (JSON to stdout): per printed page the region and section; section starts; exercises with
section, rating, recommended mark and page; answers (first page) per section; algorithms with
steps and pages; figures; tables; bold heads placed on printed pages. Nothing transcribed beyond
Knuth's numbers, labels and names.

Usage: prefascicle2.py PDF HEADS_JSON > structure.json
"""
import json
import re
import subprocess
import sys

SEC_HEAD = re.compile(r"^(7(?:\.\d+)+)\.\s+([A-Z][^.]*?)(?:\.|$)")
SEC_TOP = re.compile(r"^(7(?:\.\d+)*)\.\s+([A-Z][A-Z ,\-]+)$")  # e.g. 7.4. GRAPH ALGORITHMS
EX = re.compile(r"^(x\s+)?(\d{1,3})\.\s*\[\s*(HM|M)?\s*(\d{1,2})\s*\]")
ANS = re.compile(r"^(\d{1,3})\.\s")
ALG = re.compile(r"^Algorithm\s*([A-Z][′']?)\s*\((.+?)\s*\)\.")
STEP = re.compile(r"^([A-Z]\d{1,2}[′']?)\.\s*\[")
FIG = re.compile(r"^Fig\.\s*(\d+)\.")
TAB = re.compile(r"^Table\s+(\d+)\s*$")


def page_text(pdf, i):
    return subprocess.run(["pdftotext", "-raw", "-f", str(i), "-l", str(i), "-x", "0", "-y", "0",
                           "-W", "430", "-H", "842", pdf, "-"],
                          capture_output=True, text=True, check=True).stdout


def folio(lines):
    """Folio from the running head (second raw line, after the draft date), else a bare number
    closing a section-opening page."""
    for l in lines[:3]:
        m = re.match(r"^(\d+|[ivx]+)\s+[A-Z]{3}", l) or re.search(r"[A-Z]{3}\S*\s+(\d+|[ivx]+)$", l)
        if m:
            return m.group(1)
    if lines and re.fullmatch(r"\d+", lines[-1]):
        return lines[-1]
    return None


def main(pdf, heads_path):
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True,
                                                          text=True).stdout).group(1))
    heads = json.load(open(heads_path)) if heads_path != "-" else {"sheets": []}
    res = {"pages": [], "sections": [], "exercises": [], "answers": {}, "algorithms": [],
           "figures": [], "tables": [], "heads": []}
    region, sec, ans_sec, last_ans, cur_alg = "front", None, None, 0, None
    texts = []
    for i in range(1, n + 1):
        t = page_text(pdf, i)
        lines = [l.strip() for l in t.split("\n") if l.strip()]
        pg = folio(lines) or "pdf%d" % i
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
            if region in ("front", "body", "exercises"):
                m = SEC_HEAD.match(l) or SEC_TOP.match(l)
                if m and not l.startswith(("7.2.2.", "7.4.1.", "7.5.1.")) or (m and len(l) < 200 and m.group(2)[:1].isupper() and ". " in l[:80] and l.split(".")[0] == "7"):
                    pass
                if m and m.group(1).count(".") >= 1 and region != "answers":
                    sid = m.group(1)
                    if sid not in [s["section"] for s in res["sections"]]:
                        res["sections"].append({"section": sid, "title": m.group(2).strip().rstrip("."),
                                                "page": pg})
                        sec, region = sid, "body"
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
                if m:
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
        res["pages"].append({"pdf": i, "page": pg, "region": region, "section": sec})
    # place bold heads on printed pages by text match
    for sh in heads.get("sheets", []):
        for h in sh["bold"]:
            h2 = h.replace("\x0c", "fi").replace("\x0b", "ff").replace("\x0d", "fl").replace("\x0e", "ffi")
            key = re.sub(r"\s+", "", h2)
            if len(key) < 4 or re.fullmatch(r"[A-Z]\d+′?\.|\d+|C-\d+", key):
                continue
            pages = [pg for pg, lines in texts
                     if any(re.sub(r"\s+", "", l).startswith(key) for l in lines)]
            res["heads"].append({"text": h2, "pages": pages})
    json.dump(res, sys.stdout, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(*sys.argv[1:3])

#!/usr/bin/env python3
"""Structural extractor for Knuth's pre-fascicle PostScript (pf8a, pf9b, and similar drafts).

Input: a PDF rendered locally from the pinned, digest-checked PostScript
(`gs -sDEVICE=pdfwrite`), read through Poppler's `pdftotext -bbox`. Output: JSON with located
structure only (no running text): per printed page, the margin index notes ("sidenotes", which
Knuth says are hints for his index and "often flaky"), exercises with ratings, answers, named
algorithms and their step labels, figures, tables, and references to other TAOCP locations.

The conversion is a reading aid, not a source: every record cites the pinned PostScript by work
and printed page. Nothing here transcribes text beyond Knuth's own names and labels (algorithm
titles, step labels, figure numbers), which identify items.

Usage: prefascicle.py PDF WORK SECTION > out.json
Standard library plus the pdftotext binary.
"""

import collections
import json
import re
import subprocess
import sys
import html

SIDENOTE_X = 430.0  # sidenotes begin near x=442.6 pt on A4 pages; main text ends near x=420

ROMAN = re.compile(r"^(?=[ivxlc]+$)c{0,3}(xc|xl|l?x{0,3})(ix|iv|v?i{0,3})$")
EX_HEAD = re.compile(r"^(\d{1,3})\.\s*\[\s*(HM|M)?\s*(\d{1,2})\s*\]")
ANS_HEAD = re.compile(r"^(\d{1,3})\.\s")
ALG_HEAD = re.compile(r"^Algorithm ([A-Z][+$′']?) \((.+?)\s*\)\.")
ALG_HEAD_OPEN = re.compile(r"^Algorithm ([A-Z][+$′']?) \((.+)$")
STEP = re.compile(r"^([A-Z][+$′']?)(\d{1,2})\.\s*\[([^\]]+?)\.?\]")
FIG = re.compile(r"^Fig\.\s*(\d+)\.\s*(.*)")
TABLE = re.compile(r"^Table\s+(\d+)\s*$")
SECTION_START = re.compile(r"^SECTION\s+(\d+(?:\.\d+)+)\s*$")
# Phrases with which Knuth flags a question as unsettled. A hit locates a candidate open question
# (answer or exercise number, page); it is a pointer for reading, never a claim that it is open.
OPEN_MARKERS = re.compile(r"\b(open (?:problem|question)s?|(?:is|are|remains?) (?:still )?open|"
                          r"unknown|not (?:yet )?known|nobody knows|no one knows|conjecture[sd]?|"
                          r"unsolved|research problem|unresolved|it would be (?:nice|interesting)|"
                          r"we don.t know|I don.t know|haven.t been able)\b", re.I)
REFS = [
    ("algorithm", re.compile(r"Algorithms?\s+(\d+(?:\.\d+)+)([A-Z][+$′']?)")),
    ("exercise", re.compile(r"exercises?\s+(\d+(?:\.\d+)*)\s*[–-]\s*(\d+)")),
    ("section", re.compile(r"Sections?\s+(\d+(?:\.\d+)+)")),
    ("equation", re.compile(r"\((\d+(?:\.\d+)+)\s*[–-]\s*\(?(\d+)\)?\)")),
    ("theorem", re.compile(r"(?:Theorem|Lemma|Corollary)\s+(\d+(?:\.\d+)+)([A-Z])")),
]


def words_by_page(pdf):
    out = subprocess.run(["pdftotext", "-bbox", pdf, "-"], capture_output=True, text=True,
                         check=True).stdout
    pages = []
    for chunk in out.split("<page ")[1:]:
        ws = []
        for m in re.finditer(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">'
                             r'([^<]*)</word>', chunk):
            x0, y0, x1, y1 = (float(v) for v in m.groups()[:4])
            ws.append((x0, y0, x1, y1, html.unescape(m.group(5))))
        pages.append(ws)
    return pages


def lines(ws, tol=3.0):
    """Group words into lines by baseline (yMax), left to right."""
    rows = []
    for w in sorted(ws, key=lambda w: (w[3], w[0])):
        if rows and abs(rows[-1][0] - w[3]) <= tol:
            rows[-1][1].append(w)
        else:
            rows.append([w[3], [w]])
    out = []
    for y, row in rows:
        row.sort(key=lambda w: w[0])
        out.append((y, row[0][0], " ".join(w[4] for w in row)))
    return out


def printed_page(main_lines):
    """Folio from the running head: first or last token of the top line."""
    if not main_lines:
        return None, ""
    top = main_lines[0][2].split()
    for tok in (top[0], top[-1]) if top else ():
        if tok.isdigit():
            return tok, " ".join(top)
        if ROMAN.match(tok):
            return tok, " ".join(top)
    return None, " ".join(top)


def extract(pdf, work, section):
    pages = words_by_page(pdf)
    res = {"work": work, "section": section, "pdf_pages": len(pages), "pages": [],
           "exercises": [], "answers": [], "algorithms": [], "figures": [], "tables": [],
           "refs": [], "sidenotes": [], "open_markers": []}
    current = {"exercises": None, "answers": None}
    region = "front"
    pending_alg = None
    for idx, ws in enumerate(pages, 1):
        main = lines([w for w in ws if w[0] < SIDENOTE_X])
        side = lines([w for w in ws if w[0] >= SIDENOTE_X])
        folio, head = printed_page(main)
        page = folio or f"pdf{idx}"
        if "ANSWERS TO EXERCISES" in head:
            region = "answers"
        elif "EXERCISES" in head:
            region = "exercises"
        elif "INDEX" in head.upper() and region == "answers":
            region = "index"
        res["pages"].append({"pdf_page": idx, "page": page, "head": head, "region": region})
        for y, _, t in side:
            # a sidenote line is one or more index terms; keep the whole line as one hint
            res["sidenotes"].append({"page": page, "y": round(y), "term": t})
        body = main[1:] if folio else main
        for y, x, t in body:
            if region == "front" and t.startswith("EXERCISES"):
                region = "exercises"
            if SECTION_START.match(t) and region == "answers":
                res["answers"].append({"marker": "section-start", "section":
                                       SECTION_START.match(t).group(1), "page": page})
                continue
            if region == "exercises":
                # Knuth's "recommended" triangle comes through his manfnt font as a lone "x"
                # just left of the exercise number (x < 72 pt).
                starred = t.startswith("x ") and x < 70
                m = EX_HEAD.match(t[2:] if starred else t)
                if m:
                    current["exercises"] = int(m.group(1))
                    res["exercises"].append({"n": int(m.group(1)), "page": page,
                                             "recommended": starred,
                                             "rating": (m.group(2) or "") + m.group(3),
                                             "level": int(m.group(3)),
                                             "math": m.group(2) or ""})
            if region == "answers":
                m = ANS_HEAD.match(t)
                if m and x < 110:
                    current["answers"] = int(m.group(1))
                    res["answers"].append({"n": int(m.group(1)), "page": page})
            if region in ("exercises", "answers"):
                for mm in OPEN_MARKERS.finditer(t):
                    res["open_markers"].append({"region": region, "n": current[region],
                                                "page": page, "marker": mm.group(1).lower()})
            if pending_alg is not None:
                pending_alg["title"] += " " + t
                if ")." in pending_alg["title"]:
                    pending_alg["title"] = pending_alg["title"].split(").")[0].strip()
                    res["algorithms"].append(pending_alg)
                    pending_alg = None
                elif len(pending_alg["title"]) > 200:
                    pending_alg["title"] = "unparsed"
                    res["algorithms"].append(pending_alg)
                    pending_alg = None
            m = ALG_HEAD.match(t)
            if m:
                res["algorithms"].append({"label": m.group(1), "title": m.group(2),
                                          "page": page, "region": region, "steps": []})
            elif ALG_HEAD_OPEN.match(t):
                m = ALG_HEAD_OPEN.match(t)
                pending_alg = {"label": m.group(1), "title": m.group(2), "page": page,
                               "region": region, "steps": []}
            m = STEP.match(t)
            if m and region != "answers":
                for a in reversed(res["algorithms"]):
                    if a["label"] == m.group(1):
                        a["steps"].append({"step": m.group(1) + m.group(2),
                                           "name": m.group(3).strip(), "page": page})
                        break
            m = FIG.match(t)
            if m:
                res["figures"].append({"n": int(m.group(1)), "page": page, "region": region,
                                       "caption_head": " ".join(m.group(2).split()[:10])})
            m = TABLE.match(t)
            if m:
                res["tables"].append({"n": int(m.group(1)), "page": page, "region": region})
            for kind, rx in REFS:
                for mm in rx.finditer(t):
                    res["refs"].append({"kind": kind, "target": "".join(
                        g for g in mm.groups() if g) if kind != "exercise" and kind != "equation"
                        else f"{mm.group(1)}-{mm.group(2)}", "page": page, "region": region})
    # dedupe repeated figure captions from cross-mentions: keep the captions found at line start
    return res


if __name__ == "__main__":
    pdf, work, section = sys.argv[1:4]
    json.dump(extract(pdf, work, section), sys.stdout, ensure_ascii=False, indent=1)

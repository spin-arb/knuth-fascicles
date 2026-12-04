#!/usr/bin/env python3
"""Algorithms located by their step blocks, in every region of a pre-fascicle.

Knuth's algorithms are printed as numbered steps "L1. [Name.] ...", "L2. [...]". In the main
text they follow a titled header ("Algorithm L (...)."), which initial-research-surface's
prefascicle.py already finds; inside exercises and answers they are often introduced inline.
This lists every maximal block of steps L1, L2, ... (same label, numbers starting at 1) with its
printed page(s), region and step names, read from `pdftotext -raw` (pages split on form feeds)
and the structure JSON (folios, regions).

Usage: stepblocks.py RAW.txt STRUCT.json > blocks.json
"""
import json, re, sys

STEP = re.compile(r"^([A-Z](?:′|'|\+|\$|\*|0(?=\d))?)(\d{1,2})(\*)?\.\s*\[([^\]]{0,80})")

def main():
    raw, struct = sys.argv[1:3]
    pages = open(raw, encoding="utf-8").read().split("\f")
    st = json.load(open(struct))
    fol = {p["pdf_page"]: (p["page"], p["region"]) for p in st["pages"]}
    blocks, cur = [], None
    for i, text in enumerate(pages, 1):
        page, region = fol.get(i, ("unknown", "unknown"))
        for line in text.splitlines():
            m = STEP.match(line.strip())
            if not m:
                continue
            lab, n, name = m.group(1) + (m.group(3) or ""), int(m.group(2)), m.group(4).strip().rstrip(".")
            lab = lab.replace("'", "′")
            if n == 1 or cur is None or cur["label"] != lab or n <= cur["steps"][-1]["n"]:
                if n != 1:
                    # a step out of sequence (a cross-reference or a modified step); keep it apart
                    blocks.append({"label": lab, "first_page": page, "last_page": page,
                                   "region": region, "steps": [{"n": n, "name": name}],
                                   "complete_from_1": False})
                    cur = None
                    continue
                cur = {"label": lab, "first_page": page, "last_page": page, "region": region,
                       "steps": [], "complete_from_1": True}
                blocks.append(cur)
            if n != cur["steps"][-1]["n"] + 1 if cur["steps"] else False:
                # steps missing from the text layer (an unreadable step head); record the gap
                cur.setdefault("unread_steps", []).extend(range(cur["steps"][-1]["n"] + 1, n))
            cur["steps"].append({"n": n, "name": name, "star": bool(m.group(3))})
            cur["last_page"] = page
    json.dump(blocks, sys.stdout, ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()

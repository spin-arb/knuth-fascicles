#!/usr/bin/env python3
"""Exercise heads located word by word (a second method beside prefascicle.py's line grouping).

An exercise head is a word "N." at the left margin (x < 80 pt; preceded by Knuth's recommended
triangle, which comes through as a lone "x" near x = 64 pt) followed, on a baseline within 3 pt
and to its right, by "[" and a rating token (HM|M)?dd. Baselines of the number and the bracket
differ by up to ~2 pt in some drafts, which defeats grouping into lines first.

Usage: ex_heads.py PDF STRUCT.json > heads.json   (only pages whose region is 'exercises')
"""
import json, re, sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__file__),
                "..", "..", "initial-research-surface", "tools"))
import prefascicle as P

NUM = re.compile(r"^(\d{1,3})\.$")
RATING = re.compile(r"^(HM|M)?(\d{2})$")

def main():
    pdf, struct = sys.argv[1:3]
    st = json.load(open(struct))
    region = {p["pdf_page"]: (p["page"], p["region"]) for p in st["pages"]}
    out = []
    for idx, ws in enumerate(P.words_by_page(pdf), 1):
        page, reg = region.get(idx, ("unknown", "unknown"))
        if reg != "exercises":
            continue
        main = [w for w in ws if w[0] < P.SIDENOTE_X]
        for w in main:
            m = NUM.match(w[4])
            if not m or w[0] > 80:
                continue
            right = sorted((v for v in main if abs(v[3] - w[3]) <= 3.0 and w[2] <= v[0] <= w[2] + 14),
                           key=lambda v: v[0])
            if not right or not right[0][4].startswith("["):
                continue
            # rating: inside the bracket word or the next word(s)
            toks = [right[0][4][1:]] + [v[4] for v in sorted(
                (v for v in main if abs(v[3] - w[3]) <= 3.0 and right[0][0] < v[0] <= right[0][0] + 30),
                key=lambda v: v[0])]
            rating = None
            for t in toks:
                t = t.strip("[] ")
                if RATING.match(t):
                    rating = t
                    break
            if rating is None:
                continue
            rec = any(v[4] == "x" and v[0] < 70 and abs(v[3] - w[3]) <= 4 for v in ws)
            mm = RATING.match(rating)
            out.append({"n": int(m.group(1)), "page": page, "pdf_page": idx, "rating": rating,
                        "level": int(mm.group(2)), "math": mm.group(1) or "", "recommended": rec})
    json.dump(out, sys.stdout, indent=1)

if __name__ == "__main__":
    main()

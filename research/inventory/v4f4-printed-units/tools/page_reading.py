#!/usr/bin/env python3
"""Page-reading test of err4f4 rows that name a page and line but no numbered item (7.2.1.6 only;
the 7.2.1.7 rows were page-read by fascicle-inventory--pf4b-history, data/errata-align-4f4.tsv).

For each row: a short fragment of the erratum's 'before' text (chosen by hand from
sources/knuth/errata/err4f4.textxt, distinctive enough to search), the draft folio predicted by the
zone offset, and every draft folio of the rendered pf4a text carrying the fragment.
Verdict 'exact (page reading)' when the predicted folio carries it; 'elsewhere' otherwise.
Run from the repository root after rendering sources/cache/fasc4a.txt (pdftotext -layout).
"""
import csv
import re
import sys
from pathlib import Path

FRONT = 6  # folio = PDF page - 6
OFFSET = {"text": 2, "answers": 30}
ROWS = [  # errata row, printed page, region, fragment of the 'before' text
    ("err4f4.textxt:10", 6, "text", "a descendant"),
    ("err4f4.textxt:11", 12, "text", "508"),
    ("err4f4.textxt:13", 19, "text", "Section 7.1"),
    ("err4f4.textxt:14", 21, "text", "Table 8"),
    ("err4f4.textxt:15", 25, "text", "(1999)"),
    ("err4f4.textxt:21", 32, "text", "137"),
    ("err4f4.textxt:44", 78, "answers", "its siblings"),
    ("err4f4.textxt:45", 79, "answers", "is called the dual"),
    ("err4f4.textxt:46", 80, "answers", "488"),
    ("err4f4.textxt:49", 86, "answers", "answer 26"),
    ("err4f4.textxt:52", 90, "answers", "path length"),
]


def norm(s):
    return re.sub(r"\s+", " ", s.replace("{", "-").replace("–", "-"))


def main():
    pages = Path("sources/cache/fasc4a.txt").read_text(errors="replace").split("\f")
    folio = {i + 1 - FRONT: norm(p) for i, p in enumerate(pages)}
    w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    w.writerow(["errata_row", "printed_page", "region", "fragment", "predicted_draft_folio",
                "folios_with_fragment", "verdict"])
    for rid, page, region, frag in ROWS:
        pred = page - OFFSET[region]
        lo, hi = (0, 45) if region == "text" else (46, 75)
        hits = [f for f in range(lo, hi + 1) if frag in folio.get(f, "")]
        verdict = "exact (page reading)" if pred in hits else ("elsewhere" if hits else "not found")
        w.writerow([rid, page, region, frag, pred, ",".join(map(str, hits)), verdict])


if __name__ == "__main__":
    main()

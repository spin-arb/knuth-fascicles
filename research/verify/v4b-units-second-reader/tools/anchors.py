#!/usr/bin/env python3
"""Second reader's anchors: err4b heads naming an exercise or answer, against own draft locations.

Usage: anchors.py ERR4B_TEX DRAFT_ITEMS_TSV OUT_TSV
Section spans are the publisher contents start pages (README, frozen rule); the answer spans are
the err4b resolution's numbering restarts, used only to choose which draft's answer list to read.
"""
import csv
import re
import sys

TEXT = [(1, 29, "mpr", "pf5a"), (30, 64, "7.2.2", "pf5b"), (65, 184, "7.2.2.1", "pf5c"),
        (185, 369, "7.2.2.2", "pf6a")]
ANSW = [(370, 397, "mpr", "pf5a"), (398, 415, "7.2.2", "pf5b"), (416, 548, "7.2.2.1", "pf5c"),
        (549, 655, "7.2.2.2", "pf6a")]
# The merged region offsets under test (README of the v4b-printed-units investigation).
MERGED = {("mpr", "exercise"): 0, ("7.2.2", "exercise"): 28, ("7.2.2.1", "exercise"): 64,
          ("7.2.2.2", "exercise"): 184, ("mpr", "answer"): 343, ("7.2.2", "answer"): 362,
          ("7.2.2.1", "answer"): 296, ("7.2.2.2", "answer"): 364}
HEAD = re.compile(r"^\\(bugonpage|amendpage|improvepage|planforpage) a?4b\.(\d+) (.*) \((\d\d\.\d\d\.\d\d)\)\s*$")


def span(p, spans):
    for lo, hi, sec, d in spans:
        if lo <= p <= hi:
            return sec, d
    return None, None


def main():
    tex, items, out = sys.argv[1:4]
    loc = {}
    for r in csv.DictReader(open(items), delimiter="\t"):
        loc[(r["draft"], r["kind"], int(r["n"]))] = (int(r["folio_first"]), int(r["folio_last"]))
    rows = []
    for ln, line in enumerate(open(tex, encoding="latin-1"), 1):
        m = HEAD.match(line)
        if not m:
            continue
        p, where = int(m.group(2)), m.group(3)
        if "new answer" in where or "new exercise" in where:
            kindhint = "new"
        else:
            kindhint = ""
        for kw, spans, kind in (("exercise", TEXT, "exercise"), ("answer", ANSW, "answer")):
            mm = re.search(kw + r"s? \{?(\d+)", where)
            if not mm:
                continue
            sec, d = span(p, spans)
            if sec is None:
                continue
            n = int(mm.group(1))
            off = MERGED[(sec, kind)]
            got = loc.get((d, kind, n))
            if got is None:
                verdict, lo, hi = "not-located-in-draft", "", ""
            else:
                lo, hi = got
                pred_lo, pred_hi = lo + off, hi + off
                verdict = ("first-page" if p == pred_lo else
                           "continuation" if pred_lo < p <= pred_hi else "DISAGREES")
            rows.append((f"err4b.textxt:{ln}", p, sec, kind, n, d, lo, hi, off,
                         "" if lo == "" else p - lo, verdict, kindhint, where))
    with open(out, "w") as fh:
        fh.write("errata_line\tprinted_page\tsection\tkind\tn\tdraft\tdraft_first\tdraft_last\t"
                 "merged_offset\tmy_offset\tverdict\tnote\thead_location\n")
        for r in rows:
            fh.write("\t".join(map(str, r)) + "\n")


if __name__ == "__main__":
    main()

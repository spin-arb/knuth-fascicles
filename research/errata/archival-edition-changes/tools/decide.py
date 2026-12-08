#!/usr/bin/env python3
"""Measurements for the archival edition-change decision (LOG.md, frozen rule D1-D3).

Run from the repository root with the three files rendered to sources/cache/<f>.pdf and dumped
with `pdftotext -layout` to sources/cache/<f>.layout.txt (README.md, Rebuild). Reads the heads
tables in data/ (from the unchanged all1-prepre extractor) and prints, per file: head counts by
the extractor and by an independent line-start count of the layout dump; kinds and date span;
and the D2 pagination tests against the next edition's contents (research/errata/
v1-v3-contents-units) and, for Volume 2, the second edition's own contents (data/contents-v2e2.tsv).
"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[2]
FILES = {"err1-2e": ("v1", 1), "err2-2e": ("v2", 2), "err3-1e": ("v3", 3)}
LINE = re.compile(r"^\s*x?Page [0-9ivxlc]+\b")
DATED = re.compile(r"\d\d (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) 1[6-9]\d\d\s*$")


def contents(path):
    with open(path) as f:
        return {r["unit"]: int(r["start"]) for r in csv.DictReader(f, delimiter="\t")}


def arabic(p):
    return int(p) if p.isdigit() else None


def main():
    for f, (work, n) in FILES.items():
        heads = list(csv.DictReader(open(HERE / "data" / f"{f}.heads.tsv"), delimiter="\t"))
        # the worked examples are the first three heads (page 666 lines 1-3); err2-2e has a real
        # entry on page 666 (Appendix B), so filter by ordinal, not by page
        entries = [h for h in heads if int(h["ord"]) > 3]
        lay = (ROOT / "sources" / "cache" / f"{f}.layout.txt").read_text(errors="replace")
        indep = sum(1 for ln in lay.splitlines() if LINE.match(ln))
        dated = sum(1 for ln in lay.splitlines() if DATED.search(ln))
        kinds = {}
        for h in entries:
            kinds[h["kind"]] = kinds.get(h["kind"], 0) + 1
        dates = sorted(h["date"] for h in entries if h["date"] != "unknown")
        nd = sum(1 for h in entries if h["date"] == "unknown")
        print(f"== {f}: {len(heads)} heads by extractor, {indep} layout lines starting x?Page, "
              f"{dated} layout lines ending in a date; "
              f"{len(entries)} entries after the 3 worked examples")
        print(f"   kinds {dict(sorted(kinds.items()))}; dates {dates[0]} .. {dates[-1]}; "
              f"{nd} heads with no parsed date")
        loc = lambda h: h["location"].lower()
        ans = [arabic(h["page"]) for h in entries if "answer" in loc(h) and arabic(h["page"])]
        exe = [arabic(h["page"]) for h in entries
               if "exercise" in loc(h) and "answer" not in loc(h) and arabic(h["page"])]
        top = max(arabic(h["page"]) or 0 for h in entries)
        nxt = contents(ROOT / "research/errata/v1-v3-contents-units/data" / f"contents-v{n}.tsv")
        print(f"   answer-keyed heads {len(ans)} (pages {min(ans)}-{max(ans)}); text-exercise-keyed "
              f"heads {len(exe)} (pages {min(exe)}-{max(exe)}); highest page {top}")
        print(f"   D2b internal: text-exercise heads past the first answer head: "
              f"{sum(1 for p in exe if p >= min(ans))}")
        a2 = nxt["answers"]
        print(f"   D2b against the next edition ({work}, Answers from p.{a2}, index p.{nxt['index']}): "
              f"answer-keyed heads before p.{a2}: {sum(1 for p in ans if p < a2)} of {len(ans)}")
        if f == "err2-2e":
            own = contents(HERE / "data" / "contents-v2e2.tsv")
            a1 = own["answers"]
            print(f"   D2a against the second edition's contents (Answers p.{a1}-{own['app-a']-1}): "
                  f"answer-keyed heads inside: {sum(1 for p in ans if a1 <= p < own['app-a'])} of "
                  f"{len(ans)}; text-exercise heads before p.{a1}: "
                  f"{sum(1 for p in exe if p < a1)} of {len(exe)}; highest page {top} vs 2e index "
                  f"p.{own['index']} and 3e index p.{nxt['index']}")


if __name__ == "__main__":
    sys.exit(main())

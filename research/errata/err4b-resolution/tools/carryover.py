#!/usr/bin/env python3
"""Pair err4b entries with err4f5/err4f6 entries whose change bodies are the same text.

An err4b entry is a carry-over when some fascicle entry's change body agrees with it after
whitespace normalisation at difflib ratio >= THRESH (default 0.98; the first argument overrides).
At 0.9 only one-line rating changes ('[22] becomes [23]') pair up, by template, not by content. Pairs are evidence for the 4B row's section, item and concepts (through the fascicle row);
they are not themselves the location.
Output TSV: err4b ordinal, 4B page, location, date, fascicle file, ordinal, page, location, date, ratio.
Usage: carryover.py [THRESH]  (from the repository root)
"""
import difflib
import importlib.util
import re
import sys

THRESH = float(sys.argv[1]) if len(sys.argv) > 1 else 0.98

spec = importlib.util.spec_from_file_location(
    "entries", "research/errata/err4f6-resolution/tools/entries.py")
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)


def bodies(name):
    path = "sources/knuth/errata/%s.textxt" % name
    lines = open(path, encoding="latin-1").read().split("\n")
    out = []
    for n, e in enumerate(E.entries(path), 1):
        a, b = e["body"]
        text = re.sub(r"\s+", " ", " ".join(lines[a - 1:b])).strip()  # b = 0-based \\endchange index
        out.append((n, e, text))
    return out


def main():
    b4 = bodies("err4b")
    fas = [(f, x) for f in ("err4f5", "err4f6") for x in bodies(f)[4:]]
    print("ord4b\tpage4b\tloc4b\tdate4b\tfile\tord\tpage\tloc\tdate\tratio")
    for n, e, t in b4[4:]:
        best = None
        for f, (m, g, u) in fas:
            if abs(len(t) - len(u)) > 0.3 * max(len(t), len(u), 1):
                continue
            sm = difflib.SequenceMatcher(None, t, u, autojunk=False)
            if sm.real_quick_ratio() < 0.85 or sm.quick_ratio() < 0.85:
                continue
            r = sm.ratio()
            if best is None or r > best[0]:
                best = (r, f, m, g)
        if best and t and best[0] >= THRESH:
            r, f, m, g = best
            print("\t".join(map(str, (n, e["page"], e["loc"], e["date"], f, m, g["page"],
                                       g["loc"], g["date"], "%.3f" % r))))


if __name__ == "__main__":
    main()

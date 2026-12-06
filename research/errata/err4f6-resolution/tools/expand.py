#!/usr/bin/env python3
"""Expand compact annotation lines (stdin) into rows appended to data/annotations.tsv.

Compact form, '|'-separated: ord|unit|item|nature|concepts|incorporated|standing|summary[|unrecorded]
Shorthands: unit S = v4f6:7.2.2.2, P = v4f6:preface, W = v4f6 (whole fascicle or front matter),
I = v4f6:index; item eN = exercise N, aN = answer N, qN = equation (N), fN = figure N,
tN = table N, xL = algorithm L, hL = theorem L, pP:lL or pP = page/line (all prefixed v4f6);
incorporated U = 'unknown (the file gives no incorporation note)', N = 'not applicable
(fascicle-only)'; standing o = observed, p = provisional; concepts '-' = none.
"""
import os
import re
import sys

ANN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "annotations.tsv")
HEADER = "ord\tunit\titem\tnature\tconcepts\tincorporated\tstanding\tsummary\tunrecorded_targets\n"
UNITS = {"S": "v4f6:7.2.2.2", "P": "v4f6:preface", "W": "v4f6", "I": "v4f6:index"}
KINDS = {"e": "ex", "a": "ans", "q": "eq", "f": "fig", "t": "table", "x": "alg", "h": "thm"}
INC = {"U": "unknown (the file gives no incorporation note)", "N": "not applicable (fascicle-only)"}


def item(s):
    if s.startswith("p"):
        return "v4f6:" + s
    return "v4f6:7.2.2.2:%s-%s" % (KINDS[s[0]], s[1:])


def main():
    new = not os.path.exists(ANN)
    with open(ANN, "a") as out:
        if new:
            out.write(HEADER)
        for line in sys.stdin:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            f = line.split("|")
            assert len(f) <= 9, ("a summary may not contain |", line)
            f += [""] * (9 - len(f))
            o, u, it, nat, con, inc, st, summ, unrec = [x.strip() for x in f[:9]]
            row = [o, UNITS.get(u, u), item(it), nat, "none" if con == "-" else con,
                   INC.get(inc, inc), {"o": "observed", "p": "provisional"}.get(st, st), summ, unrec]
            assert re.fullmatch(r"\d+", o) and "\t" not in line, line
            out.write("\t".join(row) + "\n")


if __name__ == "__main__":
    main()

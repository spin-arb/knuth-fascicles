#!/usr/bin/env python3
"""Knuth's programs page as an implementation oracle: program -> TAOCP algorithm/section/exercise.

Input: the pinned programs.html (sources/registry.tsv, fetched into sources/cache/ and digest-
checked). Each <dt> names one or more programs (with their file links); the following <dd> is
Knuth's one-line description. Output TSV, one row per program file:
  program, file, entry (index of the dt/dd pair), algorithms, sections, exercises, description

`algorithms` lists every "Algorithm N.N.NL" the description names (Knuth's own attribution);
`sections` and `exercises` likewise. A description that names none is still listed (its link to
TAOCP, if any, is unknown from this page). Descriptions are Knuth's catalogue lines, kept as the
identifying label of a public software listing.
Usage: programs_oracle.py programs.html > out.tsv
"""

import html
import re
import sys

ALG = re.compile(r"Algorithms?\s+((?:\d+\.)+\d+[A-Z][+$′']?(?:\s*(?:and|,)\s*(?:(?:\d+\.)+\d+)?[A-Z][+$′']?(?![a-z]))*)")
ONE = re.compile(r"((?:\d+\.)+\d+)?([A-Z][+$′']?)")  # a bare letter only after "and"/","
SEC = re.compile(r"[Ss]ection\s+((?:\d+\.)+\d+)")
EX = re.compile(r"exercises?\s+((?:\d+\.)+\d+)\s*-{1,3}\s*(\d+)")


def algorithms(desc):
    out = []
    for m in ALG.finditer(desc):
        base = None
        for part in re.split(r"\s*(?:and|,)\s*", m.group(1)):
            mm = ONE.fullmatch(part.strip())
            if not mm:
                continue
            base = mm.group(1) or base
            if base:
                out.append(base + mm.group(2))
    return out


def main(path):
    t = open(path, encoding="latin-1").read()
    t = t.replace("\r", "")
    # Not every <dt> is opened or closed on this page (HAMSAT has a bare </dt>), so split on
    # <dt>, then on </dd>: each piece is "names <dd> description".
    pairs = []
    for chunk in re.split(r"<dt>", t)[1:]:
        chunk = re.split(r"</dl>", chunk)[0]
        for piece in chunk.split("</dd>"):
            dt, sep, dd = piece.partition("<dd>")
            if sep:
                pairs.append((dt, dd))
    print("program\tfile\tentry\talgorithms\tsections\texercises\tdescription")
    for i, (dt, dd) in enumerate(pairs, 1):
        desc = " ".join(html.unescape(re.sub(r"<[^>]+>", "", dd)).split())
        desc = desc.replace("--", "-")
        algs = ";".join(algorithms(desc))
        secs = ";".join(SEC.findall(desc))
        exs = ";".join(f"{a}-{b}" for a, b in EX.findall(desc))
        for href, name in re.findall(r'<a href="([^"]+)">([^<]+)</a>', dt):
            print("\t".join([html.unescape(name).strip(), href, str(i), algs, secs, exs,
                             desc[:300]]))


if __name__ == "__main__":
    main(sys.argv[1])

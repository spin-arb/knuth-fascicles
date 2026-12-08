#!/usr/bin/env python3
"""Volume 2 answer-page anchors and the frozen sandwich rule (LOG.md, 2026-12-08 10:20Z).

An anchor is (page, section): independent evidence that the answer page carries part of that
section's answers.
  A1  Appendix C (Knuth's free 2-appc.ps.gz, as tabulated in
      research/inventory/initial-research-surface/data/appc-index.tsv): an algorithm, program or
      theorem labelled with section S stated on an answer page (538-725); every page of a range.
      Also the Appendix C amendments of all2-pre itself (pp.735-736 entries), listed in EXTRA.
  A2  data/pairs.tsv: an answer entry tied to a text-page entry of the same list for the same
      exercise number, changed in a matching way.
  A3  err2.textxt rows already `observed` in a section on an answer page (their own evidence), read
      from the base commit given on the command line, so this investigation's own upgrades are
      never used as anchors.
T1: anchors must be monotone (contents order never decreases as the page grows). Violations are
printed and the run fails.
Rule S: a row on answer page p is decided for section S iff S has anchors at pages a < p < b.

Usage (repository root): answer_sections.py BASE_COMMIT [--tsv data/answer-anchors.tsv]
"""
import argparse
import csv
import io
import subprocess
import sys

CONTENTS = "research/errata/v1-v3-contents-units/data/contents-v2.tsv"
APPC = "research/inventory/initial-research-surface/data/appc-index.tsv"
PAIRS = "research/errata/all2-pre-resolution/data/pairs.tsv"
FIRST, LAST = 538, 725
# Appendix C entries added or corrected by all2-pre (pp.735-736 new entries, p.735 corrections), each
# observed in the list: (section, label, pages on answer pages, source row)
EXTRA = [("4.3.1", "Program A'", [623], "all2-pre.ps.gz:167"),
         ("4.3.1", "Program B", [624], "all2-pre.ps.gz:167"),
         ("4.3.1", "Program D", [626], "all2-pre.ps.gz:168"),
         ("4.5.4", "Algorithm F", [659, 660], "all2-pre.ps.gz:168")]


def order():
    rows = list(csv.DictReader(open(CONTENTS), delimiter="\t"))
    return {r["unit"]: i for i, r in enumerate(rows)}


def pages_of(spec):
    out = []
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-")
            a, b = int(a), int(b)
            if b < a:      # a malformed range in the index sheet is not used
                continue
            out.extend(range(a, b + 1))
        elif part:
            out.append(int(part))
    return out


def anchors(base):
    out = []
    for r in csv.DictReader(open(APPC), delimiter="\t"):
        if r["work"] != "v2":
            continue
        for p in pages_of(r["pages"]):
            if FIRST <= p <= LAST:
                out.append((p, r["section"], "A1", "appc %s %s" % (r["kind"], r["label"])))
    for sec, label, pages, src in EXTRA:
        for p in pages:
            out.append((p, sec, "A1", "appc amendment %s (%s)" % (label, src)))
    for r in csv.DictReader(open(PAIRS), delimiter="\t"):
        out.append((int(r["answer_page"]), r["section"], "A2",
                    "%s ~ %s (exercise %s)" % (r["answer_row"], r["text_row"], r["exercise"])))
    for f in ("p537-737.tsv",):
        txt = subprocess.run(["git", "show", "%s:inventory/errata/err2.textxt/%s" % (base, f)],
                             capture_output=True, text=True, check=True).stdout
        for r in csv.DictReader(io.StringIO(txt), delimiter="\t"):
            p = int(r["page"])
            if (FIRST <= p <= LAST and r["standing"] == "observed"
                    and r["unit"] not in ("v2:answers",)):
                out.append((p, r["unit"][3:], "A3", "%s observed at base" % r["id"]))
    return sorted(out, key=lambda a: (a[0], a[1]))


def check_monotone(anc, rank):
    bad = []
    for i, (p, s, k, e) in enumerate(anc):
        for q, t, k2, e2 in anc[i + 1:]:
            if q > p and rank[t] < rank[s]:
                bad.append(((p, s, e), (q, t, e2)))
    return bad


def spans(anc):
    sp = {}
    for p, s, _, _ in anc:
        lo, hi = sp.get(s, (p, p))
        sp[s] = (min(lo, p), max(hi, p))
    return sp


def decide(sp, section, page):
    """Rule S: True iff section has anchors strictly on both sides of page."""
    if section not in sp:
        return False
    lo, hi = sp[section]
    return lo < page < hi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("base")
    ap.add_argument("--tsv")
    a = ap.parse_args()
    rank = order()
    anc = anchors(a.base)
    for p, s, k, e in anc:
        assert s in rank, (p, s, e)
    bad = check_monotone(anc, rank)
    for b in bad:
        print("T1 violation:", b, file=sys.stderr)
    if a.tsv:
        with open(a.tsv, "w") as fh:
            fh.write("page\tsection\tkind\tevidence\n")
            for p, s, k, e in anc:
                fh.write("%d\t%s\t%s\t%s\n" % (p, s, k, e))
    sp = spans(anc)
    for s in sorted(sp, key=lambda s: rank[s]):
        print("%-10s %d-%d" % (s, *sp[s]))
    print("anchors", len(anc), "T1 violations", len(bad))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()

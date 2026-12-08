#!/usr/bin/env python3
"""Volume 2 answer-page anchors for all2-prepre and the frozen sandwich rule (LOG.md, 11:20Z and 12:40Z).

An anchor is (page, section): independent evidence that the answer page carries part of that
section's answers.
  B1  every anchor of research/errata/all2-pre-resolution/data/answer-anchors.tsv as committed at
      the base commit given on the command line (Appendix C, all2-pre's pairs, err2's observed rows).
  B2  data/pairs.tsv: an answer entry of this list tied to a text-page entry of this list for the
      same exercise number, changed in a matching way.
  B3  a head of this list that names the section of the answer it changes (SELF_NAMED).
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
PAIRS = "research/errata/all2-prepre-resolution/data/pairs.tsv"
PRIOR = "research/errata/all2-pre-resolution/data/answer-anchors.tsv"
FIRST, LAST = 538, 725
# B3: (section, page, source row, head)
SELF_NAMED = [("4.5.1", 638, "all2-prepre.ps.gz:451", "Page 638 answer 4.5.1-1")]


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
    txt = subprocess.run(["git", "show", "%s:%s" % (base, PRIOR)],
                         capture_output=True, text=True, check=True).stdout
    for r in csv.DictReader(io.StringIO(txt), delimiter="\t"):
        out.append((int(r["page"]), r["section"], "B1",
                    "all2-pre anchor %s: %s" % (r["kind"], r["evidence"])))
    for r in csv.DictReader(open(PAIRS), delimiter="\t"):
        out.append((int(r["answer_page"]), r["section"], "B2",
                    "%s ~ %s (exercise %s)" % (r["answer_row"], r["text_row"], r["exercise"])))
    for sec, p, src, head in SELF_NAMED:
        out.append((p, sec, "B3", "%s names the section (%s)" % (src, head)))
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

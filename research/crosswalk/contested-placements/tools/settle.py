#!/usr/bin/env python3
"""Apply the contested-placements outcomes to inventory/concepts/ and log each change.

Text-level edits of single-line facet entries (the records keep their own formatting). Every
removed or replaced facet line is written verbatim to data/withdrawals.tsv or data/changes.tsv
before the record is rewritten, so the record's history survives the removal.

Usage: settle.py REPO_ROOT
"""
import csv
import os
import re
import sys

PIN = ("MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked)")
STAMP = "settled 2026-12-08, research/crosswalk/contested-placements"

WITHDRAW = {
    ("two-adic-integers", "11E95"): (
        "two readers in separate investigations (pf1a-facets-second-reader; "
        "prefascicle-corrections-second-reader) and this third reading find 11E95 '\\(p\\)-adic "
        "theory' under 11Exx 'Forms and linear algebraic groups' (the p-adic theory of quadratic "
        "forms) outside the concept: pf1a p.2 and p.21 use 2-adic integers as infinite bit strings "
        "on which bitwise operations act, with no form or group; no SKOS relation holds"),
    ("two-adic-integers", "11D88"): (
        "two readers in separate investigations and this third reading find 11D88 '\\(p\\)-adic and "
        "power series fields' under 11Dxx 'Diophantine equations' outside the concept: pf1a "
        "pp.2, 9, 21, 52 pose no Diophantine equation; no SKOS relation holds"),
    ("family-algebra", "05A18"): (
        "two readers in separate investigations (pf1b-msc-second-reader; "
        "prefascicle-corrections-second-reader) and this third reading find 05A18 'Partitions of "
        "sets' outside the concept: pf1b exercise 203 (p.70) defines union, join, meet and delta "
        "on families of subsets, which are not partitions; 06E30 remains the record's placement"),
}

DIVISION = {
    "multiple-precision-division": "the record's subject, estimating and correcting one quotient digit of a multiple-precision division",
    "leading-digit-quotient-estimate": "the record's subject, the trial quotient digit q-hat of err2.textxt 2.271 eq. (2), a computer-arithmetic step",
    "two-leading-digit-quotient-estimate": "the record's subject, the sharper trial quotient of err2.textxt 2.271 eq. (3), a computer-arithmetic step",
    "theorem-4-3-1b": "the record's subject, Theorem B's bound on the error of the trial quotient digit used by step D3 (err2.textxt 2.271, 2.272)",
}

KEEP_RELIABILITY = (
    "; " + STAMP + ": kept (objection fails): code, label and description 'Reliability and life "
    "testing [See also 90B25]' re-read in " + PIN + "; 90B25 in turn says '[See also 60K10, "
    "62N05]'; the 2026-12-07 objection is one of containment (62Nxx is statistical inference on "
    "lifetimes, pf1b pp.9-10 compute an exact probability), but relatedMatch asserts association, "
    "not containment, and pf1b p.9 names the polynomial a reliability polynomial, the probability "
    "that a system of independent components works, which is the reliability function that "
    "62N05 and the 90B25 it cites study; the 2026-12-08 reader's answer stands; no withdrawal "
    "(only one reader rejects it)")

NQ_PIN = ("Special:EntityData Q623317 lastrevid 2559598561 (data/q623317.json, sha256 c702d3c9…, "
          "2026-12-08) and the Wikipedia API answer (data/wp-query.json: en:N-queens_problem "
          "redirects to 'Eight queens puzzle', rev 1364646763, wikibase_item Q623317), with the "
          "article's raw wikitext rev 1364646763 (sha256 7976bab3bb45…; headings in "
          "data/eight-queens-headings.tsv)")
KEEP_NQ = (
    "; " + STAMP + ": kept closeMatch and raised to observed: re-read in " + NQ_PIN + "; the item's "
    "English aliases include 'N queens problem' and 'N queens puzzle', the general problem's own "
    "title redirects to this article, and the article has sections 'Existence of solutions' and "
    "'Counting solutions for other sizes n'; pf5b p.3 poses n queens on an n x n board; the "
    "narrowMatch objection rested on the title and description alone and fails once the body and "
    "aliases are read; closeMatch now has three readings (first placement, "
    "prefascicle-corrections-second-reader, this one)")


def main():
    root = sys.argv[1]
    here = os.path.join(root, "research/crosswalk/contested-placements/data")
    wd = open(os.path.join(here, "withdrawals.tsv"), "w", encoding="utf-8")
    ch = open(os.path.join(here, "changes.tsv"), "w", encoding="utf-8")
    wd.write("concept\tscheme\tcode\treason\tremoved_line\n")
    ch.write("concept\tscheme\tcode\taction\told_line\tnew_line\n")

    def path(c):
        return os.path.join(root, "inventory/concepts", c + ".toml")

    def rw(c, fn):
        p = path(c)
        lines = open(p, encoding="utf-8").read().split("\n")
        out = fn(lines)
        open(p, "w", encoding="utf-8").write("\n".join(out))

    for (c, code), reason in WITHDRAW.items():
        def f(lines, code=code, c=c, reason=reason):
            out, hit = [], 0
            for ln in lines:
                if re.match(r'\s*\{ scheme = "msc2020", code = "%s",' % code, ln):
                    wd.write(f"{c}\tmsc2020\t{code}\t{reason}\t{ln.strip()}\n")
                    hit += 1
                    continue
                out.append(ln)
            assert hit == 1, (c, code, hit)
            return out
        rw(c, f)

    for c, subject in DIVISION.items():
        def f(lines, c=c, subject=subject):
            out, hit = [], 0
            for ln in lines:
                if re.match(r'\s*\{ scheme = "msc2020", code = "11A63",', ln):
                    hit += 1
                    assert 'match = "broadMatch", standing = "provisional"' in ln
                    new = ln.replace('match = "broadMatch", standing = "provisional"',
                                     'match = "relatedMatch", standing = "observed"')
                    new = new.replace('" },', "; " + STAMP + ": corrected broadMatch -> relatedMatch: "
                        "code, label and description 'Radix representation; digital problems "
                        "\\\\{For metric results, see 11K16\\\\}' re-read in " + PIN + "; the "
                        "objection holds against containment (a number-theory class of digit "
                        "problems does not contain " + subject + ") but the record works throughout "
                        "on radix-b digit expansions of u and v (err2.textxt 2.271 cluster, "
                        "26.05.14), so association holds, as the 2026-12-08 reader recommended; "
                        "two readers\" },", 1)
                    add = ('  { scheme = "msc2020", code = "65Y04", match = "broadMatch", standing = '
                           '"observed", evidence = "code, label and description \'Numerical '
                           'algorithms for computer arithmetic, etc. [See also 68M07]\' read in '
                           + PIN + "; recommended by the 2026-12-08 second reading "
                           "(research/crosswalk/printed-facets-second-reader/data/judgements.tsv) "
                           "and adopted by " + STAMP + " after reading err2.textxt 2.271-2.272 "
                           "(26.05.14): the class is the subject of algorithms for computer "
                           "arithmetic and contains " + subject + "; floating-point-rounding already "
                           "sits there; two readers; match strength is a classification "
                           'judgement" },')
                    ch.write(f"{c}\tmsc2020\t11A63\tcorrected broadMatch->relatedMatch\t{ln.strip()}\t{new.strip()}\n")
                    ch.write(f"{c}\tmsc2020\t65Y04\tadded broadMatch\t\t{add.strip()}\n")
                    out += [new, add]
                    continue
                out.append(ln)
            assert hit == 1, (c, hit)
            return out
        rw(c, f)

    for c, code, scheme, text, raise_ in [
        ("reliability-polynomial", "62N05", "msc2020", KEEP_RELIABILITY, False),
        ("n-queens-problem", "en:Eight_queens_puzzle", "wikipedia", KEEP_NQ, True),
        ("n-queens-problem", "Q623317", "wikidata", KEEP_NQ, True),
    ]:
        def f(lines, c=c, code=code, scheme=scheme, text=text, raise_=raise_):
            out, hit = [], 0
            for ln in lines:
                if re.match(r'\s*\{ scheme = "%s", code = "%s",' % (scheme, re.escape(code)), ln):
                    hit += 1
                    new = ln
                    if raise_:
                        assert 'standing = "provisional"' in new
                        new = new.replace('standing = "provisional"', 'standing = "observed"', 1)
                    assert new.rstrip().endswith('" }') or new.rstrip().endswith('" },')
                    i = new.rindex('" }')
                    new = new[:i] + text + new[i:]
                    ch.write(f"{c}\t{scheme}\t{code}\tkept{' (raised to observed)' if raise_ else ''}\t{ln.strip()}\t{new.strip()}\n")
                    out.append(new)
                    continue
                out.append(ln)
            assert hit == 1, (c, code, hit)
            return out
        rw(c, f)
    wd.close(); ch.close()


if __name__ == "__main__":
    main()

# errata-resolution--all2-prepre-resolution: Knuth's earliest Volume 2 (3rd edition) errata, 1997-2011

**Question.** Resolve every entry of the archival list `all2-prepre.ps.gz` ("Earliest errata to
Volume 2 (3rd edition)": the notes Knuth kept in his copy from the first printing of 1997 until
January 2011; all made in later printings) into `inventory/errata/all2-prepre.ps.gz/` rows, as
all2-pre was (`research/errata/all2-pre-resolution/`), and use the list's exercise/answer pairs as
further Volume 2 answer-section anchors.

**Frozen rule and budget:** [LOG.md](LOG.md) (frozen 11:20Z before any entry body was read; two
amendments recorded at 12:40Z after reading and before any row was built, with their reasons).

## Method

Source: `sources/registry.tsv` row `all2-prepre.ps.gz` (229,396 bytes), fetched into the gitignored
`sources/cache/` and digest-checked (match); rendered with `gs -q -sDEVICE=pdfwrite` (50 pages).
`tools/heads.py` (the all2-pre extractor, file name changed) finds 545 heads by layout: 4
page-0.666 worked examples and 541 entries (8 front matter, 326 text pages 1-537, 200 answer pages
538-725, 7 appendices and index). Kind follows the list's typography (bug mark, dotted leader,
smaller slanted head, else amendment). Entry bodies were read from a scratch pdfminer text dump of
the same rendering (not committed); `data/annotations.psv` holds our location spec, nature,
concept link and own-words summary per entry; `tools/build_rows.py` joins them.

**Text pages** are placed by the Volume 2 contents spans pinned by
`research/errata/v1-v3-contents-units/data/contents-v2.tsv`. Two rows on shared start pages are
decided by a named exercise (3.2.1.3-8 on p.26, 4.6.3-42 on p.485); 11 bare-line rows on shared
start pages stay `provisional`. Front matter (pp.iv-xiii) has the work-level unit `v2` with a page
item. The index entry headed p.735 is placed in `v2:index`: in the printings this list covers the
index began there, as the list's own p.735 entry says when it moves it to p.737 for the new
Appendix C.

**Answer pages (538-725).** `tools/answer_sections.py` takes all2-pre's 54 anchors as committed at
the base (B1), adds 14 answer rows of 13 exercise/answer pairs from this list (B2, `data/pairs.tsv`,
all same-day except one two days apart) and one head that names its section, answer 4.5.1-1 on
p.638 (B3). 69 anchors cover 22 answer sections; test T1 (section order never decreases as the
page grows) holds with 0 violations. Rule S places a row in section S when S is anchored on pages
strictly before and after it. New anchors: 3.1 (p.542), 3.3.2 (pp.565-566), 3.3.3 (p.572), 3.3.4
(pp.578, 582), 3.4.2 (p.593), 4.2.1 (p.613), 4.3.1 (p.625), 4.3.2 (p.631), 4.4 (p.636), 4.5.1
(p.638), 4.5.2 (p.645), 4.6.1 (p.677), 4.6.3 (p.698); 3.1, 3.4.2, 4.2.1, 4.3.2 and 4.5.1
had none before. `data/answer-anchors.tsv` lists every anchor with its evidence.

## Result

541 rows: 230 bugs, 172 amendments, 136 improvements, 3 plans; dated 22 August 1997 to 7 January
2011. By file: `piv-xiii.tsv` 8, `p1-193.tsv` 100, `p194-537.tsv` 226, `p538-725.tsv` 200,
`p726-737.tsv` 7.

| standing | basis | rows |
|---|---|---|
| observed | contents span (text, appendices) | 319 |
| observed | shared start page, decided by a named exercise | 2 |
| observed | front matter by page | 8 |
| observed | early index page (the list's own statement) | 1 |
| observed | answer matched to its exercise (pair) | 14 |
| observed | rule S (anchored on both sides) | 51 |
| observed | item identity (4.5.1-1 named; 4.5.2-34 on all2-pre's pair page) | 2 |
| observed | Answers zone only (section undecided) | 11 |
| provisional | answer section by numbering and topic | 122 |
| provisional | shared start page, bare lines | 11 |

408 observed, 133 provisional. 36 rows link existing concept records: `ran-array-generator` (the
2002 rewrite of ran_start in C and FORTRAN and its test values, 3.6 and its answers),
`multiple-precision-division` (Algorithm D's q-hat test, normalization and Program D, 4.3.1),
`binary-gcd-algorithm` (Vallee's analysis, 4.5.2), `floating-point-rounding` (subnormals and NaNs).

What the list itself shows: Knuth's first-printing changes cluster on Algorithm D and Program D
(January 1998 and February 2005: the test q-hat >= b and the normalizing factor floor(b/(v+1)));
the 2002 ran_start rewrite after Brent and Gimeno reaches pp.186-188, 601-602 and the test output;
the 1999 CODATA update of Avogadro's and Planck's constants runs through 4.2.1, 4.2.2 and answer
4.2.1-1; Neill Clift's addition-chain computations (2005-2009) replace tables c(r) and d(r) and
exercise 4.6.3-42; the Agrawal-Kayal-Saxena primality theorem enters 4.5.4 (2005); the record of
Mersenne primes found by GIMPS (1998-2009) is kept as a plan entry.

## Checks

- Second extraction of every head with `pdftotext -layout` (poppler, independent of pdfminer):
  `tools/check_heads.py`, 545 of 545 heads agree on page, date and bug mark; the count is
  re-derived by that extraction. Three poppler renderings of heads peculiar to this list are
  accepted and named in the checker (several spaces after `Page`, `Page 620Xnear`, `Pagep 641`).
- Seeded sample (seed 20261208) of 20 entries (ords 37, 63, 73, 125, 136, 176, 216, 244, 275,
  329, 342, 378, 383, 406, 453, 463, 494, 528, 535, 545) checked on page images rendered with
  Ghostscript: kind (mark, upright or slanted head), page and location agree for all 20; one
  summary was corrected from the image (row 453: (2^p - 1) becomes (p^2 - 1)).
- `python3 software/validate/validate.py`: 0 problems. Author check only; no second reader.

## Findings for others

- Answer 32 on p.571 belongs to 3.3.2 (3.3.3's new answer 3 is on p.572), so pp.569-571 hold 3.3.2's
  answers. all2-pre.ps.gz:121 (p.569, provisional in 3.3.3) is then probably in 3.3.2.
- Rule S with the new anchors would decide 3 provisional rows elsewhere: all2-pre.ps.gz:122
  (p.579, 3.3.4), err2.textxt:103 (p.693, 4.6.3) and err2.textxt:104 (p.697, 4.6.3). Not applied
  here (separate holds); listed for an upgrade step.
- New exercise 3.4.2-18 (2010-05-26) and new answer 18 on p.592 (2003-11-22) match in content but
  not in date; the p.551 line-2 change and the rewritten exercise 3.2.1.3-8 share a date and topic
  but the head names no answer number. Neither is used as an anchor.
- Three entries apply only to some printings: p.507's display (53) in the 4th printing only,
  p.529's spurious line in the 15th-17th, and p.591's duplicated top line in the 5th-14th.
- The Mersenne-prime plan entry (p.409) lists eleven primes found 1998-2008 with discoverers;
  the list notes the printed page is updated only occasionally.

## Rebuild

From the repository root with the source rendered as above:
`python3 -I research/errata/all2-prepre-resolution/tools/heads.py --tsv research/errata/all2-prepre-resolution/data/heads.tsv`,
`python3 -I research/errata/all2-prepre-resolution/tools/answer_sections.py 686c575e255f55943001d35224029568b26a7738 --tsv research/errata/all2-prepre-resolution/data/answer-anchors.tsv`,
`python3 -I research/errata/all2-prepre-resolution/tools/build_rows.py 686c575e255f55943001d35224029568b26a7738`,
`python3 -I research/errata/all2-prepre-resolution/tools/check_heads.py`.

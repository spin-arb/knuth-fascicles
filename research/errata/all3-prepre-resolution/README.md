# errata-resolution--all3-prepre-resolution: Knuth's earliest Volume 3 errata (1998-2011)

**Question.** Resolve every entry of the archival list `all3-prepre.ps.gz` ("Earliest errata to
Volume 3 (2nd edition)": the notes Knuth kept in his copy from the first printing of 1998 until the
27th printing of 2011; last updated 16 August 2022; every change has been made in later printings)
into `inventory/errata/all3-prepre.ps.gz/` rows, as all2-pre was
(`research/errata/all2-pre-resolution/`), and place answer-page rows in sections where a frozen
anchor rule decides them.

**Frozen rule and budget:** [LOG.md](LOG.md) (frozen 10:58Z before any entry body was read; two
amendments recorded at 11:03Z before rows were built, with their reasons).

## Method

Source: `sources/registry.tsv` row `all3-prepre.ps.gz` (225,744 bytes), fetched from Knuth's site
into the gitignored `sources/cache/` and digest-checked (match); rendered with
`gs -q -sDEVICE=pdfwrite` (43 pages). `tools/heads.py` (the all2-pre extractor, file name changed)
finds 495 heads by layout: 4 worked examples on the introduction page and 491 entries (6 roman-page,
301 text-page, 176 answer-page, 8 appendix/index-page). Kind comes from the list's typography (bug
mark, dotted leader, smaller slanted head, else amendment). Entry bodies were read from a scratch
text dump of the same rendering (not committed), with page images where the dump lost mathematics;
`data/annotations.psv` holds our location spec, nature, concept link and own-words summary per
entry; `tools/build_rows.py` joins them with the heads and decides standing.

**Text pages** are placed by the Volume 3 contents spans pinned by
`research/errata/v1-v3-contents-units/data/contents-v3.tsv`. On a start page shared with the
previous section, a named exercise decides the side (exercises close a section): 11 rows are placed
so (for example exercise 28 of 5.1.1 on p.22, exercises 27-29 of 5.1.3 on p.47, exercise 55 of 5.2.2
on p.138, exercise 35 of 5.3.1 on p.197). 10 bare-line rows on shared pages stay `provisional`.
Front matter has the work-level unit `v3` with a page item. The p.757 index entry of 1998 is in
`v3:index`: the list's own 2011 entries say Appendix C was inserted at p.757 in the 27th printing,
moving the index to p.759 (LOG amendment 2).

**Answer pages (584-747).** `tools/answer_sections.py` builds 52 anchors for 16 answer sections:
37 from Appendix C items stated on answer pages (Knuth's free `3-appc.ps.gz`, as tabulated earlier;
one malformed range is not used), 11 exercise/answer pairs of this list (`data/pairs.tsv`: an
answer and a text-page exercise of the same number changed on the same day, every one a new
exercise with its new answer or a matching correction), and 4 err3 rows already observed in a
section. Test T1 (section order never decreases as the page grows) holds for all 52 (0
violations). Rule S places a row in section S when S is anchored on pages strictly before and after
it. One answer whose head names its own section (answer 5.4.6-5) is observed there (amendment 1).
Rows on pp.685-697 whose section numbering and topic do not decide stay in `v3:answers`.
`data/answer-anchors.tsv` lists every anchor with its evidence.

## Result

491 rows: 247 bugs, 132 amendments, 111 improvements, 1 plan (Table 2's constants to be given in
hexadecimal). Dated 16 February 1998 to 7 January 2011.
By file: `p0-xiii.tsv` 6, `p1-247.tsv` 144, `p248-583.tsv` 157, `p584-747.tsv` 176, `p748-759.tsv` 8.

| standing | basis | rows |
|---|---|---|
| observed | contents span (text, appendices, index) | 287 |
| observed | shared start page, decided by a named exercise | 11 |
| observed | front matter by page | 6 |
| observed | earlier-printing index (p.757) | 1 |
| observed | answer matched to its exercise (pair) | 11 |
| observed | rule S (anchored on both sides) | 63 |
| observed | head names the answer's section | 1 |
| observed | Answers zone only (section undecided) | 6 |
| provisional | answer section by numbering and topic | 95 |
| provisional | shared start page, bare line | 10 |

386 observed, 105 provisional. 11 rows link existing concept records (`multiset-permutation` for
the rewritten history of Mersenne's and Prestet's counting rule, `heap`, `involution`,
`oriented-forest`, `mixed-radix-number-system`, `monotone-boolean-function` for the
Korshunov-Sapozhenko asymptotics, `random-binary-tree` for Reed's and Drmota's height results,
`sperners-theorem`).

What the list itself shows: the research problems of the second edition are rerated as they are
solved (Peczarski's S(13)=34 through S(22)=71 for merge insertion; Dor and Zwick on selection; Baik,
Deift and Johansson's n^(1/6) for longest increasing subsequences; Reed and Drmota for random-tree
height; Korshunov and Sapozhenko for monotone Boolean functions); Shellsort's account is rewritten
twice around Ciura's experiments and Tokuda's increments (2001, 2003); replacement selection
(Algorithm R, 4 February 2009) and the Garsia-Wachs algorithm (2004, 2009) get new step-by-step
statements; the history sections gain Mersenne (1636), Prestet (1675), Narayana Pandita (1356),
the Bravais brothers (1837), Zobrist (1970) and Tsetlin (1964), and Frances Holberton's maiden name.

## Checks

- Head count re-derived by a second extraction with `pdftotext -layout` (poppler, independent of
  pdfminer): `tools/check_heads.py` aligns 492 heads on (page, date). Poppler splits 3 heads and
  misplaces 10 bug marks; all 13 were read on Ghostscript page images and agree with pdfminer
  (listed in the checker as image-decided). 0 open disagreements.
- Seeded sample (seed 20261208) of 20 entries (ords 21, 65, 90, 124, 167, 191, 234, 266, 270, 275,
  279, 311, 312, 320, 335, 340, 349, 350, 433, 446) checked on page images: kind (mark, upright or
  slanted head), page and location agree for all 20. Reading the images corrected two summaries
  before integration (ords 268, 294).
- Cross-check with all3-pre (merged meanwhile as #194, resolved independently by a peer): the 91
  observed answer-page rows of the two lists together are monotone in contents order (0 violations).
- `python3 software/validate/validate.py`: 0 problems. Author check only; no second reader.

## Findings for others

- err3.textxt:39 on p.612 (answer 33, provisional in 5.1.4) is now inside this list's 5.1.4 anchors
  (pp.610-614, a pair and Appendix C); rule S would raise it to observed.
- Volume 3 answer sections with no anchor: 5, 5.1.2, 5.2.5, 5.3.2, 5.3.3, 5.4.1-5.4.4, 5.4.6-5.4.9,
  5.5, 6, 6.2.2, 6.2.4, 6.5. The 95 provisional answer rows here sit mostly in these.
- The list's p.757 and p.xiii entries date Appendix C to the 27th printing (January 2011); any
  Volume 3 erratum dated earlier on pp.757-758 belongs to the index.
- Ord 270 applies only to the 13th and 14th printings (a line dropped from the bottom of p.517).
- Ord 88 is an entry declaring a caption not an error (Fig. 16's "short [sic]"), and ord 312 the
  same for the answers' Lewis Carroll quotation; both are rows, with nature `figure` and `history`.

## Rebuild

From the repository root with the source rendered as above:
`python3 -I research/errata/all3-prepre-resolution/tools/heads.py sources/cache/all3-prepre.pdf --tsv research/errata/all3-prepre-resolution/data/heads.tsv`,
`python3 -I research/errata/all3-prepre-resolution/tools/answer_sections.py 686c575e255f55943001d35224029568b26a7738 --tsv research/errata/all3-prepre-resolution/data/answer-anchors.tsv`,
`python3 -I research/errata/all3-prepre-resolution/tools/build_rows.py 686c575e255f55943001d35224029568b26a7738`,
`python3 -I research/errata/all3-prepre-resolution/tools/check_heads.py sources/cache/all3-prepre.pdf`.

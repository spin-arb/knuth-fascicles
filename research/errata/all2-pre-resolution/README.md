# errata-resolution--all2-pre-resolution: Knuth's 2011-2021 Volume 2 errata

**Question.** Resolve every entry of the archival list `all2-pre.ps.gz` ("Errata to Volume 2
(after 2010)": the notes Knuth kept in his copy of the third edition from the 26th printing in
2011 until the 45th printing in 2022; last updated 16 August 2022; every change has been made in
later printings) into `inventory/errata/all2-pre.ps.gz/` rows, as all1-pre was
(`research/errata/all1-pre-resolution/`), and place answer-page rows in sections where a frozen
anchor rule decides them.

**Frozen rule and budget:** [LOG.md](LOG.md) (frozen 10:20Z before any entry was annotated).

## Method

Source: `sources/registry.tsv` row `all2-pre.ps.gz` (132,789 bytes), fetched into the gitignored
`sources/cache/` and digest-checked (match); rendered with `gs -q -sDEVICE=pdfwrite` (19 pages).
`tools/heads.py` (the all1-pre extractor, file name changed) finds 169 heads by layout: 4
page-0.666 worked examples and 165 entries, kind from the list's typography (bug mark, dotted
leader, smaller slanted head type, else amendment). Entry bodies were read from a scratch
`pdftotext -layout` dump of the same rendering (not committed); `data/annotations.psv` holds our
location spec, nature, concept link and own-words summary per entry; `tools/build_rows.py` joins them.

**Text pages** are placed by the Volume 2 contents spans pinned by
`research/errata/v1-v3-contents-units/data/contents-v2.tsv`. Two rows sit on shared start pages
and are decided by a named item: display (3) on p.214 (4.2.1's floating-point representations of
Avogadro's number and Planck's constant) and new exercise 52 on p.379 (exercises close 4.5.3; the
list's own p.xiii entry moves 4.5.4's start to p.380 for the same reason). One bare-line row on
p.214 stays `provisional`, and so do the two quotations appended on p.537, the last page of 4.7's
span, which may be the answers' opening page. Front-matter rows (pp.vii-xiii and the dust
jacket's page 0) have the work-level unit `v2` with a page item.

**Answer pages (538-725).** `tools/answer_sections.py` builds 54 anchors for 17 answer sections:
Appendix C items stated on answer pages (Knuth's free `2-appc.ps.gz`, as tabulated earlier, plus
this list's own Appendix C additions and corrections on p.735: Programs 4.3.1A', B, D and
Algorithm 4.5.4F); 7 matched pairs (`data/pairs.tsv`: an answer changed the same day as the
text-page exercise of the same number); and err2's 8 rows already observed in a section. Test T1
(section order never decreases as the page grows) holds for all 54 (0 violations). Rule S places a
row in section S when S is anchored on pages strictly before and after it.
`data/answer-anchors.tsv` lists every anchor with its evidence.

## Result

165 rows: 35 bugs, 108 amendments, 22 improvements, no plans.
By file: `p0-xiii.tsv` 6, `p1-193.tsv` 31, `p194-537.tsv` 71, `p538-725.tsv` 51, `p726-737.tsv` 6.

| standing | basis | rows |
|---|---|---|
| observed | contents span (text, appendices, index) | 103 |
| observed | shared start page, decided by a named item | 2 |
| observed | front matter by page | 6 |
| observed | answer matched to its exercise (pair) | 7 |
| observed | rule S (anchored on both sides) | 5 |
| observed | Answers zone only (section undecided) | 5 |
| provisional | answer section by numbering and topic | 34 |
| provisional | shared start page, bare lines | 1 |
| provisional | p.537, possibly the answers' opening page | 2 |

128 observed, 37 provisional. 12 rows link existing concept records (`binary-gcd-algorithm`
for the Vallee-Morris resolution of Brent's model, `floating-point-rounding` for the
round-to-even exercise and answer pairs). Dates run from 1 January 2011 (the index) to 30
January 2022. Answer 41 of 4.5.4 (p.667), which item identity with err2's observed rows would
place, was decided by rule S first.

What the list itself shows: the 2019 SI redefinition drives a 28 June 2020 sweep through 4.2.1,
4.2.2 and answer 4.2.1-1 (exact Avogadro and Planck constants); the 2021 B_1 sign change reaches
(58) of 4.5.2, p.569, answer 4.5.2-27 and the tables; the binary gcd analysis is rewritten on
8 February 2016 around Ian D. Morris's proof of Brent's model; three Mersenne-prime updates
(2013, 2016, 2019) amend p.409.

## Checks

- Second extraction of every head with `pdftotext -layout` (poppler, independent of pdfminer):
  `tools/check_heads.py`, 169 of 169 heads agree on page, date and bug mark; the count is
  re-derived by that extraction. This list prints a slanted improvement head's date above the
  head line; the checker looks up to three lines above for it (named there).
- Seeded sample (seed 20261208) of 20 entries (ords 13, 35, 47, 64, 72, 86, 98, 105, 117, 119,
  135, 137, 140, 142, 151, 156, 158, 162, 163, 166) checked on page images rendered with
  Ghostscript: kind (mark, upright or slanted head), page and location agree for all 20; two
  summaries were made less specific where the image did not settle a subscript (rows 117, 158).
- `python3 software/validate/validate.py`: 0 problems. Author check only; no second reader.

## Findings for others

- The p.7 entry (exercise 3.1-1) is printed out of page order, between pp.xi and xiii.
- The p.378-379 entry applies only to the 2019 printings (two lines of exercise 4.5.3-43 dropped).
- Volume 2 answer sections with no anchor: 3.1, 3.2.1.x, 3.3.1, 3.4.2, 3.5, 3.6, 4.2.1, 4.2.3,
  4.2.4, 4.3.2, 4.3.3, 4.5.1, 4.6. The earlier list `all2-prepre.ps.gz` would add pairs the same
  way and is the next lever for the 34 provisional answer rows here and err2's 16.
- p.117's rerating (HM47 to HM48, Borosh and Niederreiter) and answer 3.3.4-31's new citations share
  2 April 2013 and may be the same exercise; the head gives no number, so no pair was formed.

## Rebuild

From the repository root with the source rendered as above:
`python3 -I research/errata/all2-pre-resolution/tools/heads.py --tsv research/errata/all2-pre-resolution/data/heads.tsv`,
`python3 -I research/errata/all2-pre-resolution/tools/answer_sections.py 3aa6db6ada7b328050efb1e2f779c8b125db8ba7 --tsv research/errata/all2-pre-resolution/data/answer-anchors.tsv`,
`python3 -I research/errata/all2-pre-resolution/tools/build_rows.py 3aa6db6ada7b328050efb1e2f779c8b125db8ba7`,
`python3 -I research/errata/all2-pre-resolution/tools/check_heads.py`.

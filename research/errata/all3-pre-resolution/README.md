# errata-resolution--all3-pre-resolution: Knuth's 2011-2021 Volume 3 errata

**Question.** Resolve every entry of the archival list `all3-pre.ps.gz` ("Errata to Volume 3
(after 2010)": the notes Knuth kept in his copy of the second edition from the 27th printing in
2011 until the 45th printing in 2022; last updated 16 August 2022; every change has been made in
later printings) into `inventory/errata/all3-pre.ps.gz/` rows, as all2-pre was
(`research/errata/all2-pre-resolution/`), and place answer-page rows in sections where a frozen
anchor rule decides them.

**Frozen rule and budget:** [LOG.md](LOG.md) (frozen 10:55Z before any entry past the first list
page was annotated).

## Method

Source: `sources/registry.tsv` row `all3-pre.ps.gz` (117,358 bytes), fetched into the gitignored
`sources/cache/` and digest-checked (match); rendered with `gs -sDEVICE=pdfwrite` (15 pages).
`tools/heads.py` (the all2-pre extractor, file name changed, date pattern widened to one-digit
days for ord 93's `5 Oct 2015`) finds 140 heads by layout: 4 page-666 worked examples and 136
entries, kind from the list's typography (bug mark, dotted leader, smaller slanted head type,
else amendment). Entry bodies were read from a scratch `pdftotext -layout` dump of the same
rendering and, where that dump was garbled, from Ghostscript page images (not committed);
`data/annotations.psv` holds our location spec, nature, concept link and own-words summary per
entry; `tools/build_rows.py` joins them.

**Text pages** are placed by the Volume 3 contents spans pinned by
`research/errata/v1-v3-contents-units/data/contents-v3.tsv`. Chapters 5 and 6, the answers,
appendices and index are taken to open on a new page (the all2-pre tool's convention, carried
over). Two rows on shared start pages are decided by a named item: exercise 28 on p.426 (exercises
close 6.2.1) and new exercise 50 on p.458 (exercises close 6.2.2; it uses 6.2.2's Algorithm T).
Two bare-line rows on shared start pages stay `provisional`: p.380 lines 18-20 (in 5.5 by topic,
a cache remark in the summary) and p.513 line -14 (in 6.4 by the list's own index, which adds the
birthday paradox and Feller at p.513). Front-matter rows (pp.v-xii and the dust jacket's page 0)
have the work-level unit `v3` with a page item.

**Answer pages (584-747).** `tools/answer_sections.py` builds 47 anchors for 17 answer sections:
Appendix C items stated on answer pages (Knuth's free `3-appc.ps.gz`, as tabulated earlier, plus
this list's own p.757 additions: Program 5.2.1D' on p.620 and Program 6.1S' on p.702); 4 matched
pairs (`data/pairs.tsv`); and err3's 4 rows already observed in a section. Test T1 (section order
never decreases as the page grows) holds for all 47 (0 violations). Rule S places a row in section
S when S is anchored on pages strictly before and after it. `data/answer-anchors.tsv` lists every
anchor with its evidence.

The four pairs: exercise and answer 22 of 5.1.2 (same renaming of k to p, same day); new exercise
and new answer 45 of 5.1.4 (same day); new exercise and answer 50 of 6.2.2 (consecutive days); and
p.229's new statement that all values are exact, "see the answer to exercise 4", with answer 4's
replaced last lines (5.3.4, same day). The last ties a text change that cites the exercise, not
the exercise itself; it is named here so a reader can discount it (it decides only its own row).

## Result

136 rows: 36 bugs, 66 amendments, 34 improvements, no plans.
By file: `p0-xiv.tsv` 6, `p1-391.tsv` 50, `p392-583.tsv` 27, `p584-747.tsv` 47, `p748-782.tsv` 6.

| standing | basis | rows |
|---|---|---|
| observed | contents span (text, appendices, index) | 79 |
| observed | shared start page, decided by a named item | 2 |
| observed | front matter by page | 6 |
| observed | answer matched to its exercise (pair) | 4 |
| observed | rule S (anchored on both sides) | 10 |
| observed | item identity with an anchor | 2 |
| observed | Answers zone only (section undecided) | 1 |
| provisional | answer section by numbering and topic | 30 |
| provisional | shared start page, bare lines | 2 |

104 observed, 32 provisional. 2 rows link an existing concept record (`multiset-permutation`, the
exercise and answer 22 pair of 5.1.2). Dates run from 17 September 2010 (p.621, a bug reported
before this list's period) to 16 January 2022 (Sergeev's 2021 bound on S(n), p.192).

What the list itself shows: the 2021 B_1 sign change reaches 5.2.2's (33), answers 3 (p.602) and
51 (p.637), Table 3 of Appendix A and the Bernoulli entry of Appendix B (21-22 March 2021); sorting
networks gather the most new history (Codish et al. 2016 and Harder 2020 on S-hat(n), Bundala and
Zavodny's satisfiability values in answer 5.3.4-4); Patrician trees become Patricia trees in four
places on one day (11 January 2021); and two August 2021 amendments (pp.110, 380) rehabilitate a
simple exchange sort as cache-efficient on modern machines.

## Checks

- Second extraction of every head with `pdftotext -layout` (poppler, independent of pdfminer):
  `tools/check_heads.py`, 140 of 140 heads agree on page, date and bug mark; the count is
  re-derived by that extraction.
- Seeded sample (seed 20261208, `random.Random(20261208).sample(range(5, 141), 20)`) of 20 entries
  (ords 13, 19, 22, 35, 37, 47, 57, 64, 72, 86, 89, 98, 99, 105, 117, 119, 127, 135, 137, 140)
  checked on page images rendered with Ghostscript: kind (mark, upright or slanted head), page and
  location agree for all 20. Reading the images also corrected four summaries before integration
  (rows 36, 81, 92, 133: a date misattributed by the text dump, and subscripts the dump flattened).
- `python3 software/validate/validate.py`: 0 problems. Author check only; no second reader.

## Findings for others

- The p.458 head (new exercise 6.2.2-50) is printed out of page order, after p.486.
- The p.315 entry applies only to the 17th-28th printings.
- Volume 3 answer sections with no anchor: 5, 5.1, 5.1.3, 5.2.5, 5.3, 5.3.2, 5.3.3, 5.4, 5.4.1-5.4.4,
  5.4.6-5.4.9, 5.5, 6, 6.2, 6.2.4, 6.5. Answers 5.1.4-23 (pp.610-611) and the p.68 change to exercise
  23 are about the same up-down permutations but were changed on different days (10 and 29 May
  2020), so no pair was formed; the earlier list `all3-prepre.ps.gz` would add pairs the same way
  and is the next lever for the 30 provisional answer rows here and err3's 6.
- p.588's COOKBOOK change shares 20 July 2019 with p.8's "McCall's cook book" (chapter 5's
  introduction); the answer is placed in chapter 5 provisionally on that basis.

## Rebuild

From the repository root with the source rendered as above:
`python3 -I research/errata/all3-pre-resolution/tools/heads.py --tsv research/errata/all3-pre-resolution/data/heads.tsv`,
`python3 -I research/errata/all3-pre-resolution/tools/answer_sections.py 686c575e255f55943001d35224029568b26a7738 --tsv research/errata/all3-pre-resolution/data/answer-anchors.tsv`,
`python3 -I research/errata/all3-pre-resolution/tools/build_rows.py 686c575e255f55943001d35224029568b26a7738`,
`python3 -I research/errata/all3-pre-resolution/tools/check_heads.py`.

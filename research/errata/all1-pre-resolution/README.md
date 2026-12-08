# errata-resolution--all1-pre-resolution: Knuth's 2011-2021 Volume 1 errata, and Volume 1's answer sections

**Question.** (a) Resolve every entry of the archival list `all1-pre.ps.gz` ("Errata to Volume 1
(after 2010)": the notes Knuth kept in his copy of the third edition from the 27th printing in 2011
until the 49th printing in 2022; last updated 16 August 2022; every change has been made in later
printings) into `inventory/errata/all1-pre.ps.gz/` rows. (b) Volume 1's contents give the Answers
as one block, so answer-page errata rows rested on numbering and topic. Do anchors that name a
section settle some of them, in this list and in `err1.textxt`?

**Frozen rule and budget:** [LOG.md](LOG.md) (frozen 04:20Z before reading any entry body; one
amendment at 05:05Z, before building rows, recorded with its reason).

## Method

Source: `sources/registry.tsv` row `all1-pre.ps.gz` (143,181 bytes), fetched into the gitignored
`sources/cache/` and digest-checked (match); rendered with `gs -q -sDEVICE=pdfwrite` (20 pages).
`tools/heads.py` (the all4a-pre extractor, file name changed, en dash glyph mapped) finds 187 heads
by layout: 4 page-0.666 worked examples and 183 entries, kind from the list's typography (bug
mark, dotted leader, smaller slanted head type, else amendment). Entry bodies were read from a
scratch dump of the same rendering (not committed); `data/annotations.psv` holds our location
spec, nature, concept link and own-words summary per entry; `tools/build_rows.py` joins them.

**Text pages** are placed by the Volume 1 contents spans pinned by
`research/errata/v1-v3-contents-units/data/contents-v1.tsv`. On a start page shared with the
previous section's end, a row is `observed` only when the head names an item that decides the
side (exercises close a section: exercises 48 and 50 of 1.2.4 on p.45, 24 of 1.2.5 on p.52, 6 and
8 of 1.2.11.2 on p.116, 30 of 2.2.3 on p.273; Fig. 12 of 1.2.11.2 on p.111; the new exercise
for Section 1.2.7 on p.79; the gloss three lines after (2) on p.79 is 1.2.8's Liber Abaci).
Five bare-line rows on shared pages stay `provisional` (pp.11, 27, 144, 229 twice). Front-matter
rows (pp.v-xvi and the dust jacket's "page 0") have the work-level unit `v1` with a page item,
because Volume 1 has no front-matter unit records.

**Answer pages.** `tools/answer_sections.py` builds 109 anchors (page, section) for 29 of the
answer sections: Appendix C items stated on answer pages (Knuth's free `1-appc.ps.gz`, as
tabulated earlier, plus the five corrected or added entries this list makes on pp.628-629); 16
matched pairs (`data/pairs.tsv`: an answer changed with the text-page exercise of the same number,
the same day or in the same evident way, 12 in this list and 4 in err1); and err1's 6 rows
already observed in a section. Test T1, that section order never decreases as the page grows,
holds for all 109 (0 violations), which also corroborates the reading of Appendix C labels as the
answer's section. Rule S then places a row in section S when S is anchored on pages strictly
before and after it. `data/answer-anchors.tsv` lists every anchor with its evidence.

## Result

183 rows: 34 bugs, 118 amendments, 31 improvements, no plans.
By file: `p0-xix.tsv` 9, `p1-231.tsv` 86, `p232-464.tsv` 20, `p465-618.tsv` 62, `p619-630.tsv` 6.

| standing | basis | rows |
|---|---|---|
| observed | contents span (text, appendices, index) | 98 |
| observed | shared start page, decided by a named item | 9 |
| observed | front matter by page | 9 |
| observed | answer matched to its exercise (pair) | 12 |
| observed | rule S (anchored on both sides) | 8 |
| observed | item identity (the 05:05Z amendment) | 2 |
| observed | Answers zone only (p.598, section undecided) | 1 |
| provisional | answer section by numbering and topic | 38 |
| provisional | shared start page, bare line | 5 |
| provisional | the Answers' epigraph page (p.465) | 1 |

139 observed, 44 provisional. One row links a concept record (`catalan-number`, the
rewritten paragraph on p.407). Dates run from 1 January 2011 (the index entry) to 20 January 2022.

**err1.textxt upgrades** (`tools/apply_err1.py`, `data/err1-changes.tsv`): 5 answer rows move from
`provisional` to `observed`, units and items unchanged: answers 25 of 1.2.6 (p.485), 21 of 1.2.10
(p.502), 38 of 1.3.3 (p.527), 11 of 2.3.4.1 (p.579) by pairs, and 14 of 2.3.3 (p.576) by rule S.
err1 is now 128 observed / 58 provisional (47 of them answers). No err1 row was contradicted:
every observed answer row agrees with the anchor order.

What the list itself shows about the edition: it is the 2021 change of sign convention for the
Bernoulli number B_1 (to +1/2, after Luschny's manifesto) that drives the long run of 21 March 2021
entries through 1.2.9, 1.2.11.2, the answers, Table 3 of Appendix A and the index to notations;
and a 4 October 2021 sweep makes the summation range k >= 0 explicit throughout 1.2.6.

## Checks

- Second extraction of every head with `pdftotext -layout` (poppler, independent of pdfminer):
  `tools/check_heads.py`, 187 of 187 heads agree on page, date and bug mark. Two poppler quirks
  are handled in the checker and named there: it drops the glyph c (so `De`, `O t` for Dec, Oct),
  and on three heads it merges the bug mark with the previous entry's summation sign (`xX`).
- Seeded sample (seed 20261208) of 20 entries (ords 13, 35, 47, 64, 72, 86, 98, 117, 119, 135, 137,
  140, 142, 151, 158, 162, 163, 170, 172, 177) checked on page images rendered with Ghostscript:
  kind (mark, upright or slanted head), page, location and date agree for all 20.
- `python3 software/validate/validate.py`: 0 problems. Author check only; no second reader.

## Findings for others

- The list's entry for p.221 applies only to the 32nd-40th printings (a figure number).
- p.598's answer 3 (pointer to the 7.2.1.6 tree-generation exercises) sits after 2.3.4.5's last
  anchor (p.596) and before 2.3.5's first (p.601): 2.3.4.6 or 2.3.5; left at the Answers level.
- Volume 1 sections with no answer anchor at all: 1.2.5, 1.2.8, 1.2.9, 1.3.1, 1.4.1, 1.4.2, 1.4.5,
  2.2.1, 2.3.4.3, 2.3.4.6, 2.6. A free source of answer-page section heads for those (or the
  earlier list `all1-prepre.ps.gz`, before 2011, whose pairs would add anchors the same way) is
  the next lever for the remaining 38 + 47 provisional answer rows.

## Rebuild

From the repository root with the source rendered as above:
`python3 -I research/errata/all1-pre-resolution/tools/heads.py --tsv research/errata/all1-pre-resolution/data/heads.tsv`,
`python3 -I research/errata/all1-pre-resolution/tools/answer_sections.py fe398aa2b7d9b1ef6c67d9691fded8a3999920e3 --tsv research/errata/all1-pre-resolution/data/answer-anchors.tsv`,
`python3 -I research/errata/all1-pre-resolution/tools/build_rows.py fe398aa2b7d9b1ef6c67d9691fded8a3999920e3`,
`python3 -I research/errata/all1-pre-resolution/tools/apply_err1.py fe398aa2b7d9b1ef6c67d9691fded8a3999920e3`,
`python3 -I research/errata/all1-pre-resolution/tools/check_heads.py`.

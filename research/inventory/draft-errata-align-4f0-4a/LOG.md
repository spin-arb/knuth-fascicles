# draft-errata-align-4f0-4a: investigation log (append-only)

Claim: `fascicle-inventory--draft-errata-align-4f0-4a` (mechanisms align:err4f0:pf0b-pf0c,
align:err4a:pf4a; path research/inventory/draft-errata-align-4f0-4a/), acquired
2026-12-07T21:15Z by claude-code. Campaign lead 3 (docs/campaigns/2026-12-07.md): err4f0 against
pf0b and pf0c, err4a against pf4a, "in the format of the 4f2 and 4f3 alignments". The err4f1 part
of the lead was already done by fascicle-inventory--v4f1-printed-units (#76). Draws on
research/errata/err4f0 (page map), research/errata/err4a (contents page ranges) and the integrated
errata rows and pre-fascicle unit records at master f900b2a.

## Rule and budget (stated in the claim's question at 21:15Z; written out here at 21:25Z)

The rule was fixed in the claim's question before any row was computed; the detail below was
written after the first runs and is recorded as such. Changes made after seeing results are
logged as attempts, with what they changed.

- **Range:** every integrated row of `inventory/errata/err4f0.textxt/` whose printed page lies in
  pp.1-200 (all content rows: ordinals 13-98; cover, preface, front matter and index rows have no
  draft counterpart), and every integrated row of `inventory/errata/err4a.textxt/` and
  `inventory/errata/all4a-pre.ps.gz/` whose unit is `v4a:7.2.1.6`.
- **Sources allowed:** the vendored errata TeX (`sources/knuth/errata/err4f0.textxt`, `err4a.textxt`),
  the integrated errata rows and unit records, and the pinned drafts fasc0a, fasc0b, fasc0c and
  fasc4a fetched 2026-12-07 into the gitignored `sources/cache/`, SHA-256 equal to their
  `sources/registry.tsv` pins (3fc8eac4..., f704c4ba..., 413e1f3b..., a54ccaf0...), rendered with
  Ghostscript pdfwrite and read with research/inventory/v1f1-mmix-draft/tools/pagetext.py.
  Volume 4A and the printed Fascicle 0 are not freely available and are not read.
- **Verdicts:** per row, the zone's constant offset maps the printed page to a draft page. Item
  test (exercise, answer, rating, equation, table, figure, step, algorithm): `exact` / `off-by-k` /
  `no-draft-item`. Reading test for rows whose erratum says `OLD \becomes NEW`: the OLD reading,
  normalised in memory and never written out, sought on the mapped draft page (`yes`), on a page
  within 2 (`near`), or not at all (`no`); short or purely symbolic readings are `weak`, not
  tested. A row with no item and its reading on the mapped page is `exact (page reading)`; with
  neither, `page-only`. No verdict is upgraded by hand.
- **Accuracy check:** at least 10 rows per table re-read with a second extractor (Poppler).
- **Budget:** about 1.5 hours of wall time, one session.
- **Copyright:** verdicts, locators and our own short notes only; no reading is transcribed.

## Attempt 1 (21:20-21:35Z): err4f0, zones from the err4f0 README

`tools/align.py` (new; generalises research/inventory/v4f1-printed-units/tools/align_4f1.py and
research/inventory/pf4b-history/tools/align_err4f4.py, adding an automatic reading test with
`tools/texnorm.py`) over `data/zones-4f0.tsv`. Zones for 7.1.1 and 7.1.2 are the err4f0 README's
page map (pf0b + 46 text, + 103 answers; pf0c + 97 text, + 96 exercises, + 143 answers).

Finding while setting zones: the err4f0 README says the Chapter 7 introduction has "no
pre-fascicle", but `fasc0a.ps.gz` (Pre-Fascicle 0a, a draft of Section 7) is pinned in
sources/registry.tsv, though never inventoried. It was fetched and added as a zone conjecture:
text and exercises at offset 0 (the draft's own pages 1-46 match the printed 1-46 division of the
README's page map), answers + 88 (draft answers open on p.47, printed on p.135).

First runs exposed method defects, each fixed before any verdict was kept: `\becomes` bodies with
several `\nl`-separated pairs and leading `line N:` labels; `\dots` elisions (now split into
fragments); `\begingroup\def\X/{...}` one-letter macros (now expanded); TeX pictures (box
dimensions are not words: untestable); mathematics whose subscripts merge in the text layer (a
character-shingle test beside the token test); and a near-page search that found a short generic
reading three pages away (row 14, "Annals of Math.") — the near search is now limited to 2 pages
and to readings of 4+ tokens or 16+ characters, so row 14 is `reading-not-found`.

## Attempt 2 (21:35-21:45Z): two zone corrections

- **pf0a answers:** all 6 distinctive readings in the introduction's answers sat one draft page
  after the conjectured + 88. The offset is refit to + 87 on those same rows, so this is a fit,
  not a test; recorded in the zone's basis column.
- **pf0c text:** eq. (43) (row 49, an item test) is on draft p.17, one page later than the README's
  + 97 predicts for printed p.113. The README's + 97 rests on the section opening alone (printed
  p.97 = draft p.0). With + 96 for pp.98-124, eq. (43) is exact and the p.102 row's reading lands
  on its mapped page. The opening page keeps + 97 (no row falls there).

## Attempt 3 (21:45-21:55Z): err4a and all4a-pre against pf4a

`data/zones-4a.tsv`: Volume 4A 7.2.1.6 text and exercises = pf4a + 440 a priori (the 4A contents
open 7.2.1.6 on p.440; the draft opens it on p.0), tested on every item row; answers + 735, fitted
(17 of the 18 answer-naming rows give printed − draft answer page = 735, the other 736 is answer
122 continuing). The archival all4a-pre list is vendored only as PostScript, so its rows get the
item test alone. Figures: the 4A numbers (57, 61, 62) are absent from the draft, whose figures
in 7.2.1.6 are 36-42; the tool now reports the single draft figure on the mapped page, and all
three are the draft's Fig. 36, 40, 41: 4A numbers 7.2.1.6's figures 21 higher than pf4a.

## Results (`data/errata-align-4f0-readings.tsv`, `data/errata-align-4a.tsv`)

| draft | rows | exact by item | exact by page reading | item continues (reading) | renumbered | off-by-1 | page-only | reading not found |
|---|---|---|---|---|---|---|---|---|
| pf0b (7.1.1) | 26 | 14 | 7 | 1 | 0 | 0 | 4 | 0 |
| pf0c (7.1.2) | 34 | 29 | 3 | 1 | 0 | 0 | 1 | 0 |
| pf0a (Chapter 7 intro) | 26 | not inventoried | 8 | 0 | 0 | 0 | 17 | 1 |
| pf4a (7.2.1.6 in 4A) | 38 | 26 | 1 | 1 | 3 | 3 | 4 | 0 |

- **err4f0 against pf0b/pf0c:** 60 rows, 55 exact (43 by item, 10 by the replaced reading on the
  mapped page, 2 by an item continuing onto the mapped page with its reading there), 5 page-only,
  none misaligned. Every distinctive replaced reading, 28 of 28, is on the mapped draft page; the
  one exercise rating the errata change in 7.1.1 (exercise 83) has the replaced rating in the
  draft sidecar. So the printed Fascicle 0 (2008) kept pf0b's pagination up to + 46 / + 103 and
  pf0c's up to + 96 / + 143 (+ 97 on its opening page), and the drafts carry the pre-correction text.
- **err4f0 against pf0a:** 8 of 9 distinctive readings on the mapped page under offset 0 (text,
  exercises) and + 87 (answers, fitted). Row 14 (p.8 line 20, a journal citation) is not in the
  draft: consistent with a citation added between the draft and the print, not established.
- **err4a / all4a-pre against pf4a:** 38 rows in 7.2.1.6; 28 exact (26 by item, 1 by page reading,
  1 continuing), 3 figures renumbered + 21, 3 off-by-1 (eq. (33) at 4A p.457 line 9 sits at the foot of
  draft p.16; answer 22's last two lines and answer 122's line −4 are one page after the answers'
  starts, consistent with continuation, but untested: all4a-pre has no TeX body and err4a's
  count in answer 122 is not in the draft at all), 4 page-only. Volume 4A (2011) kept the 2005
  draft's pagination for 7.2.1.6 at + 440 (text) and + 735 (answers).
- **New readings:** NEW is tested only where it adds tokens; 33 of 35 such readings are absent
  from the mapped page and its neighbours. The 2 exceptions (rows 34 and 52 of err4f0) add common
  words that the draft already uses nearby, so the after test is informative only.

## Accuracy check (author's, not a second reader's)

`tools/accuracy_check.py` drew 12 rows per table (seed 20261207) among exact and renumbered rows
and re-read each in Poppler `pdftotext -raw` text of the same PDFs: 24/24 agree
(`data/accuracy-check.tsv`). A first run with `-layout` disagreed on 3 rows, all extraction
artefacts: recommended exercises carry a mark before the number (now allowed), Poppler drops the
draft fonts' c glyph (compared without c) and `-layout` interleaves the draft's marginal index
words into text lines (hence `-raw`).

## Not done

- err4a's rows outside 7.2.1.6 (89 rows) and all4a-pre's (432) are not aligned with the other
  drafts; the same tool and a zones file per section would do it, and would give Volume 4A
  (surface 0%) its first page zones by provenance.
- pf0a is pinned but has no unit records or surface row; its 26 err4f0 rows here are aligned by
  page reading only.
- The err4f0 rows themselves (inventory/errata/err4f0.textxt/) are not edited; their p.102 zone
  note (+ 97) is superseded by attempt 2 here.

## Attempt 4 (22:05-22:15Z): reconciliation with a concurrent integration

At merge time master had moved: `errata-resolution--err4f0-draft-align` (#85, merged 21:28Z,
entered through the errata-resolution programme, so no mechanism of this claim conflicted)
aligned all 95 err4f0 entries with the same three drafts by the item test
(research/errata/err4f0-draft-align/). The two investigations ran independently; compared row by
row (both tables at their heads):

- **Offsets:** identical in every zone (pf0a + 0 / + 87, pf0b + 46 / + 103, pf0c + 96 / + 143),
  including both corrections above (7.1.2 text + 96 from eq. (43); the pf0a draft of the
  introduction). Two independent derivations of the same page map.
- **Verdicts:** no contradiction. Every row exact in one table is exact or untested in the other;
  #85's two off-by-1 rows (answers 132 and 36) are the two "item continues" rows here, with the
  replaced reading on the mapped page.
- **What this adds:** #85's 21 page-only rows are "computed, not checked"; the reading test here
  confirms 12 of them on the mapped page (pf0b 7 of 11, pf0c 3 of 4, pf0a 2 of 6) and finds one
  absent (row 14). #85 has item verdicts for 14 pf0a rows from extracted exercise and answer
  heads, which this investigation (no pf0a records) left page-only; 6 of those carry readings
  here, all on the mapped page.

So this table is a companion to #85's, not a second alignment of v4f0: renamed
`data/errata-align-4f0-readings.tsv` (the site loader reads one `errata-align-<work>.tsv` per
work and skips companions), and the pf0b/pf0c surface rows keep #85's text with the reading
result appended. The err4a/pf4a alignment (`data/errata-align-4a.tsv`) is not covered by #85.

# reproduce-and-verify--v4b-units-second-reader: second reading of the printed Volume 4B unit records

**Question.** Do the printed Volume 4B unit records written by fascicle-inventory--v4b-printed-units
(#84: `inventory/units/v4b/`, `research/inventory/v4b-printed-units/data/`) hold up when a different
participant re-derives them from the free drafts and the err4b TeX file? The author's own check
(`check20.py`, 20 seeded pages) is explicitly "author check only; standing provisional".

**Frozen rule and budget (set 2026-12-07T22:10Z, before comparing any derived value with the merged
records).** Sources: `sources/knuth/errata/err4b.textxt` (digest checked against `sources/registry.tsv`);
`fasc5a/5b/5c/6a.ps.gz` fetched afresh from Knuth's site, digest checked against the registry, rendered
here with Ghostscript 10.02.1 `pdfwrite` and `pdftotext -layout` (poppler); the publisher contents
start pages already recorded in `research/errata/err4b-resolution/data/sections.tsv` (MPR 1, 7.2.2 30,
7.2.2.1 65, 7.2.2.2 185; answers 370). No copy of Volume 4B is read; none is free. Code written here,
not reusing `align.py`, `build_units.py` or `check20.py`.

Tests:
1. **Folio mapping.** Each draft's PDF-page to folio map is derived from the running-head page
   number printed on the page (not from a constant). Agreement: the author's constants (pf5a 6,
   pf5b 5, pf5c 6, pf6a 8) hold for every page whose head number is readable.
2. **Anchors, all of them.** Parse every `\bugonpage/\amendpage/\improvepage 4b.P` head of the TeX
   myself; keep those naming an exercise or answer number (with the page) whose section follows
   from the contents spans. Locate that exercise or answer in my rendering of the draft (a line
   opening with `N.` or `N. [`, in order, in the section's exercise or answer region), and compute
   printed - draft. Agreement: every such anchor's offset equals the merged region offset (allowing
   the item's continuation pages, as the author's frozen rule did), and my anchor set matches
   `anchors.tsv` for exercise/answer anchors (differences listed).
3. **Sample of records.** 60 sidecar rows drawn with `random.seed(20261207)` from the four v4b
   exercise sidecars (15 per sidecar). For each: my located draft exercise and answer folios plus
   the region offset must reproduce `page` and `answer_page` exactly (or, where the record gives a
   bracketed range, my page must lie in it); `draft_item` and `fascicle_item` numbering must be the
   same number; `standing` is `observed` only if an err4b head names that item on that page.
4. **Recorded divergences.** (a) pf5a has 131 exercises; err4b names MPR exercise 135 on p.27 and
   answers 133, 135, 140, 144 on 394-397. (b) MPR answers 100 and 104 on 385 (offsets +344, +343).
   (c) pf5c answers 30, 69, 202, 238, 252 on folios 125, 135, 175, 182, 184.
5. `software/validate/validate.py`: 0 problems.

A row or claim agrees when every applicable point holds. A disagreement is re-checked once by
reading the rendered page around the item; then it is listed here with both values. Inventory rows
are not edited by this investigation (its path is `research/verify/v4b-units-second-reader/` only);
corrections, if any, go to a separate claim. Budget: this session, about 2 hours of wall time,
no paid or non-free source.

## Result (2026-12-07)

**The records hold, with one exception in the MPR answers.** Every test agrees except one anchor:
err4b's "line 3 of answer 51" on p.378 is a +344 anchor, not a +343 continuation, so 34 MPR
answer pages were carried to a single page that the anchors do not establish. Those 34 rows are
corrected under fascicle-inventory--v4b-mpr-answer-pages (below).

1. **Folio mapping: agrees.** The running-head folio was read on 478 of 522 rendered pages
   (`data/folios.tsv`); on every one PDF page minus folio is the author's constant (pf5a 6, pf5b 5,
   pf5c 6, pf6a 8). The 44 unread pages are front matter, the last page and pf6a figure pages.
2. **Anchors: 144 of 145 located agree.** `tools/anchors.py` parses the 244 heads of the TeX itself (the
   head form `a4b.532` included) and keeps the 151 naming an exercise or answer in a contents span
   (`data/anchors.tsv`). `tools/locate.py` finds the numbered exercises and answers in my own
   rendering by the sequence of line-opening numbers (`data/draft-items.tsv`; pf5a 131 exercises,
   pf5b 79, pf5c 450, pf6a 526, with a few numbers my regex misses, listed by the tool). Of the 151:
   6 name items with no draft counterpart (MPR exercise 135, answers 133, 135 twice, 140, 144),
   exactly the merged `no-draft-item` rows; 132 fall on the first page the region offset predicts
   and 12 on a continuation page, as in `anchors.tsv`. Answer 100 shows as `continuation` in my
   table only because my scan misses answers 101-102 (rendered `102.−1Applying`). Read by eye,
   answer 100 opens on line 48 of 68 of folio 41 and ends there, so it is +344, as recorded.
   **The one disagreement is answer 51** (err4b.textxt:683, inventory row err4b.textxt:97). The
   merged anchor gives it draft extent 34-35 ("opens 85% down its draft page ... the next page is
   admitted"). In the rendering, answer 51 is lines 47-52 of folio 34's 55. Answer 52 opens on
   line 53 and answer 53 opens folio 35, so answer 51 has no continuation page, and its line 3
   (folio 34) on 378 is an offset of exactly +344. Rechecked once by reading the page. Under the
   merged investigation's own frozen rule, segment `mpr:answers:1` (+343) then ends at draft folio
   29 (answers 1 and 18). Answers 51 and 100 (+344) bracket folios 34-41, answer 104 (+343) is
   on 42, and print reached p.378 by answer 51's third line while draft folio 35 begins at answer
   53. So the drift is in lines, not whole pages. Answers opening on folios 30-35 are bounded to
   [folio+343, folio+344], not fixed at +343. The sets match otherwise. The merged table also
   counts 3 rows that my head parser does not take as exercise or answer anchors: the "new answer"
   head on 549 (answer 5) and one head each on 464 and 465 that name answer 172 only in the body.
   None changes an offset.
3. **Sample: 60 of 60 agree** (`tools/sample.py`, `data/sample60.tsv`, seed 20261207, 15 rows per
   sidecar). Exercise and answer pages reproduce from my located folios and the region offsets.
   Draft and fascicle item numbers equal the printed number, and every standing is `provisional`.
   The same test was then run over every sidecar row as a supplement outside the frozen rule
   (`tools/allrows.py`, `data/allrows.tsv`, merged #84 state). Every located page agrees, except
   MPR answers 96-100, where the records rightly use the +344 segment and my single-offset model
   does not. Six `observed` rows show False only because they record a page range and err4b names
   the item inside it.
4. **Divergences: agree.** (a) pf5a's last exercise is 131; err4b names exercise 135 on p.27 and
   answers 133, 135, 140, 144 on 394-397. (b) Answers 100 (folio 41, +344) and 104 (folio 42 line
   38 of 69, +343) are both on 385. (c) pf5c answers 30, 69, 202, 238 and 252 open on folios 125,
   135, 175, 182 and 184; answers 421 (pf5c) and 193 (pf6a) are not found by my scan either.
5. `software/validate/validate.py`: 0 problems, before and after the correction.

**Correction (fascicle-inventory--v4b-mpr-answer-pages, fascicle-inventory--v4b-mpr-answer-notes).**
`research/inventory/v4b-mpr-answer-pages/tools/correct.py` widens the 34 rows of
`inventory/units/v4b/mpr.exercises.tsv` whose answer opens on draft folio 30-35 and was carried to
the single page folio+343 (answers 20-23, 25-28, 30, 31, 33-40, 42-50, 53-59). Each now carries
folio+343..folio+344 and an evidence note; standing stays `provisional`. `inventory/units/v4b/mpr.toml`
states the corrected anchors. `research/inventory/v4b-printed-units/` is left as frozen evidence;
its `items.tsv` and `segments.tsv` keep the superseded MPR answer segment, and this README is the
correction's record.

**Not tested:** subsection, algorithm, theorem, figure and table items (whose err4b anchors are
step or equation locators); the bracketed-range rows outside MPR; the printed text, which no free
copy holds. A concurrent second reading with a different source (all4b.ps.gz) was acquired 14
seconds after this one (reproduce-and-verify--v4b-printed-units-second-reader). Its result is a
second observation, not a duplicate to suppress.

## Reproduce

Fetch `fasc5a/5b/5c/6a.ps.gz`, check the registry digests, `zcat`, `gs -sDEVICE=pdfwrite`,
`pdftotext -layout` into a cache directory. Then, from the repository root:
`tools/locate.py CACHE data`, `tools/anchors.py sources/knuth/errata/err4b.textxt data/draft-items.tsv data/anchors.tsv`,
`tools/sample.py inventory/units/v4b data/draft-items.tsv data/anchors.tsv data/sample60.tsv`
(paths under `research/verify/v4b-units-second-reader/`).

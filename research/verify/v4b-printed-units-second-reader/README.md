# reproduce-and-verify--v4b-printed-units-second-reader: second reading of the printed Volume 4B alignment

**Question.** Does an independent reading confirm what fascicle-inventory--v4b-printed-units (#84,
merged 7 December 2026) recorded: one draft-to-print offset per section and region of Volume 4B,
the 158 err4b anchors that carry it, and the page of the 2,568 aligned items
(`research/inventory/v4b-printed-units/data/{segments,anchors,items}.tsv`)? The first reader's own
check (`check20.py`, 20 rows) was an author check.

**Frozen rule and budget (set 2026-12-07T22:08Z, before reading any anchor or draft page).**

Sources: the vendored `sources/knuth/errata/err4b.textxt`, `err4f5.textxt`, `err4f6.textxt`
(digests as pinned in `sources/registry.tsv`); the free drafts `fasc5a/5b/5c/6a.ps.gz`, fetched
afresh and digest-checked against the registry, rendered here with Ghostscript and `pdftotext
-layout` by my own tools; the integrated printed Fascicle 5 and 6 records `inventory/units/v4f5/`
and `inventory/units/v4f6/` (a separate investigation, #77/#78). No copy of Volume 4B is read.
None of #84's tools is run or imported.

- **A. Anchors re-derived from the TeX.** My own parser reads every err4b entry head
  (`\bugonpage`, `\amendpage`, `\improvepage`, `\planforpage`, not their definitions), its printed
  page, and the numbered item its text names (exercise or answer with section, algorithm step,
  theorem, figure, table). Every row of #84's `anchors.tsv` that cites an err4b line must match an
  entry I parse there, with the same printed page and the same item. Agreement is exact; a row I
  cannot reproduce is recorded with the reason.
- **B. A seeded sample of items, read in my rendering of the drafts.** 40 rows of `items.tsv`,
  5 per region (4 sections x text/answers), drawn with `random.seed(20261207)` over rows of kind
  exercise, answer, algorithm, theorem, figure or table. Per row: the draft item is found on the
  recorded `draft_page` in my rendering (item number at the head of an exercise/answer line, or the
  item's caption/label), and `printed_page` equals `draft_page` + the region's offset in
  `segments.tsv` (or lies in the recorded range for bracketed rows). Agreement is both.
- **C. Composition with the printed fascicles.** For every item present in `items.tsv` with a
  `fascicle_page` and in the v4f5/v4f6 sidecars, printed 4B page - fascicle page must be one
  constant per region, equal to #84's stated composition (+0 MPR text; +2 7.2.2 and 7.2.2.1 text;
  +184 7.2.2.2 text; +188, +192, +192, +364 answers). And err4b and err4f5/err4f6 entries that name
  the same item with corrections whose normalised new text agrees (difflib ratio >= 0.8) give a
  route that uses no draft at all: their page difference must equal the same constant.
- **D. The recorded divergences**: re-read pf5a's last exercise number and its answer folios
  41-42 (the +343/+344 split), and err4b's MPR exercise/answer numbers above pf5a's maximum.

Verdict per part: agrees / disagrees (with both values) / not testable. A disagreement is re-read
once by a second route (the other draft extractor `pdftotext` without `-layout`, or the
composition route) before it is reported, and is recorded here, not written into the inventory.
Budget: this session, lease to 06:08Z 8 December; no paid or non-free source.

## Result (2026-12-07)

**#84's alignment holds wherever an err4b entry or the drafts' page counts pin it; 115 tail rows
state a single page that its own frozen rule would have given as a range.** No inventory row was
edited (this programme records, it does not correct).

**A. Anchors: 173/173 agree** (`data/anchors-recheck.tsv`, `tools/heads.py`). My parser finds 244
heads (the four macro definitions included, matching the inventory's ordinals); every anchor row
citing an err4b line has the same printed page and section, and 169 name the same item in the head.
The other 4 name their item only in the entry body, which I read: row 23 (Algorithm E, the
"final six lines" on p.49), 155 (Fig. A-3), 201 (`\ans5`, the new answer on p.549), and 148 (the
"dual transposition" paragraph on p.464, which my rendering puts inside pf5c answer 172 on draft
folio 168 = 464 - 296). Row 186's head reads `a4b.532`, a typo in the TeX; #84 reads it as p.532,
as I do. **Three further anchors** that #84 left in `unanchored-rows.tsv` as "no numbered draft
item" do name one in the head, and all three agree with the segment offsets: err4b:21 (line 2 after
Table 2, p.43; Table 2 is on pf5b folio 15, +28), err4b:28 (line 2 after Table 1, p.68; pf5c folio
4, +64), err4b:78 (statement of Theorem J, p.266; pf6a folio 82, +184).

**B. Seeded items: 40/40 found on the recorded draft page** (`data/items-sample.tsv`,
`tools/sample_items.py`, seed 20261207, 5 per section and region), in my rendering with both
extractors, and every sampled page shows its own folio where the PDF-page-minus-6/5/6/8 rule puts
it. Printed pages: 33 equal draft page + segment offset; 3 are extents (`428-429`, `135-136`,
`644-645`) whose first page is the formula's and whose second is the next item's draft page; 4 are
tail rows (below). Two of my pattern misses were renderer artefacts (`205.′`, and Algorithm B*'s
steps are printed `B1*.`), resolved by reading the page.

**C. Composition: consistent, but not independent.** All 2,370 exercise and answer rows of
`items.tsv` that the integrated v4f5/v4f6 sidecars also place differ from them by exactly the
stated constant per region (+0, +2, +2, +184; +188, +192, +192, +364), except the 7 MPR answers on
draft folio 41 (+189: the recorded +344 split). Since both investigations carry draft pages by
offsets, this shows the two record sets agree, not that either is right. The draft-free route
(err4b and err4f5/err4f6 entries naming one item with the same replacement text, ratio >= 0.8)
found **0 pairs**: not testable.

**D. Divergences confirmed.** pf5a's highest exercise is 131 (folio 26); err4b names exercise 135
(p.27) and answers 133, 135, 140, 144. In my rendering answer 100 opens at line 48 of 68 on pf5a
folio 41 and answer 104 at line 38 of 69 on folio 42, so err4b's "line 2 of answer 100" on p.385
and "answer 104" on p.385 do require a reflow between the draft and print; #84's `conjecture` for
answers 96-105 stands.

**Finding: the tail rows are more precise than the evidence.** 115 rows of `items.tsv` (and the
corresponding v4b sidecar pages) carry basis "between ... and section end/start; exact page
unknown" yet a single printed page: `tools/align.py` collapses the bracket to the one-sided
segment offset when no anchor follows. The frozen rule asked for a range bounded by the section's
contents span. Page counts from my rendering separate them:

| rows | region | draft folios | printed pages | effect |
|---|---|---|---|---|
| 7 + 12 + 3 | 7.2.2, start of 7.2.2.1, 7.2.2.2 answers | 36-53, 120-252, 185-291 | 398-415, 416-548, 549-655 | page for page (18, 133, 107): the single pages are forced, given no page compression |
| 13 + 27 + 31 | 7.2.2, 7.2.2.1, 7.2.2.2 text tails | 2-35, 1-119, 1-184 | 30-64, 65-184, 185-369 | print is **one page longer** in each, after the last anchor: each tail item is on p or p+1 |
| 3 + 19 | MPR text tail, MPR answers after folio 42 | 1-26, 27-50 | 1-29, 370-397 | print grows by 3 and 4 pages with new exercises: range up to the section end |

So 93 single pages (71 + 22) should read as ranges; 22 are justified by the page counts. Pages
64, 184 and 369 are not blank by necessity: 7.2.2 begins on an even page (30), so sections do not
start on rectos.

**Verdict.** Offsets, anchors and numbering identity: agree. Tail precision: disagrees in standing
for 93 rows (value possibly right, but one page later is not excluded). Next step (a repair under
fascicle-inventory, not this programme): widen those 93 printed pages in `items.tsv`'s successor
and the v4b sidecars to `p-(p+1)` in the three text tails and to the section end in MPR, and add
the three anchors above to the segment counts.

## Reproduce

Fetch `fasc5a/5b/5c/6a.ps.gz`, check SHA-256 against `sources/registry.tsv`, `zcat`, `gs -q
-dNOPAUSE -dBATCH -sDEVICE=pdfwrite`, then `pdftotext -layout` (`NAME.txt`) and `pdftotext`
(`NAME.raw.txt`) into one directory. From the repository root: `python3 -I tools/heads.py . OUT`,
`python3 -I tools/sample_items.py . RENDER_DIR OUT`, `python3 -I tools/compose.py . OUT`.

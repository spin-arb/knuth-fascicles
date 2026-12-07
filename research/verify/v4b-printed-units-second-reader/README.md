# reproduce-and-verify--v4b-printed-units-second-reader: second reading of the printed Volume 4B alignment

**Question.** Does an independent reading confirm what fascicle-inventory--v4b-printed-units (#84,
merged 7 December 2026) recorded: one draft-to-print offset per section and region of Volume 4B,
the 158 err4b anchors that carry it, and the page of the 2,568 aligned items
(`research/inventory/v4b-printed-units/data/{segments,anchors,items}.tsv`)? The first reader's own
check (`check20.py`, 20 rows) was an author check.

**Frozen rule and budget (set 2026-12-07T22:20Z, before reading any anchor or draft page).**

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

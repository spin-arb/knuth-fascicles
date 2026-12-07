# reproduce-and-verify--err4b-second-reader: second reading of the err4b errata rows

**Question.** Do the 240 rows in `inventory/errata/err4b.textxt/` (merged on 7 December 2026 by
errata-resolution--err4b-resolution, whose own check was an author re-read of 20 rows with seed
20261208) agree with the vendored errata TeX and the free Volume 4B contents, when a different
participant re-derives them with independent code and reads a fresh sample?

**Frozen rule and budget (set before reading any row against the source).**

- Source: `sources/knuth/errata/err4b.textxt`, SHA-256 must equal the `sources/registry.tsv` pin
  `bb2ae47e...0318994`. Evidence allowed: that file; the publisher's free Volume 4B contents
  (re-retrieved here, independently of the first reader's copy); the pf8a contents already
  recorded. No copy of Volume 4B is read, so no hardcover line is checked.
- **Part A, all 240 rows, mechanical.** My own head parser (`tools/reparse.py`, written without
  reusing `research/errata/err4b-resolution/tools/`) must agree with every row on printed_key,
  kind, date and page. Every row's unit must agree with the unit given by page spans that I derive
  myself: text and appendix spans from the re-retrieved contents; answer-page spans from the
  answer numbers that the heads themselves name (an answer page belongs to section S when it lies
  between two answer pages whose heads name answers of S with no other section's answers between
  them). Every row whose location names an exercise or answer number must carry that number in
  its item.
- **Part B, 40 rows, read.** A sample of 40 rows drawn with `random.seed(20261207)` (not the
  first reader's seed). Per row, read the head and body: kind matches the macro; item is the one
  the head names (or page and line when it names none); nature is a defensible schema value; the
  summary states only what the TeX supports and transcribes nothing; every concept linked is about
  the change. Agreement = all of these.
- **Part C.** The 3 provisional rows and the answer-span boundaries (pages 397/398, 411/419,
  548/549) are re-examined; standing is upgraded only on new located evidence.
- A disagreement is corrected in the inventory row only when the TeX settles it unambiguously, and
  is listed here with before and after; otherwise it is recorded as an observation.
- Budget: one session (the 3-hour lease). Success: Part A 240/240 and Part B 40/40, or every
  disagreement corrected or recorded visibly.

## Result

**Part A, all 240 rows: agree on printed_key, kind, date and page (240/240) and on unit
(240/240).** `tools/reparse.py` (my own head regex, sources pin asserted) finds the same 244 heads
and 240 rows, with no unmatched row. The re-retrieved publisher page has the same SHA-256 as the
first reader's (`b516fb1a...3223`) and the same contents start pages. From the answer numbers the
heads name, I get the same answer spans independently: numbering restarts at page 398 (answer
10, ordinal 106), 419 (answer 20, ordinal 114) and 549 (answer 10, ordinal 202), giving MPR
370-397, 7.2.2 398-411, 7.2.2.1 419-548, 7.2.2.2 549-653. My mechanical unit differs only for
row 94 (page 370), whose head itself names the Notes on the Exercises, as the row says. The five
roman-page rows were read by hand: ix and x lie in the Preface (v-x); xiv (rows 7, 8) and xv
(row 9, which replaces table-of-contents lines) are as the rows state. Three Appendix E rows
(239-241) name answers 173, 403, 408 but carry a page item; this is right, because the change is
to Appendix E (Answers to Puzzles in the Answers), not to the answer. `data/parta.tsv` has the
per-row result.

**Part B, 40 rows read: 40/40 agree.** Sample (seed 20261207): 7 11 25 26 31 37 41 42 44 56 57 58
63 66 72 81 84 86 89 101 108 116 126 129 142 156 157 160 161 167 169 170 175 184 206 211 225 227
238 240. Each kind matches its macro, each item is the one the head names, natures are defensible,
summaries are supported and transcribe nothing (129's count 30,258,432 and Russell 2005, 167's
4x183 and 4x209, 169's restated Algorithm M counts were checked in the bodies; 238's "pi-digit
puzzle" is supported by row 113, the replaced answer 69 of the same date). Concept links checked
(129: sudoku, XCC, Algorithm C; 169: Algorithm M; 175: components) are about the change.

**A scan outside the sample found three wrong items, now repaired.** Checking every row whose item
carries a page line against its location: rows 21 ("line 2 after Table 2", page 43), 24 ("line
-2 before the footnote", page 50) and 28 ("line 2 after Table 1", page 68) had items
`v4b:p43:l2`, `v4b:p50:l-2`, `v4b:p68:l2`. The schema's `:l<n>` is a line of the page, which these
heads do not give: they count from a table or a footnote. The items are now `v4b:p43`,
`v4b:p50`, `v4b:p68` (the location column keeps the relative locator); the change was made
under errata-resolution--err4b-locator-repair, see `research/errata/err4b-locator-repair/`.
All three remain in the first reader's hardcover-check list, correctly.

**Observations, not corrected.** Rows 33, 35, 41, 82 ("the line after (66)", "four lines after
(86)", "the line before (108)", "line 7 after (172)") carry the equation as item although the
change is in the text near it. Other errata files differ on this (err1 uses the page; err2, err4a
and all4a-pre use the equation), so it is a convention question, not settled by the TeX; a
single rule in inventory/README.md would make the files agree. Row 153 ("line -6 or -7", Knuth's
own hedge) carries `l-6`.

**Part C.** Rows 7 and 8 (page xiv) stay provisional: the contents do not list what page xiv
holds. Row 104 (page 397 line 3) stays provisional: the head of row 105 puts line 2 of MPR answer
144(d) on page 397, so MPR material is on that page, but whether page line 3 precedes the start
of the 7.2.2 answers depends on where 144(d) starts, which the file does not say; pre-fascicle 5a
(retrieved, digest matches the registry pin) does not contain the cited "Theorem 10" text, so it
cannot place the line either. The three restart boundaries above are confirmed.

**Standing.** Part A is a full independent mechanical check of head fields and units. Part B is a
second reader's read of 40 rows (17%); it does not upgrade the other 200 rows' summaries,
natures or concept links. The `incorporated` column (unknown on every row) was not tested.

**The same scan elsewhere (lead, not changed here).** Rows whose item is a page line but whose
location counts from an equation: err3.textxt:31, err4a.textxt:19, err4f1.textxt:45,
err4f3.textxt:39, 40, 41, 51 (e.g. "line 6 after (46)" carried as `v4a:p115:l6`).

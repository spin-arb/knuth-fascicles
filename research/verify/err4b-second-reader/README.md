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

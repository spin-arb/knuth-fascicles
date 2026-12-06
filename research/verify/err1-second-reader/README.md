# reproduce-and-verify--err1-second-reader: second reading of the err1 errata rows

**Question.** Do the resolved rows in `inventory/errata/err1.textxt/` (186 rows, written by
errata-resolution--err1 and merged in #66) hold up when a different participant reads a fresh
sample? The author already re-parsed all 190 heads mechanically (kind, page, date: 0 mismatches), so
this reading targets what that check did not test: whether the unit and item placements and the
summaries are justified.

**Frozen rule and budget (set before reading any row).** Sources: `sources/knuth/errata/err1.textxt`
(the SHA-256 is checked against the `sources/registry.tsv` pin before reading) and
`research/inventory/initial-research-surface/data/appc-index.tsv` (Appendix C anchors).
Sample: 50 of the 186 rows, chosen by `random.seed(20261207)` over the file-order ordinals
(`tools/sample.py`). Each sampled row is tested on four points:
1. `printed_key` equals the head, and `kind`, `page` and `date` follow from it.
2. Anchor consistency, checked mechanically (`tools/anchors.py`). Each unit row's page must not
   contradict the anchors. A contradiction means the page falls before the unit section's earliest
   anchor while an earlier section has an anchor at or after that page, or the reverse case past
   the section's last anchor.
   Rows with `standing = observed` must have a named basis: an anchor, the entry's own wording or a
   paired entry.
3. The `item` is justified by the head or the TeX body: an exercise, answer, equation or algorithm
   the text names. Otherwise it is the page/line form.
4. The `summary` states only what the TeX old/new text supports, and the `nature` fits.
A row agrees when all four points hold. Separately, the five pairs the author flagged (29-30 with
135-136, 14 with 124, 81 with 165, 56-58 with 153-156, 98-99 with 177) are checked for unit
agreement. Budget: one session. Success: every sampled row agrees, or every disagreement is listed
here and corrected in the inventory row.

## Result

Sample ordinals (file order, `sample.txt`): 7 8 11 12 18 25 26 29 30 31 32 36 37 41 42 44 48 56 57 58
61 63 66 69 72 76 79 81 84 86 89 97 101 107 108 116 126 129 136 142 156 157 160 165 167 169 170 173
184 187.

**46 of 50 rows agree on all four points; 4 disagreed and are corrected** in
`inventory/errata/err1.textxt/` (claim errata-resolution--err1-corrections).

1. Head: `printed_key`, `kind`, `page`, `date` and `location` match the head for **50/50** rows.
   These are re-derived with a separate head regex.
2. Anchors: `tools/anchors.py` runs over the whole file, not only the sample. All **172** rows
   with a numbered unit are consistent with the Appendix C anchors. The other 14 are the 7
   `unknown`, 3 `v1:answers` page rows and 4 appendix/index rows. It also tests each `observed`
   row against its own section's anchors. **Row 41** (exercise 31, p86, `v1:1.2.8`) was
   `observed` with basis A. Its page lies between 1.2.8's last anchor (p82) and 1.2.10's first
   (p96), and 1.2.9 has no anchor, so no anchor fixes the section. The head names only
   "exercise 31". The φ in its formula points to 1.2.8, but that is the topic basis (T). Row 39
   (p85, exercises 22-23, `v1:1.2.8`) rests on the same basis and is `provisional`.
   **Corrected: standing `observed` → `provisional`.**
3. Items: all 50 are justified by the head (exercise, answer, equation and algorithm numbers) or
   use the page form. Row 81's six parts were read to the end of the entry: (a) commutation,
   (b) cycle form, (c)-(d) solving for τ, (e)-(f) true/false. Its summary holds.
4. Summaries: 47 state only what the TeX supports. Three added context the TeX does not show.
   - **Row 8** said "the line listing values of the partition-number function is replaced". The
     head gives only a replacement for line −14; the old line's content is not in the file.
     Now: "Line -14 is replaced by an explicit list of the partition numbers p(0) through p(5)."
   - **Row 36** said "in the historical discussion". The head says "second full paragraph, last
     line". Now: "A page number on the last line of the second full paragraph is corrected from
     126 to 124."
   - **Row 142** said "dropping its closing citation". The TeX elides the dropped text
     (`239, and \dots\ 321.` becomes `239.`), so its nature is not shown. Now: "Answer 20 is
     shortened to end at 239, dropping the text that ran on to 321."

**Pairs.** In all five pairs the author flagged, the exercise rows and their answer rows share a
unit: 29-30/135-136 (1.2.6), 14/124 (1.2.2), 81/165 (1.3.3), 56-58/153-156 (1.2.10),
98-99/177 (2.3.4.1). All are `provisional`, and no pair member is anchor-fixed, so a pair cannot
raise standing. Row 135 is answer 24 with the same nt→tn change and date as row 29 (exercise 22).
The head says answer 24, and the row follows it.

**Leads outside the sample (not verdicts).**
- Row 35 uses the same "historical discussion" wording as row 36 did.
- Among the `observed` rows outside the sample, the own-anchor test did not bracket rows 38
  (eq. 13 on p83, 1.2.8, anchors 81-82) or 93 (p310, 2.3, no anchor). It also did not bracket
  answer rows 127, 137 and 143: no answer-zone anchor exists for 1.2.3, 1.2.6 or 1.2.7. Some of
  these may rest on wording or pairs (`research/errata/err1/data/annotations.tsv` basis column);
  a further reader should check each basis.

**Standing.** A second reader's check of 50 of 186 rows (27%), and an anchor-consistency check of
all 172 unit-bearing rows. It does not test `incorporated` or `concepts`. The surface v1 row now
reads 33 observed, 146 provisional, 7 unknown.

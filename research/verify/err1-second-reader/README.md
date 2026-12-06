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

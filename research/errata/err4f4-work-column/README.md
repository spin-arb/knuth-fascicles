# errata-resolution--err4f4-work-column: repair the work column of the err4f4 rows

**Question.** All 72 integrated rows of `inventory/errata/err4f4.textxt/` carried `work = v4f2`,
though every printed key begins `4f4.` and every unit is `v4f4:...` (found while resolving err4f6;
`research/errata/err4f6-resolution/findings.tsv`). Repair it at its source and rebuild, changing
nothing else.

**Frozen rule.** Only column 5 (`work`) may change, from `v4f2` to `v4f4`, in all 72 rows; every
other field byte-identical; `validate.py` clean. Budget: a few minutes.

**Result.** Cause: a literal `"v4f2"` in `research/errata/err4f4-resolution/tools/build_rows.py`
(copied from the err4f2 builder). Changed to `"v4f4"` and rebuilt: 72 rows changed, all in column
5 only (checked field by field against the previous files); `software/validate/validate.py`
0 problems.

**Not changed, noted.** The validator does not compare an errata row's `work` with its source
file. A rule would need to allow printed codes that other files record as printed (err1f1 rows
carry `141` and `1f1`; one err4f1 row carries `v4f0` for a head printed `4f0.`), so it is a schema
decision left to whoever next changes the validator.

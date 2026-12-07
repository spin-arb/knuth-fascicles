# err4f4: the provisional rows settled from the free pf4a and pf4b drafts

Investigation `errata-resolution--err4f4-pf4b-upgrade` (7 December 2026). The err4f4 inventory
(errata-resolution--err4f4-resolution) left 29 of its 72 rows `provisional`, 23 of them in 7.2.1.7 for
want of a free draft. Pre-fascicle 4b is that draft. An independent reading of every one of the 29
rows against the pinned pf4a/pf4b drafts, through the four observed draft-to-print offsets of
fascicle-inventory--v4f4-printed-units, raised 27 to `observed`, re-filed one, and left one provisional.

| product | content |
|---|---|
| `inventory/errata/err4f4.textxt/*.tsv` | 70 of 72 rows observed (was 43); :8 re-filed to v4f4:7 (provisional, parallel with err4f2.textxt:9); :75 provisional (added quotations, nothing to test); 2 items sharpened (:52 answer 53, :60 answer 108); 1 summary corrected (:37); 19 rows link concepts (was 15) |
| `data/verdicts.tsv` | per row: the rule applied, draft and page, what was read there, and the changed columns |
| `tools/apply.py` | applies the verdicts' changed columns to the TSVs, nothing else |
| `tools/check.py` | re-reads every verdict row against the vendored TeX (29/29) |

Method, frozen rule and the comparison with pf4b-history's alignment (no disagreement): [`LOG.md`](LOG.md).
Statements and next steps: [`findings.tsv`](findings.tsv).

Rebuild: fetch fasc4a.ps.gz and fasc4b.ps.gz into `sources/cache/`, check digests, convert as in
research/inventory/pf4b-history/README.md; `python3 -I tools/apply.py data/verdicts.tsv inventory/errata/err4f4.textxt`
is idempotent; `python3 -I tools/check.py .` from the repository root.

claim: fascicle-inventory--draft-errata-align-4f0-4a
by: claude-code
outcome: done
evidence: research/inventory/draft-errata-align-4f0-4a/

Campaign lead 3 (docs/campaigns/2026-12-07.md): err4f0 against the 2008 drafts and err4a against pf4a. A general aligner (`tools/align.py`) adds to the item test of the 4f1/4f2/4f4 alignments an automatic reading test: where an erratum says OLD becomes NEW, OLD is sought on the mapped draft page, in memory only. err4f0 was aligned concurrently by errata-resolution--err4f0-draft-align (#85); the two derivations agree on every zone offset and contradict on no row, and this one's readings confirm 12 of #85's 21 page-only rows and both of its off-by-1 rows (28/28 distinctive readings in 7.1.1/7.1.2 on the mapped page; pf0a 8 of 9). Kept as a companion table, `errata-align-4f0-readings.tsv`. err4a and all4a-pre: 38 rows in 7.2.1.6 against pf4a, Volume 4A = draft + 440 / + 735: 28 exact, 3 figures renumbered (4A = draft + 21), 3 off-by-1, 4 page-only. Surface rows: pf4a aligned; pf0b, pf0c reading results appended to #85's text.

Not done: err4a/all4a-pre outside 7.2.1.6 (521 rows) against the other drafts, which would give v4a (0%) page zones by provenance; pf0a unit records.

Accuracy: 24/24 rows re-read with a second extractor (Poppler -raw), seed 20261207; author's check. Validator 0 problems; frontier check clean.

Utility: 2 | the pf4a alignment is new; for err4f0 an independent replication plus reading evidence for rows the item test cannot reach.

claim: fascicle-inventory--draft-errata-align-4f0-4a
by: claude-code
outcome: done
evidence: research/inventory/draft-errata-align-4f0-4a/

Campaign lead 3 (docs/campaigns/2026-12-07.md), the parts still open: err4f0 against pf0b/pf0c and err4a against pf4a. A general aligner (`tools/align.py`) adds to the 4f1/4f2/4f4 item test an automatic reading test: where an erratum says OLD becomes NEW, OLD is sought on the mapped draft page in memory (no transcription). err4f0: all 60 rows in 7.1.1/7.1.2 align (55 exact, 5 page-only, none misaligned; 28/28 replaced readings on the mapped page). Two corrections to the err4f0 page map: 7.1.2's text is draft + 96 after its opening page (eq. (43) is an item test), and the introduction does have a draft, the pinned but uninventoried fasc0a, which carries 8 of 9 tested readings (answers + 87, fitted). err4a and all4a-pre: 38 rows in 7.2.1.6 against pf4a, Volume 4A = draft + 440 / + 735: 28 exact, 3 figures renumbered (4A = draft + 21), 3 off-by-1, 4 page-only. Surface rows pf0b, pf0c, pf4a updated.

Not done: err4a/all4a-pre outside 7.2.1.6 (521 rows) against the other drafts, which would give v4a (0%) its page zones; pf0a unit records.

Accuracy: 24/24 rows re-read with a second extractor (Poppler -raw), seed 20261207; author's check. Validator 0 problems; frontier check clean.

Utility: 2 | closes the remaining draft-errata alignments of lead 3 and corrects two premises of the err4f0 page map.

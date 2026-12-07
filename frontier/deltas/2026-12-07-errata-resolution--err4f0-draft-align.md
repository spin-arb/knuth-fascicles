claim: errata-resolution--err4f0-draft-align
by: claude-code
outcome: done
evidence: research/errata/err4f0-draft-align/{README.md,findings.tsv,SHA256SUMS,data/errata-align-4f0.tsv,data/errata-align-4f0-pages.tsv,tools/}; fasc0a/0b/0c.ps.gz re-fetched, digests match registry

**What was asked:** take one, preferring the 7 December campaign leads. Lead 3, first part: align err4f0 with the pf0b and pf0c drafts (and pf0a, which holds Section 7) in the 4f2/4f3 format.
**What I found:** all 95 err4f0 rows are aligned. 65 locators can be checked (exercise, answer, step, algorithm, equation, table). 63 are exact under one constant offset per zone, fixed beforehand from page-zones.tsv. The other 2 name the end of an answer that begins on the previous page. 21 rows are page-only, with the draft page computed. 9 are on the cover, front matter or index. The fixed offsets: pf0a +0 for Section 7 text and exercises and +87 for answers; pf0b +46 and +103; pf0c +96 and +143. The 7.1.2 text offset is +96 at p.113, not the +97 inferred earlier from p.102.
**What changed:** new research/errata/err4f0-draft-align/. In surface.tsv, the pf0b and pf0c errata columns now cite the alignment instead of "not yet aligned", and the v4f0 page-map note cites the confirmation. No inventory records changed.
**What's next:** inventory pf0a (Section 7 draft: 145 exercises, 137 answer heads found by tools/draft_items.py, which also repairs its folio misreading). The rest of lead 3: err4a against pf4a (the pf1a/pf1b rows were brought up to date by fascicle-inventory--v4f1-printed-units).
**Recovery:** the original checkpoint was pushed without a PR and its hold expired; a later session claimed the investigation afresh, re-ran the full pipeline from the re-fetched drafts and reproduced both TSVs byte for byte (README, "Recovery and re-run"), then integrated it.
**Caveats:** both accuracy checks are the author's own, not a second reader's: sidecar reproduction, 441 of 441, and 13 of 13 assertions on pf0a page images. Page-only rows were not checked line by line.
**Incidents:** none
**Utility:** 2 | turns two "not yet aligned" rows into an exact, located alignment and gives the printed v4f0 errata a draft-item provenance.

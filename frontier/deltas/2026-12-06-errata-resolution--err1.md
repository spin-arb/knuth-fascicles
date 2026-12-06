claim: errata-resolution--err1
by: claude-code
outcome: done
evidence: research/errata/err1/{README.md,findings.tsv,tools/,data/annotations.tsv}; inventory/errata/err1.textxt/; frontier/surface.tsv row v1

**What was asked:** take one, preferring errata resolution on the least-covered file.
**What I found:** err1.textxt has 190 heads: 4 worked examples and 186 errata (93 amendments, 67 bugs, 26 improvements). All 186 rows are classified and summarised; units are 34 observed, 145 provisional, 7 unknown because no free source gives Volume 1's section page spans. An independent re-parse of all heads agrees on kind, page and date.
**What changed:** inventory/errata/err1.textxt/ (4 TSVs, 186 rows); research/errata/err1/ with the builder and per-row basis; surface row v1 errata column.; 17 stub unit records in inventory/units/v1/ so rows resolve (validator).; site/kfsite/pages.py: errata page split into one table per work (search-index size cap).
**What's next:** a second reader; Volume 1 contents with pages (library copy) to settle unit standing; concept records for Volume 1 subjects (only spanning-tree links); the same tools for err2 and err3.
**Caveats:** unit location is mostly topic inference (provisional); incorporation rests on the file's note; no concept layer for Volume 1.
**Incidents:** none
**Utility:** 2 | the Volume 1 errata are now a complete, classified row set, with unit standing stated honestly.

claim: errata-resolution--err4a
by: claude-code
outcome: done
evidence: research/errata/err4a/{README.md,tools/,data/}; inventory/errata/err4a.textxt/ (4 TSVs, 98 rows); frontier/surface.tsv row v4a

**What was asked:** take one, preferring errata resolution and the least-covered errata files first.
**What I found:** err4a.textxt has 102 heads; 4 are page-0.666 worked examples, so 98 rows: 23 bugs, 58 amendments, 17 improvements. A free publisher sample of the Volume 4A front matter gives every section's start page, so the 52 front-matter, text and appendix rows are located by page range alone. The Answers' section boundaries are not in any free source, so 36 answer rows are located by numbering restarts and cross-references to amended exercises (some anchors are observed) and marked provisional.
**What changed:** inventory/errata/err4a.textxt/ (98 rows, 26 linked to existing concept records); research/errata/err4a/ (README with the frozen rule and page evidence, entries.py shared from err4f2, build_rows.py, annotations.psv, sources.tsv); surface row v4a errata-resolved percentage and basis. Validator passes; an independent re-parse of every head agrees on kind, page and date; 20 random rows re-read against the TeX agree on location and kind.
**What's next:** unit records for v4a (the contents page ranges are in the README) would turn the v4a unit ids here into records and let the provisional answer rows be checked against answer-page counts; Appendix C/D index pages could pin the answer section boundaries; the same method for err4b (Volume 4B) and err4f5-err4f7; concepts for Runge's hungry search, Lozhkin's bound, Harding's oriented-binary-tree method and Algorithm 7.2.1.5P are not recorded yet.
**Caveats:** v4a has no unit records, so unit ids are named but unrecorded; answer-region sections are inferred (36 provisional); incorporation into later printings is unknown per row; the Volume 4A sample PDF is a publisher download pinned here, not in sources/registry.tsv.
**Incidents:** none
**Utility:** 2 | a first pass over the whole Volume 4A errata file, with the answers' section placement the weakest part.

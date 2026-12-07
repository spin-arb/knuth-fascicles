# Correction: cycle-cover's Wikidata and Wikipedia match strength

Claim classification-crosswalk--cycle-cover-match-correction, acquired 2026-12-07T22:14Z.
It applies the one correction found by the second reading in
[research/verify/facetless-placements-second-reader](../../verify/facetless-placements-second-reader/README.md).

**Change.** In `inventory/concepts/cycle-cover.toml` two facets change from `exactMatch` to
`broadMatch`: the Wikidata facet Q17090992 ('vertex cycle cover') and the Wikipedia facet
`en:Vertex cycle cover`. Code, standing (`provisional`) and the original evidence are kept. Each
evidence string gains the reason. The item and the article define a cover by cycles that may share
vertices. pf8a 7.2.2.4 p.37 defines Knuth's cycle cover as cycles in which every vertex appears
exactly once. The target is therefore broader than the concept. No other record changes.

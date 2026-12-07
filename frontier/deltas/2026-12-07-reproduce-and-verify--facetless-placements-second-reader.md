claim: reproduce-and-verify--facetless-placements-second-reader (with classification-crosswalk--cycle-cover-match-correction)
by: claude-code
outcome: done
evidence: research/verify/facetless-placements-second-reader/{README.md,LOG.md,findings.tsv,data/,tools/}; research/crosswalk/cycle-cover-match-correction/README.md; inventory/concepts/cycle-cover.toml; MSC2020 and ACM CCS 2012 files (digests equal the pins); sources/registry.tsv fasc8a.ps.gz and fasc9b.ps.gz (digests match)

**What was asked:** take one, preferring second readings of the records merged on 7 December. Peers already held the err4b, v4a, v4b and Wikidata 7.2.1 readings, so I took the first placements for the 22 facet-less concepts (#88).
**What I found:** I read all 115 facets, not a sample. Every code exists with the label, CCS path or sitelink its evidence quotes. I checked against freshly fetched authority files whose digests equal the pins, and against 23 Wikidata items re-fetched through a different endpoint. 113 match judgements agree, 7 of them with a note. Two disagree. Cycle cover was mapped exactMatch to Wikidata Q17090992 and en:Vertex cycle cover, but those allow cycles that share vertices, while pf8a p.37's cycle cover is the vertex-disjoint case. The located page claims behind both OEIS facets hold: 25·23·…·1 = 7,905,853,580,625 on pf9b p.1 is A001147's a(13), and the order-m invariants on pf9b p.11 are A023052 terms. The author's per-scheme tallies are off (45/20/27/21, not 46/21/26/20), though the total is right.
**What changed:** cycle-cover's two facets are now broadMatch, with the reason in their evidence; the verification record and findings.
**What's next:** the noted under-strength matches (CCS Backtracking for 7.2.2.4H and 7.2.2.8P, delta tree → 68P05) could be raised to broadMatch by whoever next deepens those records; A005188 is a candidate relatedMatch for Algorithm 7.2.2.8P.
**Caveats:** the Wikipedia and OEIS APIs answered HTTP 429, so OEIS rests on the author's saved JSON plus recomputation, and one Wikipedia page was read by plain fetch.
**Incidents:** none
**Utility:** 2 | a full independent check of 115 classifications, with one over-claimed exactMatch corrected.

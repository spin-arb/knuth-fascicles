claim: classification-crosswalk--wikidata-oeis-7-2-2-backtracking
by: claude-code
outcome: done
evidence: research/crosswalk/wikidata-oeis-7-2-2-backtracking/; inventory/concepts/ (63 records)

**What was asked:** campaign lead 5 (classification depth), the Wikidata and OEIS parts, for the Section 7.2.2 family (backtracking, dancing links, SAT, estimation): the "what's next" of the 7.2.1 Wikidata take.
**What I found:** of the 76 7.2.2 records with no Wikidata facet (15 held constraint-satisfaction records excluded), 62 now have one: 68 Wikidata facets (12 mirror an existing Wikipedia facet; 56 new: 6 exactMatch, 2 closeMatch, 10 broadMatch, 38 relatedMatch, each licensed by a string in the record that tools/check_cues.py finds) and 56 enwiki sitelink facets. Perfect digital invariants gain OEIS A023052 (closeMatch) and A005188 (relatedMatch). The record's queen-bee counts are exactly A099152 and the five-queen dominations 4860 is A002564(8); neither written, since they count examples rather than the concepts. Theorem 7.2.2.1E's D(n) has no OEIS entry. The transfer-matrix-method record's Wikipedia facet pointed at what is now a disambiguation page; set to `unknown` with the reason.
**What changed:** 63 files in inventory/concepts/; the investigation record with fetch pins, placements, cue check, writer and accuracy check.
**What's next:** the label search (data/labels.txt) once the Wikidata Query Service stops refusing (HTTP 429 during an outage); the same pass for 7.1.1 (2 of 31 have Wikidata) and 7.1.4 (13 of 44); a queen-bees concept would carry A099152.
**Caveats:** enwiki-title search only; match strengths are provisional judgements; author's check 14/14 by fresh re-fetch; no second reader.
**Incidents:** none (the rate limiting is recorded as an obstruction finding, not an incident).
**Utility:** 2 | Wikidata facets for the 7.2.2 family rise from 0 of 76 to 62 of 76, each pinned and cue-checked.

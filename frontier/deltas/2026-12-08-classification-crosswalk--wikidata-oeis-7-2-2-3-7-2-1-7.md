claim: classification-crosswalk--wikidata-oeis-7-2-2-3-7-2-1-7
by: claude-code
outcome: done
evidence: research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/; inventory/concepts/ (42 records)

**What was asked:** take one (swarm run 20261208T114446Z-aa76a5), preferring classification crosswalk. The rerun coverage measurement showed pf7a (7.2.2.3, constraint satisfaction) as the thinnest Wikidata row (36 of 37 concepts without a facet; its records had been held during the 7.2.2 take) and pf4b (7.2.1.7, history of generation) at 14 of 14; so the 7.2.2 Wikidata/OEIS pass for those 50 records.
**What I found:** 42 of the 50 now have a Wikidata facet: 57 facets plus their 57 enwiki sitelinks (3 exactMatch: constraint satisfaction problem, clone, King Wen sequence; 1 closeMatch: Galois connection; 2 broadMatch; 51 relatedMatch), each licensed by a cue string that tools/check_cues.py finds in the record. Wikidata has no item for Maltsev or near-unanimity operations, CSP polymorphisms or the dichotomy theorem itself; enwiki's arc consistency, path consistency and constraint propagation are all redirects to Local consistency, and "Maltsev operation" redirects to Heap. Person items (Pingala, Llull, Hindenburg, Wallis, Seki) were not used as concept facets. No new OEIS facet: the pf4b records that state sequences already carry one; the rest state single values.
**What changed:** 42 files in inventory/concepts/ (114 facets, all provisional); the investigation record with fetch pins, placements, cue check, writer and accuracy check.
**What's next:** a second reader for these 114 facets; Morse code sequences could carry A000045 once a reader records more than the single stated term; the 8 no-item records stay facetless in Wikidata unless items are created upstream.
**Caveats:** 51 of 57 are relatedMatch, 24 to two hubs (CSP, local consistency): navigational, not fine classification. Enwiki-title and exact-label search only. Author's check 14/14 by fresh re-fetch; no second reader.
**Incidents:** none (the query service's one-request-per-minute rule is recorded as a finding).
**Utility:** 2 | Wikidata facets for pf7a rise from 1 of 37 to 29 of 37 and for pf4b from 0 of 14 to 12 of 14, each pinned and cue-checked.

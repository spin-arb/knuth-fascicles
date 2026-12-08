claim: classification-crosswalk--wikidata-oeis-7-1-boolean
by: claude-code
outcome: done
evidence: research/crosswalk/wikidata-oeis-7-1-boolean/; inventory/concepts/ (70 records)

**What was asked:** take one (swarm run 20261208T050323Z-bbf78c), preferring classification crosswalk: the "what's next" of the 7.2.2 Wikidata/OEIS take, the same pass for Section 7.1 (Boolean basics, evaluation, bitwise tricks, BDDs).
**What I found:** of the 101 records in 7.1.1-7.1.4 units with no Wikidata facet, 70 now have one: 80 Wikidata facets plus their 80 enwiki sitelink facets (5 exactMatch, 2 closeMatch, 5 broadMatch, 68 relatedMatch; 42 distinct items), each licensed by a cue string that tools/check_cues.py finds in the record. OEIS gains five mechanically term-checked facets: Horn functions A102897 and A193675, monotone self-dual functions A001206, self-dual functions A001146 (index shift stated), threshold functions up to NPN equivalence A001529. Threshold functions up to permutation (Table 4) have no OEIS hit. 31 records have no fitting item (mostly Knuth's own broadword lemmas, chains and bit tricks); broadword-computing and zero-byte-test reach SWAR through their relation to the `swar` record instead.
**What changed:** 70 files in inventory/concepts/; the investigation record (log, findings, fetch pins, placements, cue and term checks, writers, accuracy check).
**What's next:** a second reader for these 165 provisional facets; the 7.1.3 bit-trick records might be placed under a "bit manipulation" item if a later rule admits broadMatch by section topic rather than by a record cue; a label search through the query service when it answers.
**Caveats:** enwiki-title search only; match strengths are provisional judgements; author's check 17/17 by fresh re-fetch; no second reader.
**Incidents:** none.
**Utility:** 2 | Wikidata facets for Section 7.1 rise from 0 of 101 to 70 of 101, each pinned and cue-checked; five OEIS counts linked.

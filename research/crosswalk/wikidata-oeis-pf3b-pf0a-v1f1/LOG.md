# wikidata-oeis-pf3b-pf0a-v1f1: investigation log (append-only)

Claims: `classification-crosswalk--wikidata-oeis-pf3b-pf0a-v1f1` (mechanisms
facets:wikidata:pf3b-pf0a-pf0c-v1f1-v2 and facets:oeis:pf3b-pf0a-pf0c-v1f1-v2; this directory and the
63 concept files in data/family.txt) and `classification-crosswalk--wikidata-oeis-pf3b-occurrences`
(mechanisms facets:wikidata:pf3b-pf0a-occurs-only and facets:oeis:pf3b-pf0a-occurs-only;
research/crosswalk/wikidata-oeis-pf3b-occurrences/ and the 45 concept files in its data/family.txt),
both acquired 2026-12-08T12:57Z by claude-code, swarm run 20261208T125217Z-28d94c, master 27f536c981.
The two families are one pass: the work, tools and data live here; the second directory keeps its
own family list and findings. Draws on research/crosswalk/wikidata-oeis-7-2-2-backtracking at
27f536c981 (tools reused, re-pinned here).

Why this range: measured at 27f536c981 over inventory/concepts (non-merged records), Wikidata coverage by the
unit a record is defined in is thinnest for pf3b (0 of 47 records, counting those that only occur
there), pf0a (3 of 19), v1f1 (1 of 11), pf0c (8 of 14) and the pf2/pf3a/v2/v3 strays; 7.1 and 7.2.2
had their passes earlier today. Campaign lead 5 (classification depth), coverage-balance rule.

## Frozen rule (2026-12-08T13:00Z, before any lookup)

- **Family:** (A) the 63 records with a defined_in unit in pf0a, pf0c, pf2a, pf2b, pf3a, pf3b, v1f1,
  v2 or v3 and no `wikidata` facet (data/family.txt); (B) the 45 records with empty defined_in
  that occur in one of those units and have no `wikidata` facet
  (research/crosswalk/wikidata-oeis-pf3b-occurrences/data/family.txt). 108 records.
- **Schemes:** Wikidata, with the English Wikipedia sitelink of each placed item; OEIS.
- **Wikidata rule** (as in wikidata-oeis-7-2-2-backtracking): a facet is written only for an item
  fetched from Wikidata in this investigation (QID, English label, description, enwiki sitelink kept
  in data/). Match strength is a classification judgement, so the facet is `provisional`; never a
  bare tag. exactMatch or closeMatch only where the item is the record's concept; broadMatch where
  the item is a named superclass the record's own text places it in; narrowMatch where the item is
  a named special case the record's text names as part of its scope (added to the 7.2.2 rule, which
  forced such cases to relatedMatch; the 7.1 second reader used narrowMatch for this); relatedMatch
  only where the record's text names the item's subject. Each new placement carries a cue string
  that tools/check_cues.py must find in the record. An enwiki title that is a redirect is used only
  for the item its target belongs to, checked against the sitelink. No fitting item: listed with
  the strings searched; no guessed QID.
- **OEIS rule:** written only where the record's own text states a count or sequence and the
  fetched entry's terms agree mechanically with the values the record states or that its stated
  definition yields by a computation kept in tools/ (terms compared by script); match
  `relatedMatch` (the sequence counts instances of the concept) unless the concept is the
  sequence; standing `provisional` for the match.
- **Accuracy check:** before integration, re-fetch at least 10 written facets (or all) and compare.
- **Budget:** about 2 hours wall time; Wikidata Query Service at most ~10 requests, page endpoints
  at most ~150, OEIS at most ~50.

## Attempts

### Attempt 1: title resolution (tools/resolve.py, data/resolved.json, 2026-12-08T13:05Z)
127 candidate enwiki titles (data/candidates.tsv maps each to the concept it was drawn for;
data/titles.txt). The enwiki Action API answered HTTP 429, so tools/resolve.py was changed before use
to one Wikidata Query Service request for exact enwiki sitelinks (which are never redirects), with
Special:ItemByTitle (follows redirects) for the titles that missed; each redirect is visible as title
differing from sitelink. 116 of 127 resolved. Redirects noticed and handled: "Partition (number
theory)" -> Integer partition (Q1082910); "Computus" -> Date of Easter; "Graeco-Latin square" ->
Mutually orthogonal Latin squares (Q615342); "Q-binomial theorem" -> Gaussian binomial coefficient
(used only as relatedMatch); "Spence's function" -> Dilogarithm (Q1290753); "Permutation statistic"
-> Random permutation statistics (not used). "Heine's identity" (Q5699656) is the Fourier expansion
of a reciprocal square root, not the q-series identity of basic-hypergeometric-series: not used.
"Arctic circle theorem" (domino tilings) and "Combinatorial class" were rejected as not the records'
concepts.

Round 2 (data/titles-2.txt, data/resolved-2.json, 13:08Z): 30 more titles; 19 resolved.
"Sylvester's theorem" is a disambiguation page; "Odd cycle" redirects to Cycle graph (not used).

### Attempt 2: exact label search (tools/labels.py, data/labels.txt, data/labels.json, 13:10Z)
One Query Service request for 39 exact English labels/aliases (case-sensitive). The first try was
answered HTTP 429 ("1 req / min during an outage"); a retry 70 s later answered. Hits: perfect
partition (Q112977092, no enwiki article), Bonferroni inequalities (Q114043610), degree sequence
(Q13368642), pentagonal number theorem (Q282649, not used: no family record names it), orthogonal
Latin squares (alias of Q615342). No item for Stanford GraphBase, strict partition, binary partition,
self-conjugate partition, Landau's theorem, Chase's sequence, MMIXAL, Shannon-Lupanov, multiset
permutation, Dyson's crank, Temperley's curve, Durfee rectangle, joint partition, P-partition,
Erdos-Lehner, vector partition, Wang-Wang, partition Gray code, revolving door algorithm.

### Attempt 3: placements (data/placements.tsv, tools/check_cues.py, tools/write_facets.py)
134 placements on 90 of the 108 records, 94 distinct items, all `new` (the family had no Wikipedia
facet to mirror, except algorithm-7-2-1-2l's section-anchored en:Permutation facet, which is not the
whole item, so its Wikidata placement is relatedMatch rather than a mirrored closeMatch). By match:
33 exactMatch, 6 closeMatch, 18 broadMatch, 14 narrowMatch, 63 relatedMatch. Every cue is found in
its record by tools/check_cues.py (134/134; one drafted cue, chases-sequence -> combination, was
found only in a relation id and the placement was dropped before writing). Items pinned from
Special:EntityData with lastrevid (data/items-20261208.json, 94 items, 13:16:53Z). Written by
tools/write_facets.py: 134 Wikidata facets and 132 enwiki sitelink facets (perfect partition has no
enwiki article; algorithm-7-2-1-2l keeps its own section facet), all `provisional`.
software/validate/validate.py: 0 problems.

Judgement notes. narrowMatch is used where the record's scope names the item as one of its cases
(graph-algebra's seven operations, independent-set's three notions, bipartite-graph's complete
bipartite and star graphs, multiset-partition's integer partitions, MMIX traps). The independent-set
record covers independent sets, vertex covers and cliques together, so each item is narrower than
the record. graphical-degree-sequence -> degree sequence is closeMatch: the record's graphical
sequences are exactly the degree sequences of simple graphs. dyson-rank -> Rank of a partition is
closeMatch because the item's article covers more than one rank.

Not placed (18; strings searched in data/titles*.txt and data/labels.txt): algorithm-7-1-2l,
footprint-heuristic, minimum-memory-computation, top-down-bottom-up-chain-search, theorem-7-1-2l,
theorem-7-1-2s (the records speak of Boolean chains; none names circuits or circuit complexity, so
the rule does not license Boolean circuit or circuit complexity), chases-sequence, theorem-7-2-1-3w,
theorem-7-2-1-4h, stanford-graphbase (no Wikidata item found by label), theorem-4-3-1b,
leading-digit-quotient-estimate, two-leading-digit-quotient-estimate (division sub-steps; not
searched beyond "Division algorithm" and "Long division", which are the whole algorithm), p-partition,
ramanujan-1psi1-summation, random-generation, ranking-and-unranking, sum-product-equation (OEIS only).

### Attempt 4: OEIS (tools/terms.py, tools/oeis.py, tools/compare_oeis.py, 13:13Z)
tools/terms.py computes, from each record's own definition or generating function, the sequence it
states (data/terms.tsv), and reproduces the graphical-degree-sequence record's check counts exactly
(33,089 nonincreasing sequences with n <= 9 less the 9 all-zero ones; 6,058 graphical). Nine term
searches and one search for the record's own list (data/oeis-queries.tsv; data/oeis-20261208.json).
tools/compare_oeis.py aligns offsets and compares terms: 10/10 agree (data/oeis-compare.txt).
Written by tools/write_oeis.py, `provisional`: distinct-part-partition A000009,
euler-distinct-odd-partition-theorem A000009, self-conjugate-partition A000700, binary-partition
A018819, perfect-partition A002033, jacobi-cube-identity A010816, graphical-degree-sequence A004251,
landau-tournament-theorem A000571, sum-product-equation A033179 (all relatedMatch) and
sum-of-divisors-function A000203 (exactMatch: the concept is sigma(n)). Example counts in records
(the euro change count 4563, the Paige-Tompkins transversal counts, the SGB component orders) were
not searched: they count examples, not the concepts (as in the 7.2.2 take).

### Accuracy check (frozen rule: re-fetch >= 10; seed 20261208, 2026-12-08T13:20:18Z)
20 seeded Wikidata placements re-fetched from Special:EntityData and all 10 OEIS facets re-fetched by
id (tools/accuracy_check.py; data/accuracy-check.tsv): label or name quoted in the evidence, match
equal to the placement, sitelink present as the record's Wikipedia facet, first 8 OEIS terms equal to
the pin; 30/30.

### Outcome
Wikidata coverage of the 108-record family: 0 -> 90 records (134 facets, 94 items), plus 132
Wikipedia facets and 10 OEIS facets. By unit: pf3b-centred family B 40 of 45; family A 50 of 63.
Budget: about 25 minutes of the 2 hours; Query Service 4 requests, page endpoints ~105, OEIS 20.

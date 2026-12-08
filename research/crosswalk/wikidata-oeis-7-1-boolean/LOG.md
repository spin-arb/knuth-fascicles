# wikidata-oeis-7-1-boolean: investigation log (append-only)

Claim: `classification-crosswalk--wikidata-oeis-7-1-boolean` (mechanisms facets:wikidata:7.1-boolean and
facets:oeis:7.1-boolean; paths this directory and the 101 concept files in data/family.txt), acquired
2026-12-08T05:14Z by claude-code, swarm run 20261208T050323Z-bbf78c. Draws on
research/crosswalk/wikidata-oeis-7-2-2-backtracking at 7de54b406a, whose "what's next" named this pass
(7.1.1: 2 of 31 records with Wikidata; 7.1.4: 13 of 44) and whose tools are copied here
(tools/write_facets.py re-pinned to this directory's items file; the rest unchanged).

## Frozen rule (adopted at acquisition, 2026-12-08T05:14Z, before any lookup; written down 05:19Z)

- **Family:** the 101 concept records defined in or occurring in a Section 7.1.1, 7.1.2, 7.1.3 or
  7.1.4 unit (any work) with no `wikidata` facet at 7de54b406a (data/family.txt, from tools/select_family.py at
  selection time: every non-merged record whose defined_in/occurs_in names such a unit). No live hold
  owned any of them (the live holds at 05:14Z owned pf5a probability records and nothing else here).
- **Schemes:** Wikidata (and the English Wikipedia sitelink of any item placed); OEIS.
- **Wikidata rule:** exactly the rule of wikidata-oeis-7-2-2-backtracking. A facet is written only for
  an item fetched in this investigation (QID, English label, description and enwiki sitelink kept in
  data/); the match strength is a classification judgement, so the facet is `provisional`; never a
  bare tag. New placements use exactMatch or closeMatch only where the item is the record's concept,
  broadMatch where the item is a named superclass the record's own text places it in, relatedMatch
  only where the record's text names the item's subject. Every new row carries a `cue` (a string in
  the record's label, aliases, summary, content or relations) that tools/check_cues.py must find. A
  concept with no fitting item is listed as `no item found`; no guessed QID. A theorem, lemma,
  corollary or lettered algorithm gets at most one relatedMatch, to the most specific item its text
  names.
- **OEIS rule:** a sequence facet is written only where the record's own text states a count or
  sequence whose terms are matched by the OEIS entry fetched in this investigation (A-number, name,
  offset and terms kept in data/), compared mechanically (tools/oeis_compare.py); match strength
  `relatedMatch` (the sequence counts instances of the concept) unless the concept is the sequence;
  standing `provisional` for the match. Disagreeing terms: not written. An index shift between the
  record's n and the entry's offset is allowed only when stated in the facet.
- **Accuracy check:** before integration, re-fetch >= 10 written facets (QID label/sitelink; OEIS
  name/terms) and compare.
- **Budget:** about 1.5 hours of wall time (custody deadline 07:03Z); Wikidata page endpoints at most
  ~200 requests at one per 3 s; OEIS at most ~40.

## Attempts

### Attempt 1: OEIS (tools/oeis.py, tools/oeis_compare.py, 2026-12-08T05:16Z-05:18Z)
Every comma-separated count of four or more terms in the 101 records that no OEIS facet already
carries was searched (data/oeis-queries.tsv, 17 queries, data/oeis-20261208.json), and the six
candidate entries re-read by id (data/oeis-ids-20261208.json). Five placements pass the mechanical
comparison of terms and offsets and the cue check (data/oeis-placements.tsv,
data/oeis-compare-output.txt, 0 misses): horn-function A102897 (Table 3) and A193675 (Table 4);
self-dual-boolean-function A001206 (monotone self-dual, Table 3 'both') and A001146 (2^(2^(n-1)),
index shift by one, stated in the facet); threshold-function A001529 (Table 5, NPN classes). All
relatedMatch, provisional. Written by tools/write_oeis.py.

No OEIS hit (recorded, nothing written): threshold functions up to permutation (Table 4: 2, 4, 10,
34, 178, 1720, 590440); theorem-7-1-2s's r(n) = 1, 1, 2, 3, 5, 9, 16, 29, ...; Bmax(Z_n) of
theorem-7-1-4x (4, 9, 24, 71, ...); master-profile-chart's Bmin and Bmax of the n x n product base;
minimum-memory-computation's class tallies; top-down-bottom-up-chain-search's canalizing cost tallies.
Most of these are this project's own computations, not printed values, so their absence from OEIS
is expected.

### Attempt 2: Wikidata page endpoints (tools/lookup_pages.py, 2026-12-08T05:15Z-05:24Z)
The query service was not tried again (it refused the drawn-on take at 00:30Z); the page endpoints
were used from the start: 76 candidate enwiki titles (data/titles.txt), 71 resolved, 5 not
(Canalizing function, Hidden weighted bit function, Self-dual function, Threshold function, Variable
ordering) (data/wikidata-pages-lookup.json, 05:24:30Z). Redirects checked against the sitelink:
'Beneš network' lands on Clos network (Q4418086), 'Monotone Boolean function' on the monotonic
function item (not used), 'Reduced ordered binary decision diagram' on BDD, 'Shannon expansion' on
Boole's expansion theorem (not used), 'Comparator' on the electronics device (not used).

### Attempt 3: placements (data/placements.tsv, tools/check_cues.py, tools/write_facets.py)
80 placements on 70 of the 101 records, 42 distinct items (data/items-20261208.json): 5 exactMatch
(median-algebra, median-graph, mmix-computer, multilinear-representation -> Zhegalkin polynomial,
symmetric-boolean-function), 2 closeMatch (horn-function -> Horn clause, multilinear-representation ->
algebraic normal form), 5 broadMatch, 68 relatedMatch. All `new` (no record in the family had a
Wikipedia facet to mirror). One draft row failed the cue check (theorem-7-1-4a -> BDD: the record
says QDD and B(f) but never 'BDD') and was dropped. check_cues: 0 misses. Written: 80 Wikidata and
80 enwiki sitelink facets, all `provisional`. software/validate/validate.py: 0 problems.

No item found or no licensed placement (31): algorithm-7-1-2l, bit-extraction-by-delta-shifts,
bit-mapping-by-cyclic-delta-shifts, broadword-chain, broadword-computing and zero-byte-test (both
already related to the `swar` record, which carries Q3460296; a direct facet would duplicate the
relation), corollary-7-1-1c, corollary-7-1-1f and theorem-7-1-1f ('Comparator' is the electronics
item; no comparator-network item fetched), corollary-7-1-3i, -3m, -3w, delta-swap,
footprint-heuristic, lemma-7-1-3a, -3b, levialdi-shrinking (thinning is a different transformation),
magic-masks, minimum-memory-computation, navigation-pile, pattern-01r-detection,
scattered-accumulator, sheep-and-goats-operation, submask-enumeration, ternary-to-two-bit-encoding,
theorem-7-1-1p (Post's median theorem; Post's lattice is the clone lattice, not named by the
record), theorem-7-1-1t (no Chow-parameters item), theorem-7-1-2l, theorem-7-1-2s (the records say
'chain', never circuit), theorem-7-1-4a, top-down-bottom-up-chain-search.

### Accuracy check (tools/accuracy_check.py, seed 20261208, 05:27:59Z)
12 sampled Wikidata placements re-fetched from Special:EntityData and all 5 OEIS entries re-fetched
by id: 17 of 17 agree (label quoted in the facet evidence, match as placed, enwiki facet = sitelink;
OEIS name quoted and every record term present) (data/accuracy-check.tsv). The copied tool printed
the denominator as 14; corrected afterwards (data/accuracy-check-summary.txt).

## Verdict
Wikidata coverage of the Section 7.1 family rises from 0 of 101 to 70 of 101 (80 facets, provisional
match strengths); OEIS gains 5 sequence facets on 3 records. No second reader.

### Integration note (05:33Z)
Merging origin/master (92ab0d51b8) conflicted in inventory/concepts/family-algebra.toml: the
contested-placements consolidation (#159, whose hold declared no paths) withdrew its MSC2020 05A18
facet. Resolved by keeping master's facets and appending this investigation's four; validate 0
problems, frontier check 0 errors.

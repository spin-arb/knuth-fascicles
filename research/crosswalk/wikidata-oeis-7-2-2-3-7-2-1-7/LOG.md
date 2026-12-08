# wikidata-oeis-7-2-2-3-7-2-1-7: investigation log (append-only)

Claim: `classification-crosswalk--wikidata-oeis-7-2-2-3-7-2-1-7` (mechanisms
facets:wikidata:7.2.2.3-csp, facets:wikidata:7.2.1.7-history, facets:oeis:7.2.2.3-csp,
facets:oeis:7.2.1.7-history; paths this directory and the 50 concept files in data/family.txt),
acquired 2026-12-08T11:49Z by claude-code (swarm run 20261208T114446Z-aa76a5). Draws on
research/crosswalk/wikidata-oeis-7-2-2-backtracking at 86af5b6531, whose tools are reused here
(copied into tools/ and re-pinned). Why this range: the coverage measurement of
research/synthesis/coverage-feda89/tools/coverage.py, rerun at 86af5b6531, shows pf7a (7.2.2.3,
constraint satisfaction) as the thinnest Wikidata row (36 of 37 concepts without a Wikidata facet;
its 15 constraint-satisfaction records were held by a second reader during the 7.2.2 take) and pf4b
(7.2.1.7, the history of generation) at 14 of 14 without one.

## Frozen rule (2026-12-08T11:52Z, before any lookup)

- **Family:** the 50 concept records with a pf7a or pf4b `defined_in` locator and no `wikidata` facet
  at 86af5b6531 (data/family.txt): 36 from pf7a, 14 from pf4b.
- **Schemes:** Wikidata (and the English Wikipedia sitelink of any item placed); OEIS.
- **Wikidata rule:** as in wikidata-oeis-7-2-2-backtracking. A facet is written only for an item
  fetched in this investigation (QID, English label, description, enwiki sitelink and revision kept in
  data/); the match strength is a classification judgement, so the facet is `provisional`; never a
  bare tag. Where the record already carries a Wikipedia facet whose article's item is fetched, the
  Wikidata facet takes the same match strength (basis `mirror`). New placements use exactMatch or
  closeMatch only where the item is the record's concept, broadMatch where the item is a named
  superclass the record's own text places it in, relatedMatch only where the record's text names the
  item's subject; each new placement carries a `cue`, a string of the record that tools/check_cues.py
  must find. An enwiki title reached through a redirect is compared with the item's sitelink and
  never used as an exact match unless the sitelink is the concept. A concept with no fitting item is
  listed as `no item found` with the strings searched; no guessed QID.
- **OEIS rule:** a sequence facet is written only where the record's own text states a count or
  sequence whose terms are matched mechanically by an OEIS entry fetched here (A-number, name and
  terms kept in data/); relatedMatch (the sequence counts instances) unless the concept is the
  sequence; standing `provisional`. Disagreeing terms: not written.
- **Accuracy check:** before integration, re-fetch >= 10 written facets (or all, if fewer) and compare.
- **Budget:** about 1.5 hours of wall time; at most ~120 Wikidata page requests (or ~10 query-service
  requests), ~25 OEIS requests.

## Attempts

### Attempt 1: Wikidata Query Service (tools/lookup.py, 2026-12-08T11:55Z-11:59Z)
The query service answered again, under the outage rule "1 req / min" (HTTP 429 on a second request
inside the minute). tools/lookup.py, re-pinned from the 7.2.2 take, now retries HTTP 429 after 75 s
(at most 4 tries). Two requests kept in data/wdqs-lookup.json: 57 exact enwiki titles
(data/titles.txt), 36 resolved to an article; 40 exact English labels or aliases (data/labels.txt),
which added nothing usable (label hits were homonyms: polymorphism in biology, crystals and
programming; clone in computing and biology; Ars Magna as Cardano's book; Genjikō a disambiguation).
The title query matches article titles only, so redirects were not followed.

### Attempt 2: redirect resolution (tools/lookup_pages.py, data/titles-2.txt, 2026-12-08T12:00Z)
20 titles absent from attempt 1 resolved through Special:ItemByTitle (which follows enwiki
redirects), data/wikidata-pages-lookup-2.json. Arc consistency, Path consistency and Constraint
propagation all redirect to Local consistency (Q3407510), so each is used only as relatedMatch with
the redirect named in the note. "Maltsev operation" redirects to Heap (mathematics) (Q5691503), a
structure the maltsev-operation record never names: not used. Chandaḥśāstra and Ars Magna (Ramon
Llull) redirect to the person articles Pingala and Ramon Llull; Chandas to Sanskrit prosody. No
article: Genji-kō, Genji-ko, Genji-mon, Polymorphism (mathematics|algebra), Near-unanimity function,
Ludus clericalis, Proteus verse, Yamatarajabhanasalagam, Feder–Vardi conjecture.

Judgement recorded once here: person items (Pingala, Llull, Hindenburg, Wallis, Seki) are not placed
as facets of concept records; persons are reached through `attributed-to` relations, and no concept
record on master carries a person QID as a facet.

### Attempt 3: placements (data/placements.tsv, tools/check_cues.py, tools/write_facets.py)
57 placements on 42 of the 50 concepts, 28 distinct items fetched afresh from Special:EntityData at
2026-12-08T12:02:37Z (data/items-20261208.json; tools/lookup_pages.py with QIDs only). All 57 are
`new` (no family record had a Wikipedia facet to mirror): 3 exactMatch (constraint satisfaction
problem, clone, King Wen sequence), 1 closeMatch (Galois connection, for Knuth's polarity), 2
broadMatch (indicator problem under CSP; yamatarajabhanasalagam under De Bruijn sequence), 51
relatedMatch. tools/check_cues.py finds all 57 cues (0 misses). Schaefer's dichotomy theorem is the
{0,1} case of Theorem 7.2.2.3D, so narrowMatch would be the exact relation, but the frozen rule
admits only exact/close/broad/related for new placements: relatedMatch with the reason in the note.
Written by tools/write_facets.py (PIN re-pointed to this directory): 57 Wikidata facets and 57
enwiki sitelink facets (114), all `provisional`. software/validate/validate.py: 0 problems.

No item found (8; no wikidata facet written): csp-polymorphism (only homonyms), maltsev-operation
and lemma-7-2-2-3m (the enwiki redirect lands on Heap), lemma-7-2-2-3n, theorem-7-2-2-3f,
mcc-sparse-set-method, hindenburg-combinatorial-school and llull-combinatorial-art (only the person
items).

### Attempt 4: OEIS (no request made)
The rule needs a count or sequence stated by the record whose terms an OEIS entry matches. The pf4b
records that state sequences (genji-ko, indecomposable-set-partition, king-wen-ordering) already
carry observed OEIS facets from research/inventory/pf4b-history-concepts. The others state single
values (44 compositions of 7 with parts <= 3; 21 Morse code sequences of 7 beats; 52 factorizations
of a^3 b^2 c; 3312 scanning verses) or counts of examples (9 and 20 ternary polymorphisms, 7
closed sets), which a reverse search cannot match to the concept mechanically. Morse code sequences
are counted by the Fibonacci numbers (A000045) by the record's own formula F(m+1), but with a single
stated term the rule's mechanical comparison is not met: left for a reader who adds the terms.

### Accuracy check (frozen rule: re-fetch >= 10; seed 20261208, 2026-12-08T12:04:20Z)
14 placements sampled and re-fetched from Special:EntityData (tools/accuracy_check.py, OEIS part
dropped; data/accuracy-check.tsv): fetched label quoted in the evidence, match equal to the
placement, enwiki sitelink present as the record's Wikipedia facet; 14/14.

### Outcome
Wikidata coverage of the 50-record family: 0 -> 42 (57 facets) plus 57 Wikipedia facets; pf7a goes
from 1 of 37 concepts with a Wikidata facet to 29 of 37, pf4b from 0 of 14 to 12 of 14. 51 of the 57
are relatedMatch, 24 of them to two hubs (constraint satisfaction problem, local consistency): this
is a navigational layer, not a classification of Knuth's own lemmas. Budget: about 20 minutes of the
1.5 hours; 4 query-service requests (2 refused by the rate rule), ~70 Wikidata page requests, 0 OEIS.

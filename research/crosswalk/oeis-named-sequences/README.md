# oeis-named-sequences

Investigation `classification-crosswalk--oeis-named-sequences` (campaign lead 5, docs/campaigns/2026-12-07.md:
"an OEIS entry for every concept whose text names an integer sequence, located").

## Question

For each concept record without an OEIS facet whose text quotes a run of five or more integers
(35 records at master f900b2a8, listed by `tools/runs.py`), is the run an integer sequence indexed
by a parameter, and if so which OEIS entry carries it?

## Rule (frozen before any OEIS query)

1. **Sequence or data.** A quoted run is a *sequence* only when the record says it is indexed by a
   parameter (n = 1..9, C = 0..7, k = 0..n, D(0..21), "the sequence ..."). Worked-example values,
   permutations, cost vectors of one instance, profiles of one function and dictionary counts are
   *example data*: no facet, recorded as such in `data/verdicts.tsv`.
2. **Search.** Each sequence run is searched on oeis.org (`/search?q=<terms>&fmt=json`); the raw
   response is pinned in `data/oeis/` with its SHA-256 in `authorities.tsv`. A candidate entry is
   then fetched by id and its `data` field compared term by term.
3. **Match strength** (SKOS). `exactMatch`: the entry's name defines the same quantity and every
   quoted term appears in its data, contiguously, at the indices the record gives (offset checked).
   `closeMatch`: same terms, same quantity up to a stated normalisation (offset shift, classes vs
   functions, up to symmetry). `relatedMatch`: the entry is a different quantity that shares the
   quoted terms or is named in the record as the source. Nothing weaker is recorded.
4. **Standing.** `observed` when the terms were compared against the pinned entry JSON and agree;
   the match strength stays a classification judgement and the evidence says so. `provisional`
   if any term could not be compared (truncated data, b-file only). A run with no entry found is
   recorded `no OEIS entry found (search pinned)`, never forced onto a near miss.
5. **Records.** Facets are appended to the concept's `facets` array only; no other field changes.
   Only the 35 declared concept files are written.
6. **Re-verification before integration.** Every facet written is re-checked by a separate script
   (`tools/verify.py`) that re-reads the pinned JSON and the concept text and recomputes the
   contiguous match; all must pass.

## Budget

At most 80 OEIS requests (search plus id fetches), spaced at least 1 s apart; one session; no
other authority queried.

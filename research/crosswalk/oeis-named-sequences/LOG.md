# Log: oeis-named-sequences

## 2026-12-07, session 6a76988fc3ae

Rule and budget frozen in README.md before the first OEIS query.

1. `tools/runs.py` over master f900b2a8: 62 quoted runs of five or more integers in 35 concept
   records without an OEIS facet (`data/runs.json`). A literal search for `OEIS`/`A` numbers in
   records without an OEIS facet found one more lead the run regex cannot see: binary-decision-diagram
   names A007341 for a single coefficient (pf1b p.10).
2. Each run classified by rule 1 (`data/verdicts.tsv`): 23 concepts carry example data only
   (worked-example values, permutations, one instance's profile, thousands-separated single
   numbers, dictionary counts); 12 carry parameter-indexed sequences.
3. OEIS: 26 successful requests (pins in `authorities.tsv`, bodies in `data/oeis/`), plus about
   five TLS connection resets retried; within the 80-request budget. Searches return whole
   entries, so the entry JSON is pinned by the search that found it, except A182105 and A007341,
   fetched by id.
4. Clarification of rule 3, written before any facet: no concept record here is itself a
   sequence, so the match is between the concept and the entry. `closeMatch` is used where the
   entry counts exactly the concept's own objects by the record's index (krom-function, A109457);
   `relatedMatch` otherwise, as earlier records did for A000170 on backtracking.
5. Facets written by `tools/apply.py` (facets array only): 7 facets on 6 concepts, all standing
   observed for the terms, strength a judgement:
   krom-function A109457 closeMatch and A109458 relatedMatch; tamari-lattice A027686;
   backtracking A272435; backtrack-cost-estimation A002449; sat-restarts A182105;
   binary-decision-diagram A007341. Index offsets agree wherever the record gives an index
   (A109457, A109458 from n = 0; A272435 from n = 1; A182105 from 1; A007341 a(8)); A027686 and
   A002449 are matched as contiguous runs because the records quote no index.
6. No entry found for 7 concepts' sequences (boolean-chain Tables 1-2, full-adder s(n),
   master-profile-chart Bmin/Bmax, minimum-memory-computation Cm, theorem-7-1-2s r(n),
   theorem-7-2-2-1e D(n), top-down-bottom-up-chain-search Cc). Each search body is pinned and
   shows no results; recorded as findings, no facet forced.
7. Re-verification (`tools/verify.py`, independent of apply.py): re-reads every pinned body,
   checks its digest, finds the quoted run contiguously at the stated index, finds the run in the
   concept text and the facet in the record; also re-checks that every "no entry" search body is
   empty. 23/23 PASS (7 facets, 16 empty searches). `frontier.py check` 0 errors;
   `software/validate/validate.py` 0 problems.

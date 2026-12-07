# reproduce-and-verify--oeis-named-sequences-second-reader: second reading of the OEIS facets of #87

**Question.** Do the OEIS facets and the sequence/example-data verdicts written by
classification-crosswalk--oeis-named-sequences (#87, merged 2026-12-07 as 497d5a54) hold up when a
different reader re-derives every verdict blind from the concept text and re-compares every facet
against a freshly fetched OEIS entry?

**Frozen rule and budget (set before reading the first reader's verdicts or facets).**

1. *Candidate set, independently.* My own extractor (`tools/candidates.py`, written without reading
   the first reader's `tools/runs.py`) lists every concept record at the pre-merge master
   `f900b2a8` that has no OEIS facet and whose `content` text quotes a run of five or more integers
   separated by commas. The candidate set is compared with the first reader's 35.
2. *Blind verdicts.* For each candidate, before opening `data/verdicts.tsv` or `data/facets.tsv`
   of #87, I record my own verdict in `data/blind-verdicts.tsv`: *sequence* (the record indexes the
   run by a parameter or calls it a sequence) or *example data*, using #87's own rule 1 as the
   definition, since the question is whether that rule was applied faithfully.
3. *Fresh comparison.* For every facet #87 wrote, and every run I judge a sequence, the OEIS entry is
   fetched again by id (`/search?q=id:A......&fmt=json`) and pinned in `data/oeis/` with its
   SHA-256; every quoted term is compared contiguously, and the offset where the record gives one.
   Match strength is judged against #87's rule 3 (exactMatch/closeMatch/relatedMatch).
4. *Agreement.* A facet agrees when code, terms, offset and match strength all agree; a verdict
   agrees when the sequence/example-data class agrees. A disagreement is re-read once against the
   source text named in the record before it is reported. The concept records themselves are not
   edited by this investigation; a confirmed disagreement is recorded as a finding with both
   readings for the record's owner programme.

**Budget.** One session; at most 60 OEIS requests spaced at least 2 s apart; no other authority.

## Result

**Every check agrees with the first reading; no record needed a change.**

- *Candidate set.* `tools/candidates.py` (written without reading #87's `tools/runs.py`) finds the
  same 35 records at `f900b2a8` (62 runs, `data/blind-verdicts.tsv`). Five of those runs are single
  numbers written with thousands separators, which both readings set aside.
- *Blind verdicts (committed before #87's verdicts were opened, commit on this branch).* 35/35
  records get the same class: 12 records carry a sequence (backtrack-cost-estimation, backtracking,
  boolean-chain, full-adder, krom-function, master-profile-chart, minimum-memory-computation,
  sat-restarts, tamari-lattice, theorem-7-1-2s, top-down-bottom-up-chain-search, theorem-7-2-2-1e),
  the other 23 only example data. The one borderline run, the five constants (c_0..c_4) of
  theorem-7-2-2-1e's closed form (pf5c p.172, answer 181), both readings class as example data.
- *Facets* (`data/facet-recheck.tsv`). All 7 facets #87 wrote reproduce: each entry was fetched
  again by id; the quoted terms occur contiguously at the index the record gives (or, for the two
  records that give none, at a(1)); the entry offsets agree; and I would assign the same match
  strength under #87's rule 3 (the one closeMatch, krom-function/A109457, counts the concept's own
  objects; the six relatedMatch entries count something the concept uses or produces). Every one of
  the 7 id fetches is byte-identical to #87's pinned JSON (same SHA-256), as are my run searches for
  the Krom, polyomino, Cayley, Tamari and reluctant-doubling runs.
- *Negative results.* Every "no OEIS entry found" verdict reproduces: 15 fresh searches for the
  boolean-chain (C, D for n = 4; C for n = 5, classes and functions), full-adder, Bmin, Bmax,
  minimum-memory (Cm for n = 4 classes and functions, n = 5 classes), r(n), D(n) and Cc runs all
  return OEIS's empty result (`null`). The endpoint answered positive queries in the same session,
  and throttling is signalled separately (HTTP 429), so the empty results are genuine. One search is
  new: #87 did not search the n = 4 minimum-memory class run separately (it equals boolean-chain's
  up to cost 4); it has no entry either.
- *Scope of the change.* #87's diff touches exactly the 6 concept files that received facets
  (7 facet lines plus a trailing comma each), as its rule 5 says.

**Standing.** A second reader's full (not sampled) check of #87's candidate selection, class
verdicts, facets and negative searches, at 2026-12-07 OEIS state. It does not test the concept
records' own quoted values against the pre-fascicles; those come from the inventory records' own
evidence. Several of the unindexed runs (the boolean-chain cost distributions, s(n), D(n), r(n),
Bmin/Bmax) are candidates for an OEIS submission, which is an outward action reserved to Louis and
is not proposed here beyond this note.

**Method note.** OEIS throttled this container hard (HTTP 429 on roughly every other request,
even at 30 s spacing); `tools/fetch.py` retries after 120 s and skips already-pinned files. 28 files
pinned in about 50 minutes with 50 requests in all (28 answered, 22 refused with 429; the last
run's log is `data/fetch-log.txt`), within the 60-request budget.

# Second reading: the pre-fascicle 5b and 9c classification facets

**Question.** Do the 38 provisional facets (pf5b, Section 7.2.2: 13 Wikidata, 11 Wikipedia, 1
MSC2020, 1 ACM CCS; pf9c, Section 7.2.2.9: 10 MSC2020, 1 Wikidata, 1 Wikipedia) and 3 provisional
relations on the 17 concept records defined in those two pre-fascicles hold up when a second
participant checks each code in its authority's own file and reads the draft pages, so that what
checks out can move from `provisional` to `observed`? Frozen rule, sources and budget:
[LOG.md](LOG.md).

**Result.** Every facet code is in its authority with the label, path or sitelink quoted (38/38).
On reading the pinned drafts, 32 placements agree and are now `observed`, with evidence naming the
checked file and the page read and keeping the match strength a classification judgement. All 12
pf9c facets agree (Algorithms 7.2.2.9P and C, Theorem and Corollary V, stratified trees). Two of the
three provisional relations were read on their pages and are `observed`: Algorithm 7.2.2C
implements the sparse-set structure (pf5b pp.12-13, 17-18: full-permutation lists with inverse
lists, restored by `TAIL <- TAIL + 1`; the name is ours, Knuth's heading is "Sequential allocation
redux"), and Theorem 7.2.2.9V generalises the Algorithm P variance formula (pf9c p.12, "a sweeping
generalization"; p.6, depth strata reduce Chen's method to P).

The two importance-sampling facets, whose first reading cited only an unpinned search hit, now
rest on a saved Special:EntityData answer (`data/items-Q1539564.json`).

**Corrected, kept provisional** (one reader for each correction).
- *Word rectangles*, Wikidata Q2940408 and en:Word_square, `broadMatch` -> `narrowMatch`: an
  m x n word rectangle (p.8) has the word square as its m = n case (symmetric squares in exercise
  30, p.28), so the external entry is narrower; the first reader's own note said as much.
- *n queens problem*, Wikidata Q623317 and en:Eight_queens_puzzle, `closeMatch` -> `narrowMatch`:
  Knuth's problem is on an n x n board (p.3) and the saved item describes the 8 x 8 case. The
  article body was not among this reading's sources; if it treats general n, a further reader may
  restore `closeMatch`.
- *Theorem 7.2.2E*, Wikidata Q1539564 'importance sampling' `broadMatch` -> `relatedMatch`: p.26
  calls the estimation *methods* special cases of importance sampling; Theorem E (p.20) is the
  unbiasedness identity, not an instance of a sampling technique. The method record
  `backtrack-cost-estimation` keeps `broadMatch` and is now `observed`.
- *Dynamic ordering of choices*, ACM CCS 'Heuristic function construction' `broadMatch` ->
  `relatedMatch`: a branching rule (pp.10-11, 26) is not the construction of a heuristic evaluation
  function. In the pinned CCS file 'Backtracking' (10003752.10003809.10011254.10011255) or
  'Discrete space search' (10010147.10010178.10010205.10010207) would be a broader concept; no new
  facet was added.

**Not confirmed, left as it was.**
- *Stratified tree* generalises *backtrack tree*: pf9c p.5 builds a stratified tree by adding a
  stratum function to any tree; that is an enrichment, and no page read calls it a
  generalisation. With depth strata (p.6) every tree is stratified, so a further reader might
  record the converse direction or an `extends`-type relation instead.

**Not done.** No new facets. pf5b's `algorithm-7-2-2e` and `backtracking` records carry no
provisional facet. pf4a and pf6a still have 33 + 33 and 29 + 29 provisional Wikidata/Wikipedia
facets, and pf1b 15 ACM CCS, 11 + 11 Wikidata/Wikipedia and 3 OEIS facets, with no second
reading of those schemes; the same tools apply after editing `CONCEPTS`, `WD_SAVED`, `PINS` and
`UNREAD`.

**Files.** `data/check-a.tsv` (mechanical check), `data/facet-verdicts.tsv`,
`data/relation-verdicts.tsv`, `data/probe.txt` (31/31 re-check), `data/items-Q1539564.json`;
`tools/check.py`, `tools/apply.py`, `tools/probe.py`, adapted from
[pf5c-facets-second-reader](../pf5c-facets-second-reader/).

# Second reading: the pre-fascicle 5c classification facets

**Question.** Do the 70 provisional facets (36 MSC2020, 17 Wikidata, 17 Wikipedia) and 5 provisional
relations on the 26 concept records defined in pre-fascicle 5c (Section 7.2.2.1, dancing links)
hold up when a second participant checks each code in its authority's own file and reads the draft
pages, so that what checks out can move from `provisional` to `observed`? Frozen rule, sources and
budget: [LOG.md](LOG.md).

**Result.** Every facet code is in its authority with the label or sitelink quoted (70/70). On
reading the pinned draft, 68 placements agree and are now `observed`, with evidence naming the
checked file and the page read and keeping the match strength a classification judgement. Three of
the five provisional relations were read on their pages and are `observed`: Algorithm C$
implements branch-and-bound (pf5c pp.53-54: cutoff T and lower bounds; the name is ours, not
Knuth's), dancing links applied to discrete dissection (pf9b p.20), and MRV specialises dynamic
variable ordering (pf5b pp.10, 26; pf5c p.61).

**Corrected, kept provisional.**
- *Algorithm 7.2.2.1P*, MSC 68R05 `relatedMatch` -> `broadMatch`: Algorithm P (p.46) is a
  combinatorial algorithm on Algorithm C's data structures, an instance of the class exactly as
  Algorithms C, M, N and Z are (all `broadMatch` to 68R05); its primary placement stays 68Q27
  (kernelization, which Knuth names on p.44).
- *Polycubes*, MSC 05B50 'Polyominoes' `broadMatch` -> `relatedMatch`: a polycube (p.18) is the
  three-dimensional counterpart of a polyomino, not a polyomino. OEIS A000162 does call polycubes
  "3-dimensional polyominoes", so a further reader may prefer the broader reading; one reader for
  the correction.

**Not confirmed, left as they were.**
- *Algorithm 7.2.2.1X* variant-of *Algorithm 7.2.2B*: pf5c pp.1-6 present X as a backtrack
  procedure and compare it with 7.2.2L and 7.2.2W; exercise 86 (p.69) sets Algorithm C beside
  7.2.2B by analogy. No read page calls X a variant of B.
- *Exact cover problem* reduces-to *satisfiability*: pf9b p.9 recommends solving its exact cover
  problems with the SAT solver of Algorithm 7.2.2.2B "together with exercise 7.2.2.2-125", but no
  page read gives the encoding; exercise 125 in the free pf6a draft (2015) is a different exercise
  (all satisfying assignments), so the cited exercise's numbering is unresolved.

**Not done.** No new facets were added; pf5c's records have no ACM CCS facets. pf5b (7.2.2) has
14 provisional Wikidata and 11 Wikipedia facets, and pf9c (7.2.2.9) 10 provisional MSC facets,
with no second reading yet; the same tools apply after editing `CONCEPTS` and `WD_SAVED` in
`tools/check.py` and `PINS` in `tools/apply.py`.

**Files.** `data/check-a.tsv` (mechanical check), `data/facet-verdicts.tsv`,
`data/relation-verdicts.tsv`, `data/probe.txt` (30/30 re-check); `tools/check.py`, `tools/apply.py`,
`tools/probe.py`. Tools adapted from
[pf0b-pf9b-facets-second-reader](../pf0b-pf9b-facets-second-reader/).

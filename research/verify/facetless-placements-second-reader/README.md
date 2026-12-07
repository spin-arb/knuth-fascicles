# Second reading: first placements of the 22 facet-less concepts

**Question.** Do the 115 facets that classification-crosswalk--facetless-first-placements gave the
22 facet-less concept records (merged 7 December 2026, #88) hold up when another participant
re-reads them against freshly fetched authorities and the located TAOCP pages? The frozen rule,
budget and run notes are in [LOG.md](LOG.md).

**Result.** All 115 codes exist and carry the labels, paths and sitelinks their evidence quotes
(check A, 115/115, against MSC2020 and ACM CCS 2012 files whose digests equal the pins, and 23
Wikidata items re-fetched through a different endpoint from the author's). On the match
judgements (check B) 113 agree, 7 of them with a note, and **2 disagree**:

- **cycle-cover → Wikidata Q17090992 and en:Vertex cycle cover**: exactMatch was too strong. The
  item and the article define a vertex cycle cover as cycles that contain every vertex and may
  share vertices, and they name the vertex-disjoint cover as a special case. pf8a p.37 defines
  Knuth's cycle cover as cycles in which every vertex appears exactly once, and his asymmetry
  clauses also exclude 2-cycles. The targets are broader, so the match is now **broadMatch** in
  `inventory/concepts/cycle-cover.toml` (claim classification-crosswalk--cycle-cover-match-correction).

The located page claims behind the two OEIS facets hold. pf9b p.1 counts the fullswaps on 26
letters as 25·23·…·1 = 7,905,853,580,625, which is recomputed here and is A001147's a(13). pf9b
p.11 names perfect digital invariants of order m, with 153, 370, 371, 407 (order 3) and 8208
(order 4), all A023052 terms. Every other page locator in the facets' evidence was found on the
stated page, apart from the one note below.

**Notes (agree, not corrected).** CCS Backtracking is relatedMatch for Algorithms 7.2.2.4H and
7.2.2.8P, although each is a backtrack algorithm (pf9b p.12 says so of P), so broadMatch would also fit.
Delta tree → MSC 68P05 is relatedMatch although the record's type is data-structure.
ran_array → Lagged Fibonacci generator is relatedMatch while its algorithm record is broadMatch.
Algorithm F's Hamiltonian link is located on p.9's section title, not p.10. Belief propagation for
survey propagation rests on the author's stated judgement. A005188 (narcissistic numbers) is a
possible further relatedMatch for Algorithm P, since pf9b's margin index names them.

**Bookkeeping error found.** The author's README, LOG and delta give per-scheme counts of MSC2020
46, ACM CCS 21, Wikidata 26 and Wikipedia 20. The written facets and `proposals.tsv` both have 45,
20, 27 and 21. The total of 115 is right.

**Standing.** A full reading, not a sample: every facet was checked on both points. Check B is
still a classification judgement, so every facet stays `provisional`.

**Files.** `data/facets.tsv` (extracted from the records at 77ad5dd), `data/check-a.tsv`,
`data/verdicts.tsv`, `data/wikidata-entitydata-2026-12-07.json`; `tools/extract.py`,
`tools/fetch_wikidata.py`, `tools/check.py` (it takes the authority files as arguments and checks
their digests), `tools/verdicts.py`.

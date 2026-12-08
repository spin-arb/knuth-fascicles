# Second reading: the unheld pre-fascicle 0b and 9b classification facets

**Question.** Do the 37 provisional facets (MSC2020, ACM CCS, Wikidata, Wikipedia) on the 14
concept records located in pre-fascicles 0b (Section 7.1.1, Boolean basics) and 9b (Section 7.2.2.8,
a potpourri of puzzles) that no live hold owns hold up when a second participant checks each code in
its authority's own file and reads the draft pages, so that what checks out can move from
`provisional` to `observed`? Frozen rule, sources and budget: [LOG.md](LOG.md).

**Result.** Every facet code is in its authority with the label or sitelink quoted (37/37). On
reading the pinned drafts, 33 placements agree and are now `observed`, with evidence naming the
checked file and the page read and keeping the match strength a classification judgement. The 3
provisional relations of these records (Algorithm P implements backtracking, fullswap specialises
involution, union-find applied to the Enigma) were read on their pages and are `observed`.

**Corrected, kept provisional.**
- *Prime implicants*, Wikidata Q1291626 and en:Implicant `closeMatch` -> `broadMatch`: the item and
  article are implicants in general, broader than the prime implicant of pf0b p.8.
- *Algorithm 7.2.2.8P*, ACM CCS Backtracking `relatedMatch` -> `broadMatch`: pf9b pp.12-13 present
  it as a backtrack algorithm, so it is an instance of the concept.
- *Delta tree*, MSC 68P05 `relatedMatch` -> 05C05 `broadMatch`: a rooted tree whose paths
  characterise the valid Enigma rotor-offset sequences (pf9b p.5, Fig. 296), not a data structure.

**Not done.** The other 22 pf0b records (held by the pf0b content second reader, PR 117) and the
pf9b/pf9c records held by the 7.2.2 Wikidata/OEIS investigation (PR 116) still carry their
provisional facets; once those holds release, the same tools apply to them unchanged (edit
`CONCEPTS` and `WD_SAVED` in `tools/check.py`). pf9c (7.2.2.9) has no second reading yet. No new
facets were added; pf0b's records have no ACM CCS facets.

**Files.** `data/check-a.tsv` (mechanical check), `data/facet-verdicts.tsv`,
`data/relation-verdicts.tsv`, `data/probe.txt` (24/24 re-check); `tools/check.py`, `tools/apply.py`
(takes the MSC file to verify any corrected code), `tools/probe.py`. Tools adapted from
[pf0c-facets-second-reader](../pf0c-facets-second-reader/).

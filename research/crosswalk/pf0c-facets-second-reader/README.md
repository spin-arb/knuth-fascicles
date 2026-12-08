# Second reading: the pre-fascicle 0c classification facets

**Question.** Do the 44 provisional facets (MSC2020, Wikidata, Wikipedia) of the 14 concept records
defined in pre-fascicle 0c (Section 7.1.2, Boolean evaluation) hold up when a second participant
checks each code in its authority's own file and reads the draft pages, so that what checks out can
move from `provisional` to `observed`? Frozen rule, sources and budget: [LOG.md](LOG.md).

**Result.** Every facet code is in its authority with the label or sitelink quoted (44/44). On
reading pp.0-33 of the pinned draft, 41 placements agree and are now `observed`, with evidence
naming the checked file and the page read and saying that the match strength is still a
classification judgement.

**Corrected, kept provisional.**
- *Lower bounds on combinational complexity*, MSC 68Q17 `closeMatch` -> `broadMatch`. The record is
  lower bounds on Boolean chain cost (pp.26-29: Blum's 3n, Red'kin, Stockmeyer-Meyer, Razborov);
  68Q17 covers lower bounds in every model together with completeness and approximation hardness.
- *S-boxes whose coordinates all cost 7*, Wikidata Q748364 and en:S-box `narrowMatch` ->
  `broadMatch`. The record is a special class of 4x4-bit S-boxes (exercise 58, p.33); the
  substitution-box entry is the general notion, so it is broader. The first placement had the SKOS
  direction reversed relative to [inventory/README.md](../../../inventory/README.md).

**Not done.** No new facets and no fresh Wikidata call; none of the 14 records has an ACM CCS facet,
and CCS placements (Circuit complexity, Combinational circuits, Logic synthesis) are the obvious
next addition. The records' 21 relations were already observed and agree where the readings passed
their pages. Content statements (including the unreproduced 9656 of answer 58), unit records and
exercise tables were outside this claim.

**Files.** `data/check-a.tsv` (mechanical check), `data/facet-verdicts.tsv`, `data/probe.txt`
(25/25 re-check); `tools/check.py` (takes the two authority files as arguments and checks their
digests), `tools/apply.py` (writes the verdicts, re-parses and compares every field),
`tools/probe.py`. Tools adapted from [pf7a-facets-second-reader](../pf7a-facets-second-reader/).

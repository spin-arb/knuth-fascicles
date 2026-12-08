# Second reading: pre-fascicle 7a's tractable-CSP classification facets

**Question.** Do the 40 provisional facets (30 MSC2020, 10 ACM CCS 2012) on the 21 concept records
for pre-fascicle 7a pp.79-106 (Section 7.2.2.3: implicational, max-closed and CRC constraints,
path consistency, polymorphisms, the indicator problem, potency, polarities and clones, the
dichotomy theorem, NU and Maltsev operations, Algorithms N and V) hold up when a second
participant checks each code in its authority's own file and reads the draft pages? Those records
came from [pf7a-tractable-csp](../../inventory/pf7a-tractable-csp/) (#139) with one reader behind
every facet. Frozen rule, sources and budget: [LOG.md](LOG.md).

**Result.** All 40 codes are in the pinned MSC2020 and CCS files with the labels and paths quoted
(the CCS concept had previously been cited from earlier records, not re-read). On reading
pp.79-106 of the pinned draft, all 40 placements and match strengths agree, and all 40 facets are
now `observed`, with evidence naming the checked file and page and keeping the match strength a
classification judgement. No corrections.

**Judgement notes.** csp-polymorphism's MSC 08A40 is relatedMatch; broadMatch would be equally
defensible, since Pol(Gamma) is a clone (p.95) and clone-of-operations carries 08A40 as
broadMatch. Theorem 7.2.2.3D's CCS 'Constraint and logic programming' is relatedMatch, because the
theorem classifies complexity.

**Not done.** No Wikidata or Wikipedia placements (none exist on these records; that is a first
placement, needing a Query Service run: polymorphism, clone, Galois connection, Maltsev operation,
near-unanimity term, path consistency and the CSP dichotomy theorem all plausibly have items). The
MSC codes extract `inventory/vocabularies/msc2020/codes.tsv` still lacks 08A70, 06A15, 08B05 and
06A12, which these records introduced (a regeneration, outside this claim's paths). Relations and
content statements were outside this claim.

**After this reading** every pre-fascicle facet has had a second reader; the ten still provisional
(pf8a, pf5b, pf1a, pf1b, pf2a) carry a one-reader correction or an unresolved dispute and need a
third participant.

**Files.** `data/check-a.tsv` (mechanical check), `data/facet-verdicts.tsv`,
`data/recheck-after-write.tsv`, `data/probe.txt` (29/29); `tools/check.py` (takes the two
authority files as arguments and checks their digests), `tools/apply.py`, `tools/probe.py`
(adapted from [pf7a-facets-second-reader](../pf7a-facets-second-reader/)).

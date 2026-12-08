# Second reading: the pre-fascicle 12a and 14a classification facets

**Question.** Do the 37 provisional facets (MSC2020, ACM CCS 2012, Wikidata) and the 2 provisional
relations of the 19 concept records defined in pre-fascicles 12a (Sections 7.4-7.4.1.2, components
and traversal) and 14a (Sections 7.5-7.5.1, bipartite matching) hold up when a second participant
checks each code in its authority's own file and reads the draft pages, so that what checks out
can move from `provisional` to `observed`? Frozen rule, sources and budget: [LOG.md](LOG.md).

**Result.** 36 of the 37 facets check out in their authority files and agree on reading the cited
pages (pf12a pp.1-16 and p.34, pf14a pp.0-7); they are now `observed`, with evidence naming the
checked file and page and saying that the match strength is still a classification judgement. No
match strength needed correction. All 39 observed relations agree on their located pages.

**Corrected, kept provisional.** Algorithm 7.4.1.2T's ACM CCS facet carried `10010917`, the bare
form that Wikidata's P2179 uses. The CCS 2012 SKOS file identifies the concept as
`10002950.10003624.10003633.10010917` (Mathematics of computing → Discrete mathematics → Graph
theory → Graph algorithms), the dotted form every other CCS facet in the inventory uses. The code
is corrected; the broadMatch is agreed; the facet stays `provisional` until another reader checks
the correction. No other record carries a bare-leaf CCS code.

**Relations.** Theorem 7.4.1.2T `requires` Lemma 7.4.1.2S is now `observed`: the proof (answer 60,
p.34) opens "According to Lemma S". Strong component `generalises` connected component stays
provisional with the reason in the record: it follows from p.3 (an undirected graph as a digraph
with two opposite arcs) and p.6, but no page says it.

**Not done.** No new facets: Wikidata and ACM CCS placements for the lemmas, theorems and
corollaries, and CCS placements for the other algorithms, are the obvious next addition. Content
statements, unit records and exercise tables were outside this claim. Neither pre-fascicle has an
errata file.

**Files.** `data/check-a.tsv` (mechanical check), `data/facet-verdicts.tsv`,
`data/relation-verdicts.tsv`, `data/probe.txt` (37/37 facets, 24/24 page phrases); `tools/check.py`
and `tools/apply.py` (take the two authority files as arguments and check their digests),
`tools/probe.py`. Tools adapted from [pf7a-facets-second-reader](../pf7a-facets-second-reader/).

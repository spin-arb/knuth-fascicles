# Second reading: the pre-fascicle 0a classification facets

**Question.** Do the 28 provisional facets (26 MSC2020, 2 Wikidata) on the 19 concept records
defined in pre-fascicle 0a (Section 7, introduction to combinatorial searching: graph vocabulary,
Algorithms B and H, Theorem B, Lemma M, hypergraphs, Langford pairs, orthogonal latin squares, the
Stanford GraphBase) hold up when a second participant checks each code in its authority's own file
and reads the draft pages, so that what checks out can move from `provisional` to `observed`?
Frozen rule, sources and budget: [LOG.md](LOG.md).

**Result.** Every code is in its authority with the label quoted (28/28): 26 in the pinned
MSC2020 file, Q987652 in a saved Query Service answer, and Q3503249 in one fresh, saved
`Special:EntityData` answer that replaces an unpinned search hit. On reading pp.1-4, 9-23 and
26-35 of the pinned draft, all 28 placements and match strengths agree and are now `observed`,
with evidence naming the checked file and the page read and saying that the match strength is
still a classification judgement. No correction was needed. 18 records changed; majorization had
no provisional facet.

**Added.** langford-pairs gains a Wikipedia facet `en:Langford_pairing` (exactMatch) from the
pinned sitelink, `provisional` with one reader.

**Judgement notes.** Object concepts (graph, digraph, hypergraph) stay broadMatch under subject
classes, following inventory/vocabularies/msc2020/README.md, even for 05C65 'Hypergraphs'.
bipartite-graph sits under 05C15 because p.17 defines a bigraph as a 2-colourable graph; a
structural-characterisation class would be an alternative a third reader could add.

**Not done.** No ACM CCS facets for these records (none were present to check) and no new
Wikidata placements beyond Langford; graph, digraph, hypergraph, bipartite graph, graph colouring,
independent set, latin square and degree sequence all have well-known Wikidata items that a Query
Service run could pin. Relations, content statements, unit records and exercise tables were
outside this claim.

**Files.** `data/check-a.tsv` (mechanical check), `data/facet-verdicts.tsv`,
`data/items-Q3503249.json` (trimmed entity answer with the raw digest), `data/probe.txt` (30/30
re-check); `tools/check.py` (takes the MSC2020 file as an argument and checks its digest),
`tools/apply.py` (writes the verdicts, re-parses and compares every field), `tools/probe.py`.
Tools adapted from [pf7a-facets-second-reader](../pf7a-facets-second-reader/).

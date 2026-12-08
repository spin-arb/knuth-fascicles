# classification-crosswalk--pf0a-facets-second-reader: log

Append-only. Times UTC.

## 2026-12-08 01:40 frozen before reading

**Range.** The 19 concept records whose `defined_in` includes pre-fascicle 0a (Section 7,
introduction to combinatorial searching) at master `f95f7b82df`: algorithm-7b, algorithm-7h,
bipartite-graph, corollary-7h, directed-graph, graph-algebra, graph-coloring, graph,
graphical-degree-sequence, hamiltonian-cycle-problem, hypergraph, independent-set, langford-pairs,
lemma-7m, majorization, orthogonal-latin-squares, sgb-word-graph, stanford-graphbase, theorem-7b.
Their 28 `provisional` facets (26 MSC2020, 2 Wikidata), written on 2026-12-08 by
fascicle-inventory--pf0a-concepts (one reader) or earlier crosswalk runs; none had been read
against the pf0a draft by a second participant. Facets already `observed` and all relations,
content statements, unit records and exercise tables are outside this claim (the 19 records carry
no provisional relation).

**Sources.** `fasc0a.ps.gz` from its registry URL (digest must equal the registry pin 3fc8eac4…),
rendered with ghostscript and pdftotext as a reading aid, not committed; printed page n is
form-feed page n+9 of the rendered text (roman pages precede). The rendering drops the letters
"c" and "fi"/"fl" in ligatures, so scripted probes compare with those letters removed from both
sides. MSC2020 `MSC_2020.csv` (pin f7c88935…), freshly fetched and digest-checked. Wikidata: the
saved answers in the repository, plus at most two fresh `Special:EntityData` calls to pin an item
whose only evidence is an unpinned search hit, saved under `data/`.

**Rule.** (Same rule as research/crosswalk/pf7a-facets-second-reader, applied to this range.)
- A facet goes from `provisional` to `observed` only if (a) its code, label or sitelink is found by
  this reader in the pinned authority file or a saved authority answer, (b) a page of the draft
  that this reader cites says what the placement assumes about the concept, and (c) this reader
  agrees with the match strength after reading the page. The evidence string then names the
  checked file and page and keeps the words "match strength is a classification judgement".
- A disagreement corrects the match or code and leaves the facet `provisional`.
- New facets are written only from a verified code and are `provisional` (one reader).
- Nothing is guessed; what cannot be checked stays as it is and is listed.

**Budget.** This session, at most about two hours of reading; at most two fresh Wikidata calls.

## 2026-12-08 02:10 reading and verdicts

- Fetched `fasc0a.ps.gz` and `MSC_2020.csv`; both digests equal their pins (3fc8eac4…,
  f7c88935…). Rendered with ghostscript 10.02.1 (installed in the container) and pdftotext; 85
  form-feed pages, printed page n at form-feed n+9 as frozen.
- Correction to the frozen range: majorization carries no provisional facet, so 18 of the 19
  records are touched. The rule is unchanged.
- One fresh `Special:EntityData` call for Q3503249 (the Langford facet's only evidence was an
  unpinned search hit), saved trimmed with the raw response's digest as `data/items-Q3503249.json`:
  label 'Langford pairing', enwiki 'Langford pairing'. No second call.
- Check (a), `tools/check.py`: 28/28 codes found with the labels and sitelinks quoted
  (`data/check-a.tsv`); Q987652 in the saved Query Service answer of
  research/crosswalk/facetless-first-placements/data/.
- Checks (b) and (c), reading pp.1-4, 9-23, 26-35: every placement's basis is on the page cited in
  `data/facet-verdicts.tsv`, and this reader agrees with all 28 match strengths; no correction.
  Judgement notes: MSC classifies subjects, so object concepts (graph, hypergraph, digraph) stay
  broadMatch per inventory/vocabularies/msc2020/README.md even where the class name is the
  object's own name (05C65 'Hypergraphs'); bipartite-graph under 05C15 rests on p.17 defining a
  bigraph as a 2-partite (2-colourable) graph; graph-algebra under 05C76 is broadMatch because the
  record is Section 7's particular family with matrix counterparts, a subset of graph operations.
- `tools/apply.py` raised the 28 facets to `observed` with evidence naming the checked file and
  page and keeping the match strength a judgement; observed facets, relations and every other
  field re-parse unchanged.
- One new facet: langford-pairs gains Wikipedia `en:Langford_pairing` (exactMatch,
  `provisional`, one reader), from the pinned sitelink. Article body not read.

## 2026-12-08 02:20 re-check sample

After writing, `tools/probe.py` re-found 30 phrases on their stated pages of the rendered draft
(`data/probe.txt`, 30/30), covering every page cited by a promoted facet's basis. One first-draft
phrase on p.20 failed only because the rendering splits the matrix subscripts across lines; it was
replaced by a phrase from the same paragraph before the final run.
Validator: 0 problems, 10 accepted by the baseline.

# concepts-graph-traversal-matching

> Investigation research/inventory/concepts-graph-traversal-matching/ of the knuth-fascicles inventory: 6 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/research/inventory/concepts-graph-traversal-matching/

Investigation `research/inventory/concepts-graph-traversal-matching/`.

# concepts-graph-traversal-matching

- **Record**: [`research/inventory/concepts-graph-traversal-matching/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/concepts-graph-traversal-matching/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/concepts-graph-traversal-matching/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/LOG.md)
- **Data files**: 2

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Algorithm 7.4.1.2D (Depth-first search)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/concepts/algorithm-7-4-1-2d/), [Algorithm 7.4.1.2Q (Quick digraph search)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/concepts/algorithm-7-4-1-2q/), [Algorithm 7.4.1.2T (Strong components)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/concepts/algorithm-7-4-1-2t/), [Algorithm 7.5.1H (Maximum bipartite matching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/concepts/algorithm-7-5-1h/), [Augmenting paths](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/concepts/augmenting-path/), [Biconnected component (bicomponent)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/concepts/biconnected-component/), [Connected component (of a graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/concepts/connected-component/), [Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/concepts/depth-first-search/), [Digraph search (visiting every vertex and arc)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/concepts/graph-search/), [Marriage theorem (Hall)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/concepts/halls-marriage-theorem/), [Maximum bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/concepts/bipartite-matching/), [Strong component](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/concepts/strong-component/), [Union-find algorithms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/concepts/union-find/), [Weak component (Knuth's sense)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/concepts/weak-component/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/concepts-graph-traversal-matching/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Knuth's "weak component" (pf12a 7.4.1.2 p.11) is the transitive closure of "mutually reachable or mutually unreachable", totally ordered by reachability; the components of the underlying undirected graph, which MathWorld calls weakly connected components, he calls undirected components. English Wikipedia's "Weak component" (Q110612946) follows Knuth's sense. | [`inventory/concepts/weak-component.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/weak-component.toml); pf12a p.11 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/sources/#src-fasc12a-ps-gz)); mathworld WeaklyConnectedComponent read 2026-12-04 — Assumes: anyone mapping "weakly connected" from other sources to this record must check which sense they mean |
| [2](#finding-2) | observation | Pre-fascicle 14a uses the label Theorem 7.5.1H for two statements: the printed head on p.5 (a matching is within L/(L+1) of maximum when the length-(2L-1) SAP dag is exhausted) and, per the placeholder on p.6, the marriage theorem as cited by other sections. | [`inventory/concepts/theorem-7-5-1h.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-5-1h.toml); [`inventory/concepts/halls-marriage-theorem.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/halls-marriage-theorem.toml); pf14a pp.5-6 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/sources/#src-fasc14a-ps-gz)) — Assumes: the draft is "ridiculously preliminary"; a cross-reference to Theorem 7.5.1H elsewhere in TAOCP means the marriage theorem |
| [3](#finding-3) | oracle | All 17 MSC2020 codes used by any record in inventory/concepts/ (as of this investigation) exist in the authority's MSC_2020.csv; codes.tsv lists them with the file's labels and the concepts using each. | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv); [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md) (pin) — Assumes: verifies the codes' existence only; the match strengths remain judgements (provisional) |
| [4](#finding-4) | operation | When the Wikidata search API rate-limits (429), exact QIDs for concepts with an English Wikipedia article come from one Wikipedia API call (action=query&prop=pageprops&ppprop=wikibase_item&titles=A\|B\|...), and each item can then be read from Special:EntityData/<QID>.json with a few seconds' spacing. | [`research/inventory/concepts-graph-traversal-matching/tools/reverify_facets.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/tools/reverify_facets.py); data/wikidata-entities.json — Assumes: needs an article whose title is known; check the item's description against the concept before mapping |
| [5](#finding-5) | obstruction | ACM CCS 2012 cannot be verified from this environment: dl.acm.org/ccs answers 403. The only CCS code in these records (10010917 on algorithm-7-4-1-2t) comes from Wikidata P2179 and stays provisional. | LOG.md Attempt 2 — Assumes: a reachable copy of the CCS 2012 SKOS file published by ACM would lift this |
| [6](#finding-6) | conjecture | Lead outside this range: 14a exercise 11 (Tchoukaillon solitaire) prints the sequence 1, 2, 4, 6, 10, 12, 18, 22, 30, 34, 42, 48, 58, 60, 78, 82, 102, 108 (least number of stones that needs pit n); this looks like OEIS A002491, not yet checked against OEIS. | pf14a p.8 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/sources/#src-fasc14a-ps-gz)) — Assumes: a concept record for Tchoukaillon and its OEIS facet would need the exercise range and an OEIS check |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/build_concepts.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/tools/build_concepts.py)
- [`tools/reverify_facets.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/tools/reverify_facets.py)

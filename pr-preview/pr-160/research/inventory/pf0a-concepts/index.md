# pf0a-concepts

> Investigation research/inventory/pf0a-concepts/ of the knuth-fascicles inventory: 6 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/research/inventory/pf0a-concepts/

Investigation `research/inventory/pf0a-concepts/`.

# pf0a-concepts

- **Record**: [`research/inventory/pf0a-concepts/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/pf0a-concepts/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/pf0a-concepts/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/LOG.md)
- **Data files**: 3

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Algorithm 7B (Bipartiteness testing)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/algorithm-7b/), [Algorithm 7H (Graph generator for specified degrees)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/algorithm-7h/), [Directed graph (digraph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/directed-graph/), [Graph (simple undirected graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/graph/), [Graph algebra: complements, line graphs, sums, joins and products](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/graph-algebra/), [Graphical degree sequence](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/graphical-degree-sequence/), [Hypergraph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/hypergraph/), [Langford pairs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/langford-pairs/), [Orthogonal latin squares](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/orthogonal-latin-squares/), [SGB five-letter words and the graphs words(n,l,t,s)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/sgb-word-graph/), [Theorem 7B (a graph is bipartite iff it has no odd cycle)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/theorem-7b/).

Sections: pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/works/pf0a/7/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/pf0a-concepts/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Pre-fascicle 0a defines 16 concepts that had no record (graph, directed graph, orthogonal latin squares, SGB word graph, Stanford GraphBase, graph coloring, bipartite graph, Theorem 7B, Algorithm 7B, graph algebra, graphical degree sequence, Algorithm 7H, Lemma 7M, Corollary 7H, hypergraph, independent set); records written with located content, relations and MSC2020 facets | [`inventory/concepts/*.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/*.toml) (this investigation's declared paths); [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/sources/#src-fasc0a-ps-gz) pp.1-35 |
| [2](#finding-2) | observation | 30 of 30 printed values tested were recomputed exactly (Langford counts to n = 11, Paige-Tompkins transversals 808 and unique mate, Algorithm B vs Theorem B on all graphs n <= 6, Fig. 2 parameters, automorphism counts, walk-count matrices, line graph degrees, hypergraph (56) cycles, product adjacency rules) | [`research/inventory/pf0a-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/data/checks-run.txt) — Assumes: our transcription of square L from the text layer (its recomputed mate equals the printed (7), a strong cross-check) |
| [3](#finding-3) | observation | Algorithm H as printed (steps H1-H4, p.30) succeeds exactly on the graphical sequences (Erdos-Gallai) for all 33,089 nonincreasing sequences with n <= 9 and reproduces the printed edges for 55544322 | [`research/inventory/pf0a-concepts/data/alg-h-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/data/alg-h-run.txt) — Assumes: reading of the H1-H4 subscripts from the p.30 render; a guard for t = 0 that creates no edge |
| [4](#finding-4) | observation | The draft's giant-component order 1198 for words(2000,0,0,0) (p.16) is a misprint for 1186; Knuth's erratum all4a-pre.ps.gz:31 (v4a p.16 l.29) makes the same correction, independently confirmed from sgb-words.txt | [`research/inventory/pf0a-concepts/data/words-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/data/words-run.txt); [`inventory/errata/all4a-pre.ps.gz/pv-280.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/all4a-pre.ps.gz/pv-280.tsv) row 28 — Assumes: sgb-words.txt (sha256 52a04f4f...) is the word list the text describes (5757 words, first which, last pupal, ranks 1000-5000 as printed) |
| [5](#finding-5) | observation | That erratum's annotation calls the corrected numbers "word-pair counts"; they are giant-component orders of words(n,0,0,0) (pf0a p.16) | [`inventory/errata/all4a-pre.ps.gz/pv-280.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/all4a-pre.ps.gz/pv-280.tsv) row 28; [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/sources/#src-fasc0a-ps-gz) p.16 |
| [6](#finding-6) | handoff | exact-cover-problem should gain defined_in pf0a:7 with the hypergraph-incidence-matrix definition (p.35: a set of rows of the incidence matrix summing to the all-ones vector; Langford pairs and transversal combining as instances, pp.2, 7); not written because classification-crosswalk--pf5c-facets-second-reader held the file | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/sources/#src-fasc0a-ps-gz) pp.2, 7, 35 |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/alg_h.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/tools/alg_h.py)
- [`tools/checks.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/tools/checks.py)
- [`tools/words.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/tools/words.py)

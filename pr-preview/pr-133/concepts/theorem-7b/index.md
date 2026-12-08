# Theorem 7B (a graph is bipartite iff it has no odd cycle)

> A graph is bipartite exactly when it contains no cycle of odd length (Konig 1916). The constructive half colours vertices greedily from arbitrary seeds, giving each newly reached neighbour the opposite colour; Algorithm 7B turns this proof into a procedure.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/concepts/theorem-7b/

Concept `theorem-7b`, type theorem.

# Theorem 7B (a graph is bipartite iff it has no odd cycle)

A graph is bipartite exactly when it contains no cycle of odd length (Konig 1916). The constructive half colours vertices greedily from arbitrary seeds, giving each newly reached neighbour the opposite colour; Algorithm 7B turns this proof into a procedure.

- **Record**: `theorem-7b` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7b.toml))
- **Type**: theorem
- **Aliases**: Theorem B (Section 7), Konig's bipartite criterion

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf0a/7/), p. 17 (draft pagination); observed): G is bipartite if and only if G has no cycle of odd length.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/sources/#src-fasc0a-ps-gz) p.17
- **proof** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf0a/7/), p. 17 (draft pagination); observed): Necessity: subgraphs of k-partite graphs are k-partite and C_n is bipartite only for even n. Sufficiency: repeatedly colour an uncoloured vertex 0 when no coloured vertex has an uncoloured neighbour, otherwise give such a neighbour the colour opposite to its coloured neighbour; exercise 48 shows the result is valid when no odd cycle exists.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/sources/#src-fasc0a-ps-gz) p.17

### Cost and measurements

- **data** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf0a/7/), p. 17 (draft pagination); observed): Checked: Algorithm 7B as printed succeeds exactly on the graphs without odd cycles among all 33,867 labelled graphs of order at most 6, and every colouring it returns is proper.
  Evidence: [`research/inventory/pf0a-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/data/checks-run.txt)

## Where it is treated

| How | Section |
|---|---|
| defined | `pf0a:7:thm-B` (no unit record yet) |
| occurs | `pf0a:7:alg-B` (no unit record yet) |
| occurs | `pf0a:7:ex-48` (no unit record yet) |
| defines (unit record) | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf0a/7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → proves | [Bipartite graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/concepts/bipartite-graph/) | (observed) | pf0a:7 p.17 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/sources/#src-fasc0a-ps-gz)) |
| → attributed-to | `person:denes-konig` (no concept record yet) | (observed) | pf0a:7 p.17 cites D. Konig, Math. Annalen 77 (1916) ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/sources/#src-fasc0a-ps-gz)) |
| ← implemented by | [Algorithm 7B (Bipartiteness testing)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/concepts/algorithm-7b/) | (observed) | pf0a:7 p.22: converts the proof of Theorem B into a procedure ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/sources/#src-fasc0a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf0a-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/research/inventory/pf0a-concepts/) | `research/inventory/pf0a-concepts/` | 5 observation, 1 handoff | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/classifications/msc2020/) | [`05C15`](https://zbmath.org/classification/?q=cc%3A05C15) | broader external class | (provisional) | MSC2020 'Coloring of graphs and hypergraphs'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/classifications/msc2020/) | [`05C38`](https://zbmath.org/classification/?q=cc%3A05C38) Paths and cycles | related | (provisional) | MSC2020 'Paths and cycles'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

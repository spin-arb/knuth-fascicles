# Lemma 7.4.1.2S (structure of the unsettled vertices)

> During a depth-first search for strong components, list the vertices that are seen but not yet settled in preorder. In the digraph of arcs seen so far among them, each strong component is a consecutive interval of the list whose leftmost element (its leader) is still active; consecutive components a

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/lemma-7-4-1-2s/

Concept `lemma-7-4-1-2s`, type theorem.

# Lemma 7.4.1.2S (structure of the unsettled vertices)

During a depth-first search for strong components, list the vertices that are seen but not yet settled in preorder. In the digraph of arcs seen so far among them, each strong component is a consecutive interval of the list whose leftmost element (its leader) is still active; consecutive components are joined by exactly one tree arc, from the rightmost active vertex of one to the leader of the next, so the components form a path; every other arc stays inside a component. The invariant is maintained by the four events of the search (finish a vertex, ignore an arc, merge a suffix of components, discover a vertex). Based largely on Dijkstra's ideas in A Discipline of Programming (1976), Chapter 25.

- **Record**: `lemma-7-4-1-2s` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lemma-7-4-1-2s.toml))
- **Type**: theorem

## Where it is treated

| How | Section |
|---|---|
| defined | `pf12a:7.4.1.2:lemma-S` (no unit record yet) |
| defines (unit record) | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf12a/7.4.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.4.1.2T (Strong components)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/algorithm-7-4-1-2t/) | (observed) | pf12a:7.4.1.2 p.8 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc12a-ps-gz))-9: the structure that 'almost gives' the efficient algorithm |
| → requires | [Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/depth-first-search/) | (observed) | pf12a:7.4.1.2 p.8 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc12a-ps-gz)) |
| → requires | [Strong component](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/strong-component/) | (observed) | pf12a:7.4.1.2 p.8 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc12a-ps-gz)) |
| → attributed-to | `person:edsger-w-dijkstra` (no concept record yet) | (observed) | pf12a:7.4.1.2 p.16 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc12a-ps-gz)): Lemma S based largely on Dijkstra (1976), Chapter 25 |
| ← required by | [Corollary 7.4.1.2S (strong components as forest pieces)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/corollary-7-4-1-2s/) | (observed) | pf12a:7.4.1.2 p.9 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc12a-ps-gz)): stated directly after the proof of Lemma S, as its corollary |
| ← required by | [Theorem 7.4.1.2T (LOW = PRE identifies a sink-component leader)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/theorem-7-4-1-2t/) | (provisional) | pf12a:7.4.1.2 p.9 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc12a-ps-gz)): LOW is introduced as the ingredient missing from Lemma S's structure; the dependency is our reading |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/msc2020/) | [`05C40`](https://zbmath.org/classification/?q=cc%3A05C40) Connectivity | broader external class | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv) (from MSC_2020.csv, sha256 f7c88935...d3c78c, retrieved 2026-12-04): code and label verified there; the match strength is our judgement; 05C40 Connectivity |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

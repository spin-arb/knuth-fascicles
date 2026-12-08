# Lemma 7.4.1.2S (structure of the unsettled vertices)

> During a depth-first search for strong components, list the vertices that are seen but not yet settled in preorder. In the digraph of arcs seen so far among them, each strong component is a consecutive interval of the list whose leftmost element (its leader) is still active; consecutive components a

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/lemma-7-4-1-2s/

Concept `lemma-7-4-1-2s`, type theorem.

# Lemma 7.4.1.2S (structure of the unsettled vertices)

During a depth-first search for strong components, list the vertices that are seen but not yet settled in preorder. In the digraph of arcs seen so far among them, each strong component is a consecutive interval of the list whose leftmost element (its leader) is still active; consecutive components are joined by exactly one tree arc, from the rightmost active vertex of one to the leader of the next, so the components form a path; every other arc stays inside a component. The invariant is maintained by the four events of the search (finish a vertex, ignore an arc, merge a suffix of components, discover a vertex). Based largely on Dijkstra's ideas in A Discipline of Programming (1976), Chapter 25.

- **Record**: `lemma-7-4-1-2s` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lemma-7-4-1-2s.toml))
- **Type**: theorem

## Where it is treated

| How | Section |
|---|---|
| defined | `pf12a:7.4.1.2:lemma-S` (no unit record yet) |
| defines (unit record) | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf12a/7.4.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.4.1.2T (Strong components)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/algorithm-7-4-1-2t/) | (observed) | pf12a:7.4.1.2 p.8 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc12a-ps-gz))-9: the structure that 'almost gives' the efficient algorithm |
| → requires | [Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/depth-first-search/) | (observed) | pf12a:7.4.1.2 p.8 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc12a-ps-gz)) |
| → requires | [Strong component](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/strong-component/) | (observed) | pf12a:7.4.1.2 p.8 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc12a-ps-gz)) |
| → attributed-to | `person:edsger-w-dijkstra` (no concept record yet) | (observed) | pf12a:7.4.1.2 p.16 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc12a-ps-gz)): Lemma S based largely on Dijkstra (1976), Chapter 25 |
| ← required by | [Corollary 7.4.1.2S (strong components as forest pieces)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/corollary-7-4-1-2s/) | (observed) | pf12a:7.4.1.2 p.9 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc12a-ps-gz)): stated directly after the proof of Lemma S, as its corollary |
| ← required by | [Theorem 7.4.1.2T (LOW = PRE identifies a sink-component leader)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/theorem-7-4-1-2t/) | (observed) | pf12a:7.4.1.2 p.9 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc12a-ps-gz)): LOW is introduced as the ingredient missing from Lemma S's structure; the dependency is our reading; second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader), read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.9, p.34 (answer 60): the proof of Theorem T (answer 60) begins 'According to Lemma S' and rests on it; p.9 introduces LOW as the ingredient missing from Lemma S's structure |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/classifications/msc2020/) | [`05C40`](https://zbmath.org/classification/?q=cc%3A05C40) Connectivity | broader external class | (observed) | code and label 'Connectivity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.8: structure of the strong components of the seen-but-unsettled subgraph; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |

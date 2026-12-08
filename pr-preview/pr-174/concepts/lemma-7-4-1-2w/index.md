# Lemma 7.4.1.2W (weak connectivity by cuts)

> A nonempty digraph is weakly connected exactly when its vertices cannot be split into two nonempty parts L and R such that every vertex of R is reachable from every vertex of L while no vertex of L is reachable from any vertex of R. (The second condition alone characterizes ordinary connectedness of

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/lemma-7-4-1-2w/

Concept `lemma-7-4-1-2w`, type theorem.

# Lemma 7.4.1.2W (weak connectivity by cuts)

A nonempty digraph is weakly connected exactly when its vertices cannot be split into two nonempty parts L and R such that every vertex of R is reachable from every vertex of L while no vertex of L is reachable from any vertex of R. (The second condition alone characterizes ordinary connectedness of undirected graphs.) Consequence noted in the text: a weak component with more than one vertex has at least two sources and two sinks. Proved in exercise 84, among alternative definitions in exercises 80-85.

- **Record**: `lemma-7-4-1-2w` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lemma-7-4-1-2w.toml))
- **Type**: theorem

## Where it is treated

| How | Section |
|---|---|
| defined | `pf12a:7.4.1.2:lemma-W` (no unit record yet) |
| defines (unit record) | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf12a/7.4.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Weak component (Knuth's sense)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/weak-component/) | (observed) | pf12a:7.4.1.2 p.12 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc12a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/msc2020/) | [`05C40`](https://zbmath.org/classification/?q=cc%3A05C40) Connectivity | broader external class | (observed) | code and label 'Connectivity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.12: a characterisation of weak connectedness by cuts; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |

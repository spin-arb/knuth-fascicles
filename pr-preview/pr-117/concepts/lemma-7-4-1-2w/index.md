# Lemma 7.4.1.2W (weak connectivity by cuts)

> A nonempty digraph is weakly connected exactly when its vertices cannot be split into two nonempty parts L and R such that every vertex of R is reachable from every vertex of L while no vertex of L is reachable from any vertex of R. (The second condition alone characterizes ordinary connectedness of

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/concepts/lemma-7-4-1-2w/

Concept `lemma-7-4-1-2w`, type theorem.

# Lemma 7.4.1.2W (weak connectivity by cuts)

A nonempty digraph is weakly connected exactly when its vertices cannot be split into two nonempty parts L and R such that every vertex of R is reachable from every vertex of L while no vertex of L is reachable from any vertex of R. (The second condition alone characterizes ordinary connectedness of undirected graphs.) Consequence noted in the text: a weak component with more than one vertex has at least two sources and two sinks. Proved in exercise 84, among alternative definitions in exercises 80-85.

- **Record**: `lemma-7-4-1-2w` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lemma-7-4-1-2w.toml))
- **Type**: theorem

## Where it is treated

| How | Section |
|---|---|
| defined | `pf12a:7.4.1.2:lemma-W` (no unit record yet) |
| defines (unit record) | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf12a/7.4.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Weak component (Knuth's sense)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/concepts/weak-component/) | (observed) | pf12a:7.4.1.2 p.12 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc12a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/classifications/msc2020/) | [`05C40`](https://zbmath.org/classification/?q=cc%3A05C40) Connectivity | broader external class | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv) (from MSC_2020.csv, sha256 f7c88935...d3c78c, retrieved 2026-12-04): code and label verified there; the match strength is our judgement; 05C40 Connectivity |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

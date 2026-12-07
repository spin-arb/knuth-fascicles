# Corollary 7.4.1.2S (strong components as forest pieces)

> Let v_j be the preorder-first vertex of the j-th strong component, numbering the components so that POST(v_1) < ... < POST(v_s). Then component C_j consists of the descendants of v_j in the depth-first forest that are not descendants of v_1, ..., v_(j-1). Equivalently, deleting the forest arcs that 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/corollary-7-4-1-2s/

Concept `corollary-7-4-1-2s`, type theorem.

# Corollary 7.4.1.2S (strong components as forest pieces)

Let v_j be the preorder-first vertex of the j-th strong component, numbering the components so that POST(v_1) < ... < POST(v_s). Then component C_j consists of the descendants of v_j in the depth-first forest that are not descendants of v_1, ..., v_(j-1). Equivalently, deleting the forest arcs that enter v_1, ..., v_s cuts the forest into pieces that are exactly the strong components.

- **Record**: `corollary-7-4-1-2s` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/corollary-7-4-1-2s.toml))
- **Type**: theorem

## Where it is treated

| How | Section |
|---|---|
| defined | `pf12a:7.4.1.2:cor-S` (no unit record yet) |
| defines (unit record) | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf12a/7.4.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Lemma 7.4.1.2S (structure of the unsettled vertices)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/lemma-7-4-1-2s/) | (observed) | pf12a:7.4.1.2 p.9 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc12a-ps-gz)): stated directly after the proof of Lemma S, as its corollary |
| → requires | [Strong component](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/strong-component/) | (observed) | pf12a:7.4.1.2 p.9 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc12a-ps-gz)) |
| → requires | [Connected component (of a graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/connected-component/) | (observed) | pf12a:7.4.1.2 p.9 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc12a-ps-gz)): the parenthetical restatement in terms of connected components |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/msc2020/) | [`05C40`](https://zbmath.org/classification/?q=cc%3A05C40) Connectivity | broader external class | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv) (from MSC_2020.csv, sha256 f7c88935...d3c78c, retrieved 2026-12-04): code and label verified there; the match strength is our judgement; 05C40 Connectivity |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

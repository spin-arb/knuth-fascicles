# Sideways heap

> Harel's implicit binary tree on the positive integers, with node j at height rho j and inorder equal to numeric order; parents, children, ancestors and nearest common ancestors come from a few bitwise operations.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/sideways-heap/

Concept `sideways-heap`, type data-structure.

# Sideways heap

Harel's implicit binary tree on the positive integers, with node j at height rho j and inorder equal to numeric order; parents, children, ancestors and nearest common ancestors come from a few bitwise operations.

- **Record**: `sideways-heap` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/sideways-heap.toml))
- **Type**: data-structure
- **Aliases**: Harel's sideways heap, implicit inorder tree

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/ruler-function/) | (observed) | pf1a p.32-33 eqs. (134)-(137) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |
| → requires | [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/binary-logarithm-function/) | (observed) | pf1a p.33 eq. (138) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |
| → applied-to | [Nearest common ancestor problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/nearest-common-ancestor-problem/) | (observed) | pf1a p.33 eq. (138) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/algorithm-7-1-3v/) | (observed) | pf1a p.33-35 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Navigation pile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/navigation-pile/) | (observed) | pf1a p.35 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) | broader external class | (provisional) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) | related | (provisional) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/acm-ccs-2012/) | `10003752.10003809.10010031` | related | (provisional) | concept 'Theory of computation → Design and analysis of algorithms → Data structures design and analysis' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

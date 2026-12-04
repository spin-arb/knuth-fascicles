# Permutation network P(2n) (Duguid-Le Corre / Benes)

> The recursive Duguid-Le Corre/Benes network of crossbars that realises every permutation of 2n lines, routed by following the even cycles that pair inputs with outputs.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/concepts/permutation-network/

Concept `permutation-network`, type data-structure.

# Permutation network P(2n) (Duguid-Le Corre / Benes)

The recursive Duguid-Le Corre/Benes network of crossbars that realises every permutation of 2n lines, routed by following the even cycles that pair inputs with outputs.

- **Record**: `permutation-network` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/permutation-network.toml))
- **Type**: data-structure
- **Aliases**: Benes network, rearrangeable network, P(2n)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/works/pf1a/7.1.3/), p. 14 (draft pagination); observed): A network of 2-element crossbars (each passes or exchanges its two lines) that can realise every permutation of its inputs: P(2n) is a first column of n crossbars, two copies of P(n) fed by the upper and lower outputs, and a last column of n crossbars (pf1a p.14, Fig. 12 for n = 4). Discovered independently by A. M. Duguid and J. Le Corre in 1959 after D. Slepian; see Benes 1965, Sec. 3.3 (p.13).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/sources/#src-fasc1a-ps-gz) p.14, p.13

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/works/pf1a/7.1.3/), p. 14 (draft pagination); observed): Routing (pp.14-15): build the multigraph whose vertices are input pairs {ab, cd, ...} and output pairs {AB, CD, ...}, with an edge when an input pair and an output pair share an element; every vertex has degree 2 and edges alternate lower/upper case, so it is a union of disjoint even cycles (double bonds allowed). Choosing one crossbar setting on a cycle forces the rest; k cycles give 2^k settings of the outer columns; recurse into the inner P(n). Worked example: route (0..7) to (3,2,4,1,6,0,5,7), forced chains (73)-(74), cycles (75).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/sources/#src-fasc1a-ps-gz) p.14-15
- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/works/pf1a/7.1.3/), p. 13 (draft pagination); observed): For N = 2^d lines: 2d-1 columns, the source of the 2d-1 delta-swaps of (71); settings storable in about N lg N - N/2 bits (answer 62).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/sources/#src-fasc1a-ps-gz) p.13

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/concepts/bit-permutation-by-delta-swaps/) | (observed) | pf1a p.13-15 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/concepts/bit-permutation-by-delta-swaps/) | (observed) | pf1a p.13-15 Fig. 12 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/classifications/acm-ccs-2012/) | `10010520.10010521.10010528.10010530` | related | (provisional) | concept 'Computer systems organization → Architectures → Parallel architectures → Interconnection architectures' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/classifications/msc2020/) | [`68M07`](https://zbmath.org/classification/?q=cc%3A68M07) | related | (provisional) | code and label 'Mathematical problems of computer architecture' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) | related | (provisional) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

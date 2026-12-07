# Algorithm 7.2.1.1L (Loopless Gray binary generation)

> Visits the Gray binary code with a bounded number of operations per tuple, replacing Algorithm G's parity bit by focus pointers (after Bitner, Ehrlich and Reingold). Heading at pf2a p.10 = v4f2 p.10.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/algorithm-7-2-1-1l/

Concept `algorithm-7-2-1-1l`, type algorithm.

# Algorithm 7.2.1.1L (Loopless Gray binary generation)

Visits the Gray binary code with a bounded number of operations per tuple, replacing Algorithm G's parity bit by focus pointers (after Bitner, Ehrlich and Reingold). Heading at pf2a p.10 = v4f2 p.10.

- **Record**: `algorithm-7-2-1-1l` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-1l.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.1:alg-L` (no unit record yet) |
| defined | `pf2a:7.2.1.1:alg-L` (no unit record yet) |
| defined | `v4a:7.2.1.1` (no unit record yet); same section number recorded in [pf2a §7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/works/pf2a/7.2.1.1/), [v4f2 §7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/works/v4f2/7.2.1.1/) |
| defines (unit record) | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/works/pf2a/7.2.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → variant-of | [Algorithm 7.2.1.1G (Gray binary generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/algorithm-7-2-1-1g/) | (observed) | pf2a p.10 = v4f2 p.10 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): same Gray order, focus pointers instead of a parity bit |
| → implements | [Focus pointers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/focus-pointers/) | (observed) | pf2a p.10 = v4f2 p.10 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |
| → implements | [Loopless generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/loopless-generation/) | (observed) | pf2a p.9 = v4f2 p.9 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) (Bitner, Ehrlich and Reingold) and p.10 |
| ← generalised by | [Algorithm 7.2.1.1H (Loopless reflected mixed-radix Gray generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/algorithm-7-2-1-1h/) | (provisional) | pf2a p.20 = v4f2 p.20 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): the case m_j = 2 is Gray binary |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [prefascicles-2a-2b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/research/inventory/prefascicles-2a-2b/) | `research/inventory/prefascicles-2a-2b/` | 4 observation, 1 operation, 1 conjecture | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

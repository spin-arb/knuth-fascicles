# Gray cycle (binary)

> A cyclic listing of all 2^n binary n-tuples in which cyclically consecutive elements differ in one bit, i.e. an oriented Hamiltonian cycle of the n-cube, described by its delta sequence; d(n) counts the delta sequences (d(4) = 2688), and its growth is the subject of exercises 44-48 as replaced by er

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/concepts/gray-cycle/

Concept `gray-cycle`, type mathematical-object.

# Gray cycle (binary)

A cyclic listing of all 2^n binary n-tuples in which cyclically consecutive elements differ in one bit, i.e. an oriented Hamiltonian cycle of the n-cube, described by its delta sequence; d(n) counts the delta sequences (d(4) = 2688), and its growth is the subject of exercises 44-48 as replaced by err4f2.textxt:38.

- **Record**: `gray-cycle` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/gray-cycle.toml))
- **Type**: mathematical-object
- **Aliases**: cyclic Gray code, Hamiltonian cycle of the n-cube

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.1` (no unit record yet); same section number recorded in [pf2a §7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/works/pf2a/7.2.1.1/) |
| defined | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/works/pf2a/7.2.1.1/) |
| defined | `v4a:7.2.1.1` (no unit record yet); same section number recorded in [pf2a §7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/works/pf2a/7.2.1.1/) |
| occurs | `v4f2:7.2.1.1:ex-44` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ex-55` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ans-44` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← specialised by | [Balanced Gray cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/concepts/balanced-gray-code/) | (observed) | pf2a p.14 = v4f2 p.14 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): Tootill's cycle and Theorem D |
| ← required by | [Balanced Gray cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/concepts/balanced-gray-code/) | (observed) | pf2a p.14 = v4f2 p.14 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |
| ← specialised by | [Gray binary code](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/concepts/gray-binary-code/) | (observed) | pf2a p.12 = v4f2 p.12 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): Gray cycles defined in general after Gamma_n |
| ← generalised by | [Gray path (binary)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/concepts/gray-path/) | (observed) | pf2a p.15 = v4f2 p.15 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): a Gray cycle is a Hamiltonian cycle, a Gray code only a Hamiltonian path |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/classifications/oeis/) | [`A003042`](https://oeis.org/A003042) | related | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row A003042; counts directed n-cube Hamiltonian cycles; the entry cites TAOCP 7.2.1.1 and its a(4) = 2688 equals d(4) in pf2a p.13 = v4f2 p.13 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/classifications/oeis/) | [`A066037`](https://oeis.org/A066037) | related | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row A066037; undirected count, half of A003042 |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/classifications/wikipedia/) | [`en:Hypercube_graph`](https://en.wikipedia.org/wiki/Hypercube_graph) | related | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (Wikidata Q958394); Gray cycles are its Hamiltonian cycles |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) | broader external class | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 05C45 'Eulerian and Hamiltonian graphs'; the match is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

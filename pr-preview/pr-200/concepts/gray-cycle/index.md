# Gray cycle (binary)

> A cyclic listing of all 2^n binary n-tuples in which cyclically consecutive elements differ in one bit, i.e. an oriented Hamiltonian cycle of the n-cube, described by its delta sequence; d(n) counts the delta sequences (d(4) = 2688), and its growth is the subject of exercises 44-48 as replaced by er

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/gray-cycle/

Concept `gray-cycle`, type mathematical-object.

# Gray cycle (binary)

A cyclic listing of all 2^n binary n-tuples in which cyclically consecutive elements differ in one bit, i.e. an oriented Hamiltonian cycle of the n-cube, described by its delta sequence; d(n) counts the delta sequences (d(4) = 2688), and its growth is the subject of exercises 44-48 as replaced by err4f2.textxt:38.

- **Record**: `gray-cycle` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/gray-cycle.toml))
- **Type**: mathematical-object
- **Aliases**: cyclic Gray code, Hamiltonian cycle of the n-cube

## Where it is treated

| How | Section |
|---|---|
| defined | v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f2/7.2.1.1/) |
| defined | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf2a/7.2.1.1/) |
| defined | v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4a/7.2.1.1/) |
| occurs | `v4f2:7.2.1.1:ex-44` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ex-55` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ans-44` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← specialised by | [Balanced Gray cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/balanced-gray-code/) | (observed) | pf2a p.14 = v4f2 p.14 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): Tootill's cycle and Theorem D |
| ← required by | [Balanced Gray cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/balanced-gray-code/) | (observed) | pf2a p.14 = v4f2 p.14 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |
| ← specialised by | [Gray binary code](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/gray-binary-code/) | (observed) | pf2a p.12 = v4f2 p.12 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): Gray cycles defined in general after Gamma_n |
| ← generalised by | [Gray path (binary)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/gray-path/) | (observed) | pf2a p.15 = v4f2 p.15 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): a Gray cycle is a Hamiltonian cycle, a Gray code only a Hamiltonian path |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f2.textxt:90`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/errata/#err4f2-textxt-90) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f2/) | p. 84, replacement for answers 44--48 | new-text | Answers 44-48 replaced to match the new exercises: matchings from Gray cycles, the Feder-Subi construction and its count, Information Processing Letters 109 (2009), and the bounds n/(4e) <~ d(n)^{1/2^n} <~ n/e. | (observed) |
| [`err4f2.textxt:92`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/errata/#err4f2-textxt-92) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f2/) | p. 85, new answer | new-text | New answer 55: any perfect matching of K_{2^n} extends by a matching of the n-cube to a Hamiltonian cycle, in O(2^n) steps (Fink 2007). | (observed) |
| [`err4f2.textxt:93`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/errata/#err4f2-textxt-93) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f2/) | p. 86, last line of answer 59 | math | Answer 59 (nonlocal Gray cycles): the four-element window is v_k..v_{k+3}, not v_{k-1}..v_{k+2}. | (observed) |
| [`err4f2.textxt:21`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/errata/#err4f2-textxt-21) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f2/) | p. 13, line $-7$ | cross-ref | Reference to the exercise on the unknown exact number of Gray cycles changes from 45 to 47, following the renumbering by entry 38. | (observed) |
| [`err4f2.textxt:38`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/errata/#err4f2-textxt-38) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f2/) | p. 33, replacement for exercises 44--48 | new-exercise | Exercises 44-48 replaced: d(n) bounded by matchings of the n-cube; the Feder-Subi (2009) construction of many Gray cycles in the (4r+2)-cube; its extension to (kr+2)-cubes; asymptotics of d(n)^{1/2^n}, the last as a research problem rated HM48. | (observed) |
| [`err4f2.textxt:40`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/errata/#err4f2-textxt-40) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f2/) | p. 33, new rating for exercise 55 | exercise | Exercise 55 (Ruskey and Savage's question on extending matchings of the n-cube to Gray cycles) is re-rated from 47 to 35; new answer 55 (entry 92) cites Fink (2007). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [prefascicles-2a-2b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/prefascicles-2a-2b/) | `research/inventory/prefascicles-2a-2b/` | 4 observation, 1 operation, 1 conjecture | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/oeis/) | [`A003042`](https://oeis.org/A003042) | related | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row A003042; counts directed n-cube Hamiltonian cycles; the entry cites TAOCP 7.2.1.1 and its a(4) = 2688 equals d(4) in pf2a p.13 = v4f2 p.13 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/oeis/) | [`A066037`](https://oeis.org/A066037) | related | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row A066037; undirected count, half of A003042; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (OEIS entry JSON fetched 2026-12-08, digest in [`research/crosswalk/printed-facets-second-reader/data/pins.sha256`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/pins.sha256)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | [`en:Hypercube_graph`](https://en.wikipedia.org/wiki/Hypercube_graph) | related | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (Wikidata Q958394); Gray cycles are its Hamiltonian cycles; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 05C45 'Eulerian and Hamiltonian graphs'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q958394`](https://www.wikidata.org/wiki/Q958394) | related | (observed) | Wikidata item 'hypercube graph' (graphs formed by a hypercube's edges and vertices), enwiki sitelink en:Hypercube_graph, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: item of the record's en:Hypercube_graph facet (relatedMatch); second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |

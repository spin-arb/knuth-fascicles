# Algorithm 7.2.1.2T (Plain change transitions)

> Precomputes the table t[1..N-1] of positions interchanged by plain changes of a given number of elements, so that a fast inner loop (for instance an alphametic solver) can apply them; steps T3-T5 hunt down and up. Heading at pf2b p.5 = v4f2 p.43.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/concepts/algorithm-7-2-1-2t/

Concept `algorithm-7-2-1-2t`, type algorithm.

# Algorithm 7.2.1.2T (Plain change transitions)

Precomputes the table t[1..N-1] of positions interchanged by plain changes of a given number of elements, so that a fast inner loop (for instance an alphametic solver) can apply them; steps T3-T5 hunt down and up. Heading at pf2b p.5 = v4f2 p.43.

- **Record**: `algorithm-7-2-1-2t` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-2t.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.2:alg-T` (no unit record yet) |
| defined | `pf2b:7.2.1.2:alg-T` (no unit record yet) |
| defined | `v4a:7.2.1.2` (no unit record yet); same section number recorded in [pf2b §7.2.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/pf2b/7.2.1.2/), [v4f2 §7.2.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4f2/7.2.1.2/) |
| defines (unit record) | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/pf2b/7.2.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Plain changes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/concepts/plain-changes/) | (observed) | pf2b p.5 = v4f2 p.43 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): algorithm titled Plain change transitions |
| → variant-of | [Algorithm 7.2.1.2P (Plain changes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/concepts/algorithm-7-2-1-2p/) | (provisional) | pf2b p.5 = v4f2 p.43 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f2.textxt:48`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#err4f2-textxt-48) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4f2/) | p. 44, replacement for lines 3--7 | algorithm | Steps T3-T5 of Algorithm T (hunt down, offset, hunt up) are rewritten with explicit while loops. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [prefascicles-2a-2b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/research/inventory/prefascicles-2a-2b/) | `research/inventory/prefascicles-2a-2b/` | 4 observation, 1 operation, 1 conjecture | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/classifications/wikidata/) | [`Q4925248`](https://www.wikidata.org/wiki/Q4925248) | broader external class | (provisional) | Wikidata item 'Steinhaus–Johnson–Trotter algorithm' (an algorithm that generates all permutations of a finite set), enwiki sitelink en:Steinhaus–Johnson–Trotter_algorithm, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary: positions interchanged by plain changes; the plain-changes record is closeMatch to this item |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/classifications/wikipedia/) | [`en:Steinhaus–Johnson–Trotter_algorithm`](https://en.wikipedia.org/wiki/Steinhaus–Johnson–Trotter_algorithm) | broader external class | (provisional) | enwiki sitelink of Wikidata Q4925248 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary: positions interchanged by plain changes; the plain-changes record is closeMatch to this item |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

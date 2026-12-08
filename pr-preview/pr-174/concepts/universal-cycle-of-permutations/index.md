# Universal cycle of permutations

> A permutation analog of a de Bruijn cycle (exercise 111): a cycle of n! symbols whose successive windows correspond one-to-one with the permutations; err4f2 adds Williams's explicit constructions as exercise and answer 112 (via Hamiltonian cycles in a two-generator Cayley graph) and moves the counti

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/universal-cycle-of-permutations/

Concept `universal-cycle-of-permutations`, type mathematical-object.

# Universal cycle of permutations

A permutation analog of a de Bruijn cycle (exercise 111): a cycle of n! symbols whose successive windows correspond one-to-one with the permutations; err4f2 adds Williams's explicit constructions as exercise and answer 112 (via Hamiltonian cycles in a two-generator Cayley graph) and moves the counting problem to exercise 113.

- **Record**: `universal-cycle-of-permutations` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/universal-cycle-of-permutations.toml))
- **Type**: mathematical-object

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.2:ex-111` (no unit record yet) |
| defined | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf2b/7.2.1.2/) |
| defined | v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4a/7.2.1.2/) |
| occurs | `v4f2:7.2.1.2:ex-112` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-112` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-113` (no unit record yet) |
| defines (unit record) | v4f2 [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4f2/7.2.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Cayley graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/cayley-graph/) | (observed) | err4f2.textxt:67 (sources/knuth/errata/err4f2.textxt): exercise 112(a) equates universal cycles with Cayley-graph Hamiltonian cycles |
| → requires | [de Bruijn cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/de-bruijn-cycle/) | (provisional) | pf2b p.37 = v4f2 p.75 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): defined as a permutation-oriented analog of de Bruijn cycles |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:412`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/errata/#all4a-pre-ps-gz-412) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4a/) | p. 722, line 8 of answer 111 | history | Answer 111 adds that C. Bachet presented a similar idea for n = 4 in his Problemes plaisans et delectables (1612), with two half-cycles. | (provisional) |
| [`err4f2.textxt:154`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/errata/#err4f2-textxt-154) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4f2/) | p. 120, line 5 of answer 111 | cross-ref | Answer 111 (universal cycles of permutations): the theorem cited is 2.3.4.2G, not 2.3.4.2D. | (observed) |
| [`err4f2.textxt:155`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/errata/#err4f2-textxt-155) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4f2/) | p. 120, line $-2$ of answer 111 | typo | Answer 111: "Eulerian trials" corrected to "Eulerian trails". | (observed) |
| [`err4f2.textxt:156`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/errata/#err4f2-textxt-156) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4f2/) | p. 120, new answer 112 | new-text | New answer 112: Ruskey and Williams's (2010) recursive sigma/rho construction of explicit universal cycles of permutations, with the n = 4 example. | (observed) |
| [`err4f2.textxt:157`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/errata/#err4f2-textxt-157) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4f2/) | p. 120, and 121, changes to old answer 112 | answer | The old answer 112 becomes answer 113 (counting universal cycles), shortened by two edits. | (observed) |
| [`err4f2.textxt:67`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/errata/#err4f2-textxt-67) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4f2/) | p. 75, replacement for exercise 112 | new-exercise | Exercise 112 replaced by Williams's (2007) explicit universal cycles of permutations via Hamiltonian cycles in a two-generator Cayley graph; the old 112 becomes exercise 113 (HM43). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [prefascicles-2a-2b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/inventory/prefascicles-2a-2b/) | `research/inventory/prefascicles-2a-2b/` | 4 observation, 1 operation, 1 conjecture | 3 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/wikipedia/) | [`en:Superpermutation`](https://en.wikipedia.org/wiki/Superpermutation) | related | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (Wikidata Q17048413); a different covering notion; en:Universal_cycle does not exist; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 05A05 'Permutations, words, matrices'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/wikidata/) | [`Q17048413`](https://www.wikidata.org/wiki/Q17048413) | related | (observed) | Wikidata item 'superpermutation' (string of n symbols that contains each permutation of n symbols as a substring), enwiki sitelink en:Superpermutation, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: item of the record's en:Superpermutation facet (relatedMatch); second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |

# Algorithm 7.2.1.2X (Lexicographic permutations with restricted prefixes)

> Visits in lexicographic order only the permutations all of whose prefixes pass given tests, pruning rejected prefixes; used for alphametics and the prefix-divisibility puzzle of exercise 31(b). Heading at pf2b p.16 = v4f2 p.54.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-1-2x/

Concept `algorithm-7-2-1-2x`, type algorithm.

# Algorithm 7.2.1.2X (Lexicographic permutations with restricted prefixes)

Visits in lexicographic order only the permutations all of whose prefixes pass given tests, pruning rejected prefixes; used for alphametics and the prefix-divisibility puzzle of exercise 31(b). Heading at pf2b p.16 = v4f2 p.54.

- **Record**: `algorithm-7-2-1-2x` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-2x.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.2:alg-X` (no unit record yet) |
| defined | `pf2b:7.2.1.2:alg-X` (no unit record yet) |
| defined | v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4a/7.2.1.2/) |
| occurs | `v4f2:7.2.1.2:ex-45` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-31` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-45` (no unit record yet) |
| defines (unit record) | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf2b/7.2.1.2/) |
| defines (unit record) | v4f2 [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f2/7.2.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → variant-of | [Algorithm 7.2.1.2L (Lexicographic permutation generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-1-2l/) | (provisional) | pf2b p.16 = v4f2 p.54 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): lexicographic order with prefix cutoffs |
| ← has variant | [Algorithm 7.2.2L (Langford pairs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-2l/) | (observed) | pf5b:7.2.2 p.6: 'a Langford-inspired adaptation of Algorithm 7.2.1.2X' ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f2.textxt:128`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#err4f2-textxt-128) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f2/) | p. 105, new paragraph for answer 31 | new-text | Answer 31 gains part (b), solved by Algorithm X; Volume 4A only. | (observed) |
| [`err4f2.textxt:134`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#err4f2-textxt-134) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f2/) | p. 107, line 2 of answer 45 | math | Answer 45(b): the permutation visited by Algorithm X for the revised indices is 273914568. | (observed) |
| [`err4f2.textxt:58`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#err4f2-textxt-58) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f2/) | p. 68, line 2 of exercise 45 | exercise | Exercise 45(b)'s index sequence u_1..u_9 for Algorithm X is replaced by 161800000. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [prefascicles-2a-2b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/prefascicles-2a-2b/) | `research/inventory/prefascicles-2a-2b/` | 4 observation, 1 operation, 1 conjecture | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikidata/) | [`Q1332573`](https://www.wikidata.org/wiki/Q1332573) | related | (observed) | Wikidata item 'Verbal arithmetic' (a puzzle of reconstructing equations that have been enciphered into words), enwiki sitelink en:Verbal_arithmetic, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary names alphametics as an application; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikipedia/) | [`en:Verbal_arithmetic`](https://en.wikipedia.org/wiki/Verbal_arithmetic) | related | (observed) | enwiki sitelink of Wikidata Q1332573 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary names alphametics as an application; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |

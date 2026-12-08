# Reflected mixed-radix Gray code

> Orderings of all n-tuples with 0 <= a_j < m_j in which one component changes by +-1 at each step (reflected) or cyclically mod m_j (modular); generated looplessly by Algorithm H, with conversion formulas (50)-(51); subsection 'Nonbinary Gray codes'.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/concepts/mixed-radix-gray-code/

Concept `mixed-radix-gray-code`, type mathematical-object.

# Reflected mixed-radix Gray code

Orderings of all n-tuples with 0 <= a_j < m_j in which one component changes by +-1 at each step (reflected) or cyclically mod m_j (modular); generated looplessly by Algorithm H, with conversion formulas (50)-(51); subsection 'Nonbinary Gray codes'.

- **Record**: `mixed-radix-gray-code` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/mixed-radix-gray-code.toml))
- **Type**: mathematical-object
- **Aliases**: nonbinary Gray code, reflected m-ary Gray code

## Where it is treated

| How | Section |
|---|---|
| defined | v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v4f2/7.2.1.1/) |
| defined | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/pf2a/7.2.1.1/) |
| defined | v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v4a/7.2.1.1/) |
| occurs | `pf2a:7.2.1.1:alg-H` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ans-25` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ans-78` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ex-85` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Gray binary code](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/concepts/gray-binary-code/) | (provisional) | pf2a p.18 = v4f2 p.18 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |
| ← specialised by | [Gray binary code](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/concepts/gray-binary-code/) | (provisional) | pf2a p.18 = v4f2 p.18 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): nonbinary reflected codes reduce to Gamma_n when every radix is 2 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 65](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/pf3b/7.2.1.4/exercises/#ex-65-about) | uses | design | (provisional) |

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f2.textxt:79`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/errata/#err4f2-textxt-79) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v4f2/) | p. 80, last line of answer 25 | bibliography | Answer 25 extended: the analogous bound ceil(m^t/(m^2-1)) for modular m-ary Gray codes, also for reflected ones when m is even, with van Zanten and Suparta (2003) references. | (observed) |
| [`err4f2.textxt:99`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/errata/#err4f2-textxt-99) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v4f2/) | p. 90, line 3 of answer 78 | math | Answer 78 (reflected mixed-radix conversion formulas): condition b_j < m_j corrected to b_j < m_j - 1. | (observed) |
| [`err4f2.textxt:100`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/errata/#err4f2-textxt-100) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v4f2/) | p. 93, line 6 of answer 87 | math | Answer 87 (infinite Gray code on integer n-tuples): the boustrophedon product term is reversed (superscript R). | (observed) |
| [`err4f2.textxt:23`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/errata/#err4f2-textxt-23) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v4f2/) | p. 18, line $-6$ | wording | with coordinates becomes "with integer components" in the opening of the nonbinary Gray codes discussion. | (observed) |
| [`err4f2.textxt:24`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/errata/#err4f2-textxt-24) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v4f2/) | p. 19, line 4 | wording | coordinate becomes "component" (decimal odometer analogy of the reflected Gray code). | (observed) |
| [`err4f2.textxt:41`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/errata/#err4f2-textxt-41) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v4f2/) | p. 36, in exercise 85 | notation | Exercise 85 (Richards' product of string sequences): the product symbol becomes Knuth's boustrophedon-product sign; answers 85-87 change with it. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [prefascicles-2a-2b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/research/inventory/prefascicles-2a-2b/) | `research/inventory/prefascicles-2a-2b/` | 4 observation, 1 operation, 1 conjecture | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/classifications/wikipedia/) | [`en:Gray_code`](https://en.wikipedia.org/wiki/Gray_code) | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (Wikidata Q332772); its n-ary section; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/classifications/wikipedia/) | [`en:Mixed_radix`](https://en.wikipedia.org/wiki/Mixed_radix) | related | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (Wikidata Q6884002); match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/classifications/wikidata/) | [`Q332772`](https://www.wikidata.org/wiki/Q332772) | broader external class | (observed) | Wikidata item 'Gray code' (ordering of binary strings such that subsequent strings differ only in one bit), enwiki sitelink en:Gray_code, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: item of the record's en:Gray_code facet (broadMatch); second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree-with-note ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/classifications/wikidata/) | [`Q6884002`](https://www.wikidata.org/wiki/Q6884002) | related | (observed) | Wikidata item 'mixed radix numerical system' (positional numeral system in which positions have different numerical bases), enwiki sitelink en:Mixed_radix, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: item of the record's en:Mixed_radix facet (relatedMatch); second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |

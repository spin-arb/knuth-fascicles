# Euler's pentagonal number theorem

> Euler's identity that prod (1 - z^k) has only coefficients 0 and +-1, at the generalised pentagonal exponents (pf3b p.5, eq. (18)), with a Ferrers-diagram proof in exercise 5.1.1-14; it yields the recurrence (20) for p(n) (p.6).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/pentagonal-number-theorem/

Concept `pentagonal-number-theorem`, type theorem.

# Euler's pentagonal number theorem

Euler's identity that prod (1 - z^k) has only coefficients 0 and +-1, at the generalised pentagonal exponents (pf3b p.5, eq. (18)), with a Ferrers-diagram proof in exercise 5.1.1-14; it yields the recurrence (20) for p(n) (p.6).

- **Record**: `pentagonal-number-theorem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/pentagonal-number-theorem.toml))
- **Type**: theorem
- **Aliases**: Euler's identity (18) of Section 7.2.1.4

## Where it is treated

| How | Section |
|---|---|
| defined | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f3/7.2.1.4/) |
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf3b/7.2.1.4/) |
| defined | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← generalised by | [Jacobi's triple product identity](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/jacobi-triple-product/) | (observed) | pf3b:7.2.1.4 p.6 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc3b-ps-gz)): Euler's identity is the case u = z, v = z^2 |
| ← required by | [Partition numbers p(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/partition-function/) | (observed) | pf3b p.6: the recurrence (20) for p(n) follows from Euler's identity (18) |
| ← required by | [Sum of divisors sigma(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/sum-of-divisors-function/) | (observed) | pf3b:7.2.1.4 p.54 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc3b-ps-gz)): the recurrence comes from Euler's product |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 20](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf3b/7.2.1.4/exercises/#ex-20-about) | uses | analyse | (observed) |
| pf3b [§7.2.1.4 exercise 21](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf3b/7.2.1.4/exercises/#ex-21-about) | uses | derive | (observed) |
| pf3b [§7.2.1.4 exercise 22](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf3b/7.2.1.4/exercises/#ex-22-about) | uses | prove | (observed) |
| pf3b [§7.2.1.4 exercise 24](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf3b/7.2.1.4/exercises/#ex-24-about) | uses | prove | (observed) |

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f3.textxt:148`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4f3-textxt-148) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f3/) | p. 113, replacement for first paragraph of answer 23 | answer | Replacement for the first paragraph of answer 23 (solution by Marc van Leeuwen) with a product identity. | (observed) |
| [`err4f3.textxt:45`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4f3-textxt-45) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f3/) | p. 42, line 1 | history | Specifies that the Jacobi identity was published in 1829. | (observed) |
| [`err4f3.textxt:50`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4f3-textxt-50) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f3/) | p. 43, replacement for lines $-11$ through $-2$ | new-text | Replacement passage deriving the partition generating function via Poisson summation with an explicit Gaussian integral (27)-(29). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikidata/) | [`Q282649`](https://www.wikidata.org/wiki/Q282649) | exact match | (observed) | Wikidata SPARQL ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); item 'pentagonal number theorem' |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikipedia/) | [`en:Pentagonal_number_theorem`](https://en.wikipedia.org/wiki/Pentagonal_number_theorem) | exact match | (observed) | enwiki sitelink of the Wikidata item (Wikidata SPARQL, [`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); same theorem |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/oeis/) | [`A010815`](https://oeis.org/A010815) | exact match | (observed) | oeis.org A010815 JSON ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); coefficients of prod (1-q^m), named from Euler's pentagonal theorem |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/oeis/) | [`A001318`](https://oeis.org/A001318) | related | (observed) | oeis.org A001318 JSON ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); generalized pentagonal numbers; cites Section 7.2.1.4 equation (18) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`11P84`](https://zbmath.org/classification/?q=cc%3A11P84) Partition identities; identities of Rogers-Ramanujan type | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement (partition identities); second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Partition identities; identities of Rogers-Ramanujan type' covers it, broadMatch confirmed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003629` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Generating functions' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ([`research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv)): an identity for a generating function; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |

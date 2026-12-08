# Partition numbers p(n)

> The number of partitions of n, with Euler's generating function P(z) = prod 1/(1-z^k) (pf3b p.5), the pentagonal recurrence (20) (p.6), growth of order A^sqrt(n)/n, Dedekind's functional equation (Theorem 7.2.1.4D) and the Hardy-Ramanujan-Rademacher convergent series (p.8); p(100) = 190,569,292 (p.9

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/partition-function/

Concept `partition-function`, type sequence.

# Partition numbers p(n)

The number of partitions of n, with Euler's generating function P(z) = prod 1/(1-z^k) (pf3b p.5), the pentagonal recurrence (20) (p.6), growth of order A^sqrt(n)/n, Dedekind's functional equation (Theorem 7.2.1.4D) and the Hardy-Ramanujan-Rademacher convergent series (p.8); p(100) = 190,569,292 (p.9).

- **Record**: `partition-function` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/partition-function.toml))
- **Type**: sequence
- **Aliases**: p(n), partition function (number theory)

## Where it is treated

| How | Section |
|---|---|
| defined | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/7.2.1.4/) |
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.4/) |
| defined | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4a/7.2.1.4/) |
| occurs | pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.5/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Euler's pentagonal number theorem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/pentagonal-number-theorem/) | (observed) | pf3b p.6: the recurrence (20) for p(n) follows from Euler's identity (18) |
| ← counted by | [Partition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/integer-partition/) | (observed) | pf3b p.5: p(n) is the number of partitions of n |
| ← specialised by | [Partitions of n into m parts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/partition-into-m-parts/) | (observed) | pf3b p.9: summing over m gives p(n) |
| ← required by | [Theorem 7.2.1.4D (Dedekind's functional equation for P(z))](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/theorem-7-2-1-4d/) | (observed) | pf3b p.8 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 20](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.4/exercises/#ex-20-about) | concerns | analyse | (observed) |
| pf3b [§7.2.1.4 exercise 21](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.4/exercises/#ex-21-about) | concerns | derive | (observed) |
| pf3b [§7.2.1.4 exercise 22](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.4/exercises/#ex-22-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 24](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.4/exercises/#ex-24-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 25](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.4/exercises/#ex-25-about) | concerns | estimate | (observed) |
| pf3b [§7.2.1.4 exercise 28](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.4/exercises/#ex-28-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 32](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.4/exercises/#ex-32-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 33](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.4/exercises/#ex-33-about) | concerns | prove, estimate | (observed) |
| pf3b [§7.2.1.4 exercise 43](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.4/exercises/#ex-43-about) | concerns | derive | (observed) |
| pf3b [§7.2.1.4 exercise 44](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.4/exercises/#ex-44-about) | concerns | derive | (observed) |
| pf3b [§7.2.1.4 exercise 45](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.4/exercises/#ex-45-about) | concerns | estimate | (observed) |
| pf3b [§7.2.1.4 exercise 46](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.4/exercises/#ex-46-about) | concerns | analyse | (observed) |
| pf3b [§7.2.1.4 exercise 47](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.4/exercises/#ex-47-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 49](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.4/exercises/#ex-49-about) | concerns | derive, estimate | (observed) |
| pf3b [§7.2.1.4 exercise 65](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.4/exercises/#ex-65-about) | concerns | design | (observed) |
| pf3b [§7.2.1.4 exercise 72](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.4/exercises/#ex-72-about) | concerns | prove, derive | (observed) |

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f3.textxt:141`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-141) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/) | p. 111, line 3 of answer 11 | math | Answer 11 says infinite product with explicit factors for 10^k, 2*10^k, 5*10^k. | (observed) |
| [`err4f3.textxt:152`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-152) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/) | p. 114, Replacement for answer 27 | answer | Replacement answer 27 proving the Gaussian-integral formula (28) used in the text. | (observed) |
| [`err4f3.textxt:158`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-158) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/) | p. 116, new answer 40 | new-text | New answer 40 (generating function via a q-binomial and theorem C). | (observed) |
| [`err4f3.textxt:46`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-46) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/) | p. 42, the line after {\eq(21)} | math | Adds the condition t>0 to the substitution z=e^{-t}. | (observed) |
| [`err4f3.textxt:47`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-47) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/) | p. 42, in {\eq(23)} | math | Equation (23) is extended to show its right-hand side as an explicit sum. | (observed) |
| [`err4f3.textxt:48`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-48) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/) | p. 43, lines 10 and 11 | wording | Lines 10-11 about a rectangle contour are replaced (new text not on the head line). | (observed) |
| [`err4f3.textxt:50`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-50) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/) | p. 43, replacement for lines $-11$ through $-2$ | new-text | Replacement passage deriving the partition generating function via Poisson summation with an explicit Gaussian integral (27)-(29). | (observed) |
| [`err4f3.textxt:53`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-53) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/) | p. 47, line 2 before {\eq(47)} | math | Adds an error term to the stated approximation. | (observed) |
| [`err4f3.textxt:54`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-54) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/) | p. 48, line 2 after the top illustration | math | Error bound is changed to include a triple-log factor. | (observed) |
| [`err4f3.textxt:55`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-55) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/) | p. 48, the line after {\eq(50)} | math | The size condition now applies to both m and n. | (observed) |
| [`err4f3.textxt:57`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-57) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/) | p. 49, line $-1$ | math | A constant in an asymptotic bound is corrected. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/classifications/oeis/) | [`A000041`](https://oeis.org/A000041) | exact match | (observed) | oeis.org A000041 JSON ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); data 1,1,2,3,5,7,11,... and citation of Section 7.2.1.4 |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/classifications/wikidata/) | [`Q15846551`](https://www.wikidata.org/wiki/Q15846551) | exact match | (observed) | Wikidata SPARQL ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); item 'partition function', number of partitions of an integer, with OEIS ID (P829) A000041 |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/classifications/wikipedia/) | [`en:Partition_function_(number_theory)`](https://en.wikipedia.org/wiki/Partition_function_(number_theory)) | exact match | (observed) | enwiki sitelink of the Wikidata item (Wikidata SPARQL, [`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); same function |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/classifications/msc2020/) | [`11P82`](https://zbmath.org/classification/?q=cc%3A11P82) Analytic theory of partitions | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; label names the analytic theory of partitions |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | related | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Combinatorial aspects of partitions of integers' covers it, relatedMatch confirmed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003632` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Enumeration' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ([`research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv)): a counting function; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |

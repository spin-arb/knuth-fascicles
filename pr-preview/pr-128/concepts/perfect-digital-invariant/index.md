# Perfect digital invariant (PDI)

> A number equal to the sum of a fixed power of its digits (e.g. 153 in radix 10); 7.2.2.8 finds all of them by backtracking.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/concepts/perfect-digital-invariant/

Concept `perfect-digital-invariant`, type sequence.

# Perfect digital invariant (PDI)

A number equal to the sum of a fixed power of its digits (e.g. 153 in radix 10); 7.2.2.8 finds all of them by backtracking.

- **Record**: `perfect-digital-invariant` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/perfect-digital-invariant.toml))
- **Type**: sequence
- **Aliases**: narcissistic number

## Where it is treated

| How | Section |
|---|---|
| defined | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/works/pf9b/7.2.2.8/) |
| occurs | `pf9b:7.2.2.8:ex-38` (no unit record yet) |
| occurs | `pf9b:7.2.2.8:ex-39` (no unit record yet) |
| occurs | `pf9b:7.2.2.8:ex-40` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → attributed-to | `person:henry-dudeney` (no concept record yet) | (observed) | pf9b:7.2.2.8 p.11 ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/sources/#src-fasc9b-ps-gz)) subsection opens with Dudeney (1923) |
| ← solved by | [Algorithm 7.2.2.8P (Perfect digital invariants)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/concepts/algorithm-7-2-2-8p/) | (observed) | pf9b:7.2.2.8 p.13 ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/sources/#src-fasc9b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/classifications/msc2020/) | [`11A63`](https://zbmath.org/classification/?q=cc%3A11A63) Radix representation; digital problems | broader external class | (provisional) | classification judgement; verify against a pinned MSC2020 file |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/classifications/wikipedia/) | [`en:Perfect_digital_invariant`](https://en.wikipedia.org/wiki/Perfect_digital_invariant) | exact match | (provisional) | title judgement; verify the article exists and matches |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/classifications/wikidata/) | [`Q85792806`](https://www.wikidata.org/wiki/Q85792806) | exact match | (provisional) | Wikidata item 'perfect digital invariant' (number in a given number base that is the sum of its own digits each raised to a given power), enwiki sitelink en:Perfect_digital_invariant, fetched from Special:EntityData rev 2381254910 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: item of the record's en:Perfect_digital_invariant facet (exactMatch) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/classifications/wikidata/) | [`Q777616`](https://www.wikidata.org/wiki/Q777616) | related | (provisional) | Wikidata item 'narcissistic number' (integer expressible as the sum of the (number of digits)th power of each of its digits), enwiki sitelink en:Narcissistic_number, fetched from Special:EntityData rev 2481126510 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: the record lists narcissistic number as an alias, but the item fixes the power to the number of digits, a special case of the record's notion |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/classifications/wikipedia/) | [`en:Narcissistic_number`](https://en.wikipedia.org/wiki/Narcissistic_number) | related | (provisional) | enwiki sitelink of Wikidata Q777616 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: the record lists narcissistic number as an alias, but the item fixes the power to the number of digits, a special case of the record's notion |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/classifications/oeis/) | [`A023052`](https://oeis.org/A023052) | close match | (provisional) | OEIS A023052 'Perfect Digital Invariants: numbers that are the sum of some fixed power of their digits.' (revision 105, fetched 2026-12-08T00:35:31Z, [`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/oeis-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/oeis-20261208.json)); its terms include 153, the record's radix-10 example; match strength is a classification judgement: the record's concept is this sequence (sum of a fixed power of the digits); OEIS fixes radix 10 while the record's notion takes any radix, so closeMatch |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/classifications/oeis/) | [`A005188`](https://oeis.org/A005188) | related | (provisional) | OEIS A005188 'Armstrong (or pluperfect, or Plus Perfect, or narcissistic) numbers: m-digit nonnegative numbers equal to sum of the m-th powers of their digits.' (revision 192, fetched 2026-12-08T00:35:31Z, [`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/oeis-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/oeis-20261208.json)); its terms include 153, the record's radix-10 example; match strength is a classification judgement: narcissistic (Armstrong) numbers, the special case where the power equals the number of digits; the record lists 'narcissistic number' as an alias |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

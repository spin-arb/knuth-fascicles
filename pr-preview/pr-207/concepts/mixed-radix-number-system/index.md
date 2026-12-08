# Mixed-radix notation

> Writing a number with digits a_j in positions of radices m_j, worth a_1 m_2 m_3 ... + ...; the digits range over 0 <= a_j < m_j and every number below the product has one representation. It underlies perfect partitions and mixed-radix generation.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/mixed-radix-number-system/

Concept `mixed-radix-number-system`, type notation.

# Mixed-radix notation

Writing a number with digits a_j in positions of radices m_j, worth a_1 m_2 m_3 ... + ...; the digits range over 0 <= a_j < m_j and every number below the product has one representation. It underlies perfect partitions and mixed-radix generation.

- **Record**: `mixed-radix-number-system` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/mixed-radix-number-system.toml))
- **Type**: notation
- **Aliases**: mixed radix number system

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/exercises/), p. 64 (draft pagination); observed): Answer 67: the perfect partition built from n+1 = q1...qr corresponds 'in an obvious way' to mixed-radix notation with radices q1, ..., qr.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.64

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [Perfect partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/perfect-partition/) | (observed) | pf3b:7.2.1.4 p.64 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz)): the correspondence is mixed-radix notation |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 67](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/exercises/#ex-67-about) | uses | construct, characterise | (provisional) |

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all3-prepre.ps.gz:187`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#all3-prepre-ps-gz-187) | [v3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v3/) | p. 348, line 3 of exercise 1 | wording | Exercise 1 says "mixed-radix number system" (exercises close 5.4.7). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`11A63`](https://zbmath.org/classification/?q=cc%3A11A63) Radix representation; digital problems | broader external class | (observed) | code and label 'Radix representation; digital problems' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: radix representation; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Radix representation; digital problems' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.64 (sha256 27406c17…, fetched afresh, digest checked): answer 67's perfect partitions correspond to mixed radix notation; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q6884002`](https://www.wikidata.org/wiki/Q6884002) | exact match | (provisional) | Wikidata item 'mixed radix numerical system' (positional numeral system in which positions have different numerical bases), enwiki sitelink en:Mixed_radix, fetched from Special:EntityData rev 1842308225 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: same concept |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Mixed_radix`](https://en.wikipedia.org/wiki/Mixed_radix) | exact match | (provisional) | enwiki sitelink of Wikidata Q6884002 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: same concept |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

# Minimal excludant mex

> mex S, the least nonnegative integer not in S; the Sprague-Grundy rule expresses nim sums of game values through it.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/concepts/minimal-excludant/

Concept `minimal-excludant`, type mathematical-object.

# Minimal excludant mex

mex S, the least nonnegative integer not in S; the Sprague-Grundy rule expresses nim sums of game values through it.

- **Record**: `minimal-excludant` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/minimal-excludant.toml))
- **Type**: mathematical-object
- **Aliases**: mex, Sprague-Grundy minimal excludant

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/works/pf1a/) [§7.1.3, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/works/pf1a/7.1.3/exercises/), p. 52 (draft pagination); observed): mex(S) = min{k : k \>= 0 and k not in S} for a finite set S of nonnegative integers (pf1a exercise 8, p.52). With x ^ S = {x ^ y : y in S}: if x = mex S and y = mex T then x ^ y = mex((S ^ y) U (x ^ T)) (exercise 8; answer p.71 cites Sprague 1936 and Grundy 1939). Basis of nim multiplication (exercise 10).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/sources/#src-fasc1a-ps-gz) p.52, p.71

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/works/pf1a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Nim (game)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/concepts/nim/) | (observed) | pf1a answer 9 p.71 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/sources/#src-fasc1a-ps-gz)) |
| → applied-to | [Nim multiplication (Conway's field)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/concepts/nim-multiplication/) | (observed) | pf1a exercise 10 p.52 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Nim multiplication (Conway's field)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/concepts/nim-multiplication/) | (observed) | pf1a exercise 10 p.52 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Nim sum (bitwise exclusive or)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/concepts/nim-sum/) | (observed) | pf1a exercise 8 p.52 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Nim (game)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/concepts/nim/) | (observed) | pf1a answer 9 p.71 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/classifications/msc2020/) | [`91A46`](https://zbmath.org/classification/?q=cc%3A91A46) Combinatorial games | related | (provisional) | code and label 'Combinatorial games' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/classifications/wikidata/) | [`Q6825699`](https://www.wikidata.org/wiki/Q6825699) | exact match | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Mex (mathematics)' is about Q6825699 ('mex') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/classifications/wikipedia/) | [`en:Mex_(mathematics)`](https://en.wikipedia.org/wiki/Mex_(mathematics)) | exact match | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/classifications/wikidata/) | [`Q1687147`](https://www.wikidata.org/wiki/Q1687147) | related | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Sprague–Grundy theorem' is about Q1687147 ('Sprague–Grundy theorem') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/classifications/wikipedia/) | [`en:Sprague–Grundy_theorem`](https://en.wikipedia.org/wiki/Sprague–Grundy_theorem) | related | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

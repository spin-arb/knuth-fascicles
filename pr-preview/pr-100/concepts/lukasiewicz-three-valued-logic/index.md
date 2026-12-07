# Łukasiewicz three-valued logic (bitwise encoding)

> Łukasiewicz's logic of true, false and maybe, whose conjunction and disjunction become plain bitwise AND and OR under the code 0 -> 00, maybe -> 01, 1 -> 11.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/lukasiewicz-three-valued-logic/

Concept `lukasiewicz-three-valued-logic`, type mathematical-object.

# Łukasiewicz three-valued logic (bitwise encoding)

Łukasiewicz's logic of true, false and maybe, whose conjunction and disjunction become plain bitwise AND and OR under the code 0 -> 00, maybe -> 01, 1 -> 11.

- **Record**: `lukasiewicz-three-valued-logic` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lukasiewicz-three-valued-logic.toml))
- **Type**: mathematical-object
- **Aliases**: Lukasiewicz logic, three-valued logic

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf1a/7.1.3/), p. 31 (draft pagination); observed): Values false 0, maybe \*, true 1 with Łukasiewicz's 1917 conjunction (min), disjunction (max) and implication tables (pf1a p.31, eq. (127)). Encoding 0 -\> 00, \* -\> 01, 1 -\> 11 (eq. (128)) makes conjunction and disjunction componentwise AND and OR of the two bit planes and implication a three-operation formula (eq. (129)); with vectors stored as two bit planes (eq. (130)) a whole vector of ternary values is processed per instruction.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc1a-ps-gz) p.31

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf1a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Encoding three-valued data in two bits](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/ternary-to-two-bit-encoding/) | (observed) | pf1a p.31 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Encoding three-valued data in two bits](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/ternary-to-two-bit-encoding/) | (observed) | pf1a p.31 eqs. (127)-(129) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/classifications/msc2020/) | [`03B50`](https://zbmath.org/classification/?q=cc%3A03B50) Many-valued logic | broader external class | (provisional) | code and label 'Many-valued logic' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/classifications/wikidata/) | [`Q8080919`](https://www.wikidata.org/wiki/Q8080919) | broader external class | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Łukasiewicz logic' is about Q8080919 ('Łukasiewicz logic') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/classifications/wikipedia/) | [`en:Łukasiewicz_logic`](https://en.wikipedia.org/wiki/Łukasiewicz_logic) | broader external class | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/classifications/wikidata/) | [`Q185443`](https://www.wikidata.org/wiki/Q185443) | broader external class | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Three-valued logic' is about Q185443 ('three-valued logic') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/classifications/wikipedia/) | [`en:Three-valued_logic`](https://en.wikipedia.org/wiki/Three-valued_logic) | broader external class | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

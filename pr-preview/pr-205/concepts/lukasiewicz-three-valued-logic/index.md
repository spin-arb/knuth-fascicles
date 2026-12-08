# Łukasiewicz three-valued logic (bitwise encoding)

> Łukasiewicz's logic of true, false and maybe, whose conjunction and disjunction become plain bitwise AND and OR under the code 0 -> 00, maybe -> 01, 1 -> 11.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/lukasiewicz-three-valued-logic/

Concept `lukasiewicz-three-valued-logic`, type mathematical-object.

# Łukasiewicz three-valued logic (bitwise encoding)

Łukasiewicz's logic of true, false and maybe, whose conjunction and disjunction become plain bitwise AND and OR under the code 0 -> 00, maybe -> 01, 1 -> 11.

- **Record**: `lukasiewicz-three-valued-logic` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lukasiewicz-three-valued-logic.toml))
- **Type**: mathematical-object
- **Aliases**: Lukasiewicz logic, three-valued logic

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1a/7.1.3/), p. 31 (draft pagination); observed): Values false 0, maybe \*, true 1 with Łukasiewicz's 1917 conjunction (min), disjunction (max) and implication tables (pf1a p.31, eq. (127)). Encoding 0 -\> 00, \* -\> 01, 1 -\> 11 (eq. (128)) makes conjunction and disjunction componentwise AND and OR of the two bit planes and implication a three-operation formula (eq. (129)); with vectors stored as two bit planes (eq. (130)) a whole vector of ternary values is processed per instruction.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz) p.31

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Encoding three-valued data in two bits](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/ternary-to-two-bit-encoding/) | (observed) | pf1a p.31 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Encoding three-valued data in two bits](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/ternary-to-two-bit-encoding/) | (observed) | pf1a p.31 eqs. (127)-(129) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/pf1a-facets-second-reader/) | `research/crosswalk/pf1a-facets-second-reader/` | 5 observation | 5 |
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`03B50`](https://zbmath.org/classification/?q=cc%3A03B50) Many-valued logic | broader external class | (observed) | code and label 'Many-valued logic' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.31: Lukasiewicz's three-valued logic of false, maybe and true, whose operations the two-bit encodings evaluate; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Many-valued logic' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q8080919`](https://www.wikidata.org/wiki/Q8080919) | broader external class | (observed) | item Q8080919 'Łukasiewicz logic', enwiki sitelink 'Łukasiewicz logic', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.31: Lukasiewicz's three-valued logic of false, maybe and true, whose operations the two-bit encodings evaluate; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Łukasiewicz logic' is about Q8080919 ('Łukasiewicz logic') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:Łukasiewicz_logic`](https://en.wikipedia.org/wiki/Łukasiewicz_logic) | broader external class | (observed) | 'Łukasiewicz logic' is the enwiki sitelink of Q8080919 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.31: Lukasiewicz's three-valued logic of false, maybe and true, whose operations the two-bit encodings evaluate; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q185443`](https://www.wikidata.org/wiki/Q185443) | broader external class | (observed) | item Q185443 'three-valued logic', enwiki sitelink 'Three-valued logic', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.31: Lukasiewicz's three-valued logic of false, maybe and true, whose operations the two-bit encodings evaluate; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Three-valued logic' is about Q185443 ('three-valued logic') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:Three-valued_logic`](https://en.wikipedia.org/wiki/Three-valued_logic) | broader external class | (observed) | 'Three-valued logic' is the enwiki sitelink of Q185443 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.31: Lukasiewicz's three-valued logic of false, maybe and true, whose operations the two-bit encodings evaluate; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

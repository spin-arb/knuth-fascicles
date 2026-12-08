# Rightmost-bit operations (x & (x-1), x & -x and relatives)

> Two-operation formulas such as x & (x-1) and x & -x that remove, extract or smear the rightmost 1 bit of any 2-adic integer, derived from the shapes of x, ~x, x-1 and -x.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/rightmost-bit-operations/

Concept `rightmost-bit-operations`, type technique.

# Rightmost-bit operations (x & (x-1), x & -x and relatives)

Two-operation formulas such as x & (x-1) and x & -x that remove, extract or smear the rightmost 1 bit of any 2-adic integer, derived from the shapes of x, ~x, x-1 and -x.

- **Record**: `rightmost-bit-operations` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/rightmost-bit-operations.toml))
- **Type**: technique
- **Aliases**: lowest set bit, x & -x

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf1a/7.1.3/), p. 8 (draft pagination); observed): Write a nonzero 2-adic x as (alpha 0 1^a 1 0^b)_2: arbitrary alpha, then 0, then a+1 ones, then b zeros (exception: x = 2^b, a = -1) (pf1a p.8, eq. (32)). Then ~x = (~alpha 1 0^a 0 1^b), x-1 = (alpha 0 1^a 0 1^b), -x = (~alpha 1 0^a 1 0^b) (eqs. (33)-(35)). Two operations give (eqs. (36)-(42)):
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz) p.8
- **assumption** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf1a/7.1.3/), p. 8 (draft pagination); observed): At x = 0 five of the two-operation formulas give 0 and three give -1. All are 2-adic: valid at any width. They underlie the ruler function, Gosper's hack, sideways-heap navigation, sparse popcount and submask enumeration.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz) p.8

### Results

- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf1a/7.1.3/), p. 8 (draft pagination); observed): x & (x-1) removes the rightmost 1 (Wegner 1960); x & -x extracts it (= 2^(rho x)); x | -x smears it left; x ^ -x removes it and smears left; x | (x-1) smears it right; x ^ (x-1) extracts and smears right; ~x & (x-1) extracts, removes and smears right (= 2^(rho x) - 1).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz) p.8
- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf1a/7.1.3/), p. 8 (draft pagination); observed): Four operations: ((x | (x-1)) + 1) & x removes the rightmost run of 1s (eq. (43), Gladwin 1971).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz) p.8

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/bitwise-boolean-operations/) | (observed) | pf1a p.8 eqs. (33)-(35) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz)) |
| → applied-to | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/ruler-function/) | (observed) | pf1a p.8-9 (x & -x then identify the bit) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Gosper's hack](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/gospers-hack/) | (observed) | pf1a exercise 20 (u = x & -x) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/ruler-function/) | (observed) | pf1a p.9 eq. (37) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/sideways-addition/) | (observed) | pf1a p.12 eq. (63) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Submask and subcube enumeration](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/submask-enumeration/) | (observed) | pf1a p.18 (first step equals (37)) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:345`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#all4a-pre-ps-gz-345) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4a/) | p. 621, new answer | answer | New answer 219 (for the new exercise 219): the loop sorts the bits, turning x into 2^{nu x} - 1. | (observed) |
| [`all4a-pre.ps.gz:105`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#all4a-pre-ps-gz-105) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4a/) | p. 140, in (36), (39), (42), (43) | math | In formulas (36), (39), (42) and (43), the word remove is changed to replace by zero. | (observed) |
| [`all4a-pre.ps.gz:123`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#all4a-pre-ps-gz-123) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4a/) | p. 202, new exercise | new-exercise | A new [20] exercise 219 asks what a short loop does that repeatedly subtracts a shifted value while x AND (x+1) is nonzero. | (observed) |
| [`err4f1.textxt:9`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#err4f1-textxt-9) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f1/) | p. 10, replacement for three lines following {\eq(53)} | history | Replaces the credit after the de Bruijn lookup method of (52)-(53): the draft's Lauter/Leiserson-Prokop-Randall/Seal attribution gives way to an unpublished 1967 invention by Luther Woodrum, with later independent rediscoveries. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/crosswalk/pf1a-facets-second-reader/) | `research/crosswalk/pf1a-facets-second-reader/` | 5 observation | 5 |
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/oeis/) | [`A006519`](https://oeis.org/A006519) | related | (observed) | OEIS A006519 name 'Highest power of 2 dividing n.' read 2026-12-08 (oeis/oeisdata seq file (the JSON API refused)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.8: operations on the rightmost 1 bit of a 2-adic integer, such as x & -x which extracts it; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: OEIS A006519 name read 2026-12-04: 'Highest power of 2 dividing n.'; match strength is a judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) General topics in the theory of algorithms | broader external class | (observed) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.8: operations on the rightmost 1 bit of a 2-adic integer, such as x & -x which extracts it; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/wikidata/) | [`Q540627`](https://www.wikidata.org/wiki/Q540627) | broader external class | (observed) | item Q540627 'Bit manipulation', enwiki sitelink 'Bit manipulation', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.8: operations on the rightmost 1 bit of a 2-adic integer, such as x & -x which extracts it; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Bit manipulation' is about Q540627 ('Bit manipulation') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/wikipedia/) | [`en:Bit_manipulation`](https://en.wikipedia.org/wiki/Bit_manipulation) | broader external class | (observed) | 'Bit manipulation' is the enwiki sitelink of Q540627 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.8: operations on the rightmost 1 bit of a 2-adic integer, such as x & -x which extracts it; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

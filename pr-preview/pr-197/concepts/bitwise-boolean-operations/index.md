# Bitwise Boolean operations on integers

> AND, OR and XOR applied position by position to integers viewed as infinite two's-complement (2-adic) bit strings; every Boolean identity then holds for whole words, and complement links them to arithmetic by -x = ~x + 1.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/bitwise-boolean-operations/

Concept `bitwise-boolean-operations`, type mathematical-object.

# Bitwise Boolean operations on integers

AND, OR and XOR applied position by position to integers viewed as infinite two's-complement (2-adic) bit strings; every Boolean identity then holds for whole words, and complement links them to arithmetic by -x = ~x + 1.

- **Record**: `bitwise-boolean-operations` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bitwise-boolean-operations.toml))
- **Type**: mathematical-object
- **Aliases**: bitwise and/or/xor, bitwise operations

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/7.1.3/), p. 2 (draft pagination); observed): AND, OR and XOR of integers defined position by position: z = x & y iff z_k = x_k AND y_k for every k \>= 0, likewise | and ^ (pf1a p.2, eqs. (1)-(3)); x AND/OR as min/max are kept for later. Negative integers are infinite-precision two's complement (-5 = (...1111011)_2), so the operators are total on all 2-adic integers.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz) p.2

### Results

- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/7.1.3/), p. 3 (draft pagination); observed): Algebra (p.3, eqs. (4)-(14)): every identity of Boolean values from Section 7.1.1 holds bit by bit: commutative, associative, & and | distribute over each other and & over ^, absorption, (x & y) ^ (x | y) = x ^ y, identities with 0 and with -1 = (...111)_2 (which replaces the 1 of 7.1.1), complement ~x with x & ~x = 0, x | ~x = -1, De Morgan.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz) p.3
- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/7.1.3/), p. 3 (draft pagination); observed): Containment (eq. (15)): x is contained in y iff x & y = x iff x | y = y iff x & ~y = 0 (subset order on bit sets).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz) p.3
- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/7.1.3/), p. 3 (draft pagination); observed): Bridges to arithmetic (eqs. (16)-(18)): -x = ~x + 1; -x = ~(x - 1); ~(x - y) = ~x + y, so subtraction reduces to complement and addition. Shifts (eqs. (19)-(21)): x \<\< k = floor(2^k x), x \>\> k = floor(2^-k x) for any integer k, and a negative shift reverses direction; shifts distribute over &, |, ^.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz) p.3
- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/7.1.3/), p. 3 (draft pagination); observed): Every relation among Boolean values transfers to whole words because it holds in every bit position (p.3), so one instruction performs a Boolean operation on all bit positions at once.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz) p.3

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4a/7.1.3/) |
| occurs | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf0b/7.1.1/) |
| occurs | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf0c/7.1.2/) |
| occurs | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1b/7.1.4/) |
| occurs | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5b/7.2.2/) |
| occurs | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f1/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [2-adic integers (as the domain of bitwise arithmetic)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/two-adic-integers/) | (observed) | pf1a p.2 (operators defined on 2-adic numbers) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Algorithm 7.1.3R (Reachability via bit sets)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/algorithm-7-1-3r/) | (observed) | pf1a p.28 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.1N (counting exact covers by bitwise dynamic programming)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/algorithm-7-2-2-1n/) | (observed) | pf5c:7.2.2.1 pp.63-64 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5c-ps-gz)): sets as n-bit vectors, AND/OR tests |
| ← required by | [Bit extraction (compress) by delta-shifts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/bit-extraction-by-delta-shifts/) | (observed) | pf1a p.16 eq. (79) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/boolean-chain/) | (observed) | pf0c p.4 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc0c-ps-gz)) |
| ← required by | [Branchless computation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/branchless-computation/) | (observed) | pf1a p.49 eq. (174) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz)) |
| ← required by | [2-adic chains and n-bit broadword chains](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/broadword-chain/) | (observed) | pf1a p.23 eq. (99) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Bytewise comparison (SWAR less-than flags)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/bytewise-comparison/) | (observed) | pf1a p.21 eq. (93) uses the median <xyz> ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Delta-swap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/delta-swap/) | (observed) | pf1a p.13 eq. (69) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Moody-Hollis bitwise maximal-clique algorithm](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/moody-hollis-maximal-cliques/) | (observed) | pf1a exercise 132 p.62 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Multilinear representation (Zhegalkin polynomial)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/multilinear-representation/) | (observed) | pf0b p.4 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc0b-ps-gz)) |
| ← specialised by | [Nim sum (bitwise exclusive or)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/nim-sum/) | (observed) | pf1a p.2 (x ^ y is called the nim sum) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Packing and unpacking of fields ('fractional precision')](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/packing-and-unpacking/) | (observed) | pf1a p.4 eq. (24) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Pixel algebra on bitmaps (one-pixel shifts and custering)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/pixel-algebra/) | (observed) | pf1a p.40 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Rightmost-bit operations (x & (x-1), x & -x and relatives)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/rightmost-bit-operations/) | (observed) | pf1a p.8 eqs. (33)-(35) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz)) |
| ← required by | [SWAR: SIMD within a register](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/swar/) | (observed) | pf1a p.19 eq. (89) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err1f1.textxt:71`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err1f1-textxt-71) | [v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v1f1/) | p. 82, line 6 | notation | A flag test uses the new bitwise AND symbol. | (observed) |
| [`err1f1.textxt:72`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err1f1-textxt-72) | [v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v1f1/) | p. 82, lines {\it142--144\/} of the program | notation | At program lines 142-144 the AND with #ff uses the new symbol. | (observed) |
| [`err1f1.textxt:74`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err1f1-textxt-74) | [v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v1f1/) | p. 83, line {\it158\/} of the program | notation | At program line 158 the AND with #ffffff uses the new symbol. | (observed) |
| [`err1f1.textxt:78`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err1f1-textxt-78) | [v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v1f1/) | p. 89, line {\it505\/} of the program | notation | At program line 505 the exception-flag OR uses the new symbol. | (observed) |
| [`err1f1.textxt:113`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err1f1-textxt-113) | [v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v1f1/) | p. 125, line 2 of answer 19 | notation | The bitwise AND in the ring-buffer address expression uses the new symbol. | (observed) |
| [`err1f1.textxt:21`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err1f1-textxt-21) | [v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v1f1/) | p. 10, lines $-17$ through $-4$ | notation | Sixteen occurrences of the bitwise AND and OR symbols are changed to new dedicated symbols. | (observed) |
| [`err1f1.textxt:22`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err1f1-textxt-22) | [v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v1f1/) | p. 11, near the top | notation | The formulas for MUX and SADD use the new bitwise symbols, and the sum in the SADD formula is rewritten with the one-bit count function nu. | (observed) |
| [`err1f1.textxt:24`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err1f1-textxt-24) | [v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v1f1/) | p. 12, near the top | notation | The MOR and MXOR formulas near the top of the page use the new OR symbols (four changes and three more in the matrix-product notation). | (observed) |
| [`err1f1.textxt:29`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err1f1-textxt-29) | [v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v1f1/) | p. 14, lines $-18$ through $-7$ | notation | Eight occurrences of the bitwise AND and OR symbols are changed to the new symbols. | (observed) |
| [`err1f1.textxt:32`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err1f1-textxt-32) | [v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v1f1/) | p. 19, line 5 | notation | The interrupt condition 'rK and rQ nonzero' uses the new bitwise AND symbol. | (observed) |
| [`err1f1.textxt:37`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err1f1-textxt-37) | [v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v1f1/) | p. 25, line $-2$ | notation | An exercise on set operations uses the new bitwise AND and OR symbols. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/crosswalk/pf1a-facets-second-reader/) | `research/crosswalk/pf1a-facets-second-reader/` | 5 observation | 5 |
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.2: AND, OR and XOR applied bitwise to integers (EDSAC collate, Manchester Mark I), the section's subject; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) General topics in the theory of algorithms | broader external class | (observed) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.2: AND, OR and XOR applied bitwise to integers (EDSAC collate, Manchester Mark I), the section's subject; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/acm-ccs-2012/) | `10010147.10010148.10010149.10010160` | related | (observed) | concept 'Computing methodologies → Symbolic and algebraic manipulation → Symbolic and algebraic algorithms → Boolean algebra algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.2: AND, OR and XOR applied bitwise to integers (EDSAC collate, Manchester Mark I), the section's subject; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: concept 'Computing methodologies → Symbolic and algebraic manipulation → Symbolic and algebraic algorithms → Boolean algebra algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/wikidata/) | [`Q879126`](https://www.wikidata.org/wiki/Q879126) | close match | (observed) | item Q879126 'bitwise operation', enwiki sitelink 'Bitwise operation', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.2: AND, OR and XOR applied bitwise to integers (EDSAC collate, Manchester Mark I), the section's subject; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Bitwise operation' is about Q879126 ('bitwise operation') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/wikipedia/) | [`en:Bitwise_operation`](https://en.wikipedia.org/wiki/Bitwise_operation) | close match | (observed) | 'Bitwise operation' is the enwiki sitelink of Q879126 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.2: AND, OR and XOR applied bitwise to integers (EDSAC collate, Manchester Mark I), the section's subject; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

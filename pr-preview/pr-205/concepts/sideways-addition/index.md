# Sideways addition nu x (population count)

> nu x, the number of 1 bits (population count), computed by the Gillies-Miller divide-and-conquer with magic masks and one multiplication, or by Wegner's loop for sparse words.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/sideways-addition/

Concept `sideways-addition`, type mathematical-object.

# Sideways addition nu x (population count)

nu x, the number of 1 bits (population count), computed by the Gillies-Miller divide-and-conquer with magic masks and one multiplication, or by Wegner's loop for sparse words.

- **Record**: `sideways-addition` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/sideways-addition.toml))
- **Type**: mathematical-object
- **Aliases**: nu, popcount, population count, Hamming weight, sideways sum

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1a/7.1.3/), p. 11 (draft pagination); observed): nu x = x_{n-1} + ... + x_1 + x_0, the number of 1 bits; for a bit set X it is |X| (pf1a p.11, eq. (59); 4.6.3-(7)). Recurrence nu 0 = 0, nu(2x) = nu x, nu(2x+1) = nu x + 1 (eq. (60)); rho x = 1 + nu(x-1) - nu x (eq. (61)).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz) p.11

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1a/7.1.3/), p. 11 (draft pagination); observed): Gillies-Miller method (Wilkes, Wheeler and Gill 1957, for EDSAC; Muller on ILLIAC I 1954), 64-bit form (eq. (62)): y = x - ((x \>\> 1) & mu0) (2-bit counts); y = (y & mu1) + ((y \>\> 2) & mu1) (4-bit counts); y = (y + (y \>\> 4)) & mu2 (byte counts); nu = ((a\*y) mod 2^64) \>\> 56 with a = (11111111)_256: the multiplication adds the eight bytes, which cannot overflow 8 bits. Divide and conquer in O(log n) steps.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz) p.11
- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1a/7.1.3/), p. 2 (draft pagination); observed): Sparse x: Wegner's loop nu += 1, y = y & (y-1) until y = 0 (eq. (63)), cost proportional to nu x; dense x: y = y | (y+1) counts zeros. Hardware: Ferranti Mark II/Mercury sideways-add instruction (p.2), MMIX SADD.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz) p.2

### Cost and measurements

- **data** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1a/7.1.3/), p. 11 (draft pagination); provisional): Executed: (62) Gillies-Miller with mu_{6,0..2} and the multiplier (11111111)_256, Wegner's loop (63), the dense-word loop y | (y+1) (counting zeros) and the identities (61) (rho x = 1 + nu(x-1) - nu x on test words; sum of rho k for k \<= n equals n - nu n for every n \<= 5000): all agree with the definition.
  Evidence: derived by fascicle-inventory--broadword-operative-readback; checked in [`research/inventory/broadword-operative-readback/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/broadword-operative-readback/data/readback-run.txt); second reading 2026-12-08 (reproduce-and-verify--pf1a-broadword-second-reader, independent code from the printed text; fasc1a.ps.gz fetched afresh, sha256 9c86bfde... checked): agrees: (62) and (63) as printed (pp.11-12), the dense loop and both identities (61) on 22000 words and n <= 5000 ([`research/verify/pf1a-broadword-second-reader/tools/check_a.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/tools/check_a.py), [`research/verify/pf1a-broadword-second-reader/data/check_a-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/data/check_a-output.txt))

### Limitations

- **limitation** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1a/7.1.3/), p. 27 (draft pagination); observed): Open (exercise 129, \[M46\], no answer printed): does sideways addition need Omega(log n) broadword steps? Parity nu x mod 2 and majority \[nu x \> n/2\] are open analogues (p.27; exercises 126-128).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz) p.27
- **limitation** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1a/7.1.3/), p. 33 (draft pagination); provisional): Not supplied by this draft: broadword rank and select (counting the 1s below a position, or locating the k-th 1). The only 'rank' material is preorder rank in the sideways-heap application (p.33-34) and the rank of a binary matrix (exercise 195, p.68); a full-text search of the repaired text layer finds no select operation. Prefix rank is immediate as nu(x & (2^k - 1)), but the draft does not discuss it.
  Evidence: full-text search of the pdftotext layer of [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz) by fascicle-inventory--broadword-operative-readback; second reading 2026-12-08 (reproduce-and-verify--pf1a-broadword-second-reader, independent code from the printed text; fasc1a.ps.gz fetched afresh, sha256 9c86bfde... checked): agrees: a text-layer search of the pinned draft for 'sele' (the c glyph is lost in the layer) and 'rank' finds select only in unrelated senses (pp.4, 80, 83, 85, index p.112) and rank only at pp.33-34 (preorder) and exercise 195 p.68 (plus index)

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/7.1.3/) |
| occurs | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0b/7.1.1/) |
| occurs | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/7.1.2/) |
| occurs | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf1b/7.1.4/) |
| occurs | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4a/7.2.1.6/) |
| occurs | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f1/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/magic-masks/) | (observed) | pf1a p.11 eq. (62) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz)) |
| → requires | [Rightmost-bit operations (x & (x-1), x & -x and relatives)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/rightmost-bit-operations/) | (observed) | pf1a p.12 eq. (63) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Full adder, half adder and sideways addition chains](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/full-adder/) | (observed) | pf0c p.12 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0c-ps-gz)) |
| ← required by | [Gosper's hack](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/gospers-hack/) | (observed) | pf1a answer 20 p.75 (nu y = nu x) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/magic-masks/) | (observed) | pf1a p.11 eq. (62) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Monotone Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/monotone-boolean-function/) | (observed) | pf4a p.20 eq. (43): nu(sigma) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Symmetric Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/symmetric-boolean-function/) | (observed) | pf0b p.31 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:455`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#all4a-pre-ps-gz-455) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/) | p. 825, new entry to follow the ruler function | index | A new entry for the sideways sum nu n, defined as a sum of bits of n, follows the ruler function in the index to notations. | (observed) |
| [`err1f1.textxt:22`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err1f1-textxt-22) | [v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v1f1/) | p. 11, near the top | notation | The formulas for MUX and SADD use the new bitwise symbols, and the sum in the SADD formula is rewritten with the one-bit count function nu. | (observed) |
| [`err4a.textxt:7`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4a-textxt-7) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/) | p. x, line $-3$ | math | The worked example of the nu, lambda, rho notation changes its argument from 10 to 18, giving nu=2, lambda=4, rho=1 (lambda was 3). | (observed) |
| [`err4b.textxt:6`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4b-textxt-6) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4b/) | p. x, line $-3$ | math | Changes the worked example of the nu, lambda and rho functions from the argument 10 to 18 (whose binary logarithm is 4 rather than 3); the old values were also correct, so this is an amelioration. | (observed) |
| [`err4f1.textxt:70`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f1-textxt-70) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f1/) | p. 157, replacement for lines 9--12 of answer 44 | program | Replaces four lines by a faster MMIX solution of J. Dallos that uses the built-in sideways-addition instruction. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/pf1a-facets-second-reader/) | `research/crosswalk/pf1a-facets-second-reader/` | 5 observation | 5 |
| [broadword-operative-readback](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/broadword-operative-readback/) | `research/inventory/broadword-operative-readback/` | 3 observation, 2 operation, 1 obstruction | 1 |
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |
| [pf1a-broadword-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/verify/pf1a-broadword-second-reader/) | `research/verify/pf1a-broadword-second-reader/` | 4 observation | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/oeis/) | [`A000120`](https://oeis.org/A000120) | exact match | (observed) | OEIS A000120 name 'Ones-counting sequence: number of 1's in binary expansion of n (or the binary weight of n).' read 2026-12-08 (oeis.org JSON); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.11: sideways addition nu x, the number of 1 bits, computed by divide and conquer; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: OEIS A000120 name read 2026-12-04: 'Ones-counting sequence: number of 1's in binary expansion of n (or the binary weight of n).'; match strength is a judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) General topics in the theory of algorithms | broader external class | (observed) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.11: sideways addition nu x, the number of 1 bits, computed by divide and conquer; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q5645805`](https://www.wikidata.org/wiki/Q5645805) | exact match | (observed) | item Q5645805 'Hamming weight', enwiki sitelink 'Hamming weight', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.11: sideways addition nu x, the number of 1 bits, computed by divide and conquer; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Hamming weight' is about Q5645805 ('Hamming weight') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:Hamming_weight`](https://en.wikipedia.org/wiki/Hamming_weight) | exact match | (observed) | 'Hamming weight' is the enwiki sitelink of Q5645805 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.11: sideways addition nu x, the number of 1 bits, computed by divide and conquer; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

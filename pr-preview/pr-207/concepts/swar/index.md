# SWAR: SIMD within a register

> SIMD within a register: arithmetic, averages and comparisons on all bytes of a word at once, with high-bit masks preventing carries from crossing fields.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/swar/

Concept `swar`, type technique.

# SWAR: SIMD within a register

SIMD within a register: arithmetic, averages and comparisons on all bytes of a word at once, with high-bit masks preventing carries from crossing fields.

- **Record**: `swar` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/swar.toml))
- **Type**: technique
- **Aliases**: SIMD within a register, multibyte techniques, parallel processing of subwords

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/7.1.3/), p. 19 (draft pagination); observed): Treat the bytes (or other subfields) of a word as independent synchronized processors (pf1a p.19-20; Lamport 1975, name by Fisher and Dietz 1999).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz) p.19-20

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/7.1.3/), p. 19 (draft pagination); observed): Bytewise addition mod 256 (eq. (87)): with h = #8080808080808080, z = (x ^ y) & h; z = ((x & ~h) + (y & ~h)) ^ z: add the low 7 bits of each byte without inter-byte carries, then fix the top bits by XOR. MMIX cost 6 (plus loads/store), against about 24 + 32 for eight separate byte adds. Subtraction similar (exercise 88).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz) p.19
- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/7.1.3/), p. 19 (draft pagination); observed): Bytewise average floor((x_j + y_j)/2) (eq. (88), Dietz): with l = #0101010101010101, z = ((x ^ y) & ~l) \>\> 1; z = (x & y) + z, based on x + y = (x ^ y) + ((x & y) \<\< 1) (eq. (89)); four MMIX instructions using MOR.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz) p.19
- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/7.1.3/), p. 21 (draft pagination); observed): Bytewise comparison t_j = 128\[x_j \< y_j\] (eq. (93)): 8 steps in the 2008 draft, t = h & ~\<x ybar z\> with z = (x | h) - (y & hbar); replaced in Volume 4A (change of 30 Jun 2016) by Juffa's 6-step t = ((xbar & y) + (((xbar xor y) \>\> 1) & hbar)) & h; details, max/min and the borrow test against a constant in bytewise-comparison. Turning a flag word t into the byte index j: j = table\[((a\*t) mod 2^64) \>\> 56\] with a = (2^56 - 1)/(2^7 - 1) (eq. (94)). Mixed-radix and modulo-m vector arithmetic in exercises 88-93, 100-104.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz) p.21 (read from a 150 dpi render), p.20; [all4a-pre.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-all4a-pre-ps-gz) p.10
- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/7.1.3/exercises/), p. 85 (draft pagination); observed): Bytewise subtraction mod 256 (answer 88): z = (x xor ybar) & h, then z = ((x | h) - (y & hbar)) xor z; setting the high bits of x first means no borrow leaves a byte.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz) answer 88 p.85 (read from a 150 dpi render)

### Results

- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/7.1.3/exercises/), p. 86 (draft pagination); observed): Rounding variants of (88): changing its second line to z = (x | y) - z gives ceil((x_j + y_j)/2) (answer 92, Warren, from x + y = ((x | y) \<\< 1) - (x xor y)); inserting z = z | ((x xor y) & l) before or after the second line rounds to odd, which is unbiased (answer 90). Subtraction analogue of (89): x - y = (x xor y) - ((xbar & y) \<\< 1), borrows instead of carries (answer 93).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz) answers 90, 92, 93 p.86

### Cost and measurements

- **data** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/7.1.3/), p. 19 (draft pagination); provisional): Ours: (87), (88), (89), answers 88, 90, 92 and 93 execute exactly over all 2^24 word pairs in a radix-16 three-field model, over all 65536 byte pairs at every byte position of 64-bit words with random context, and on 2\*10^5 random 64-bit pairs; the (94) multiplier a = #2040810204081 maps the 256 possible flag words to 256 distinct top bytes, so the 256-byte table is well defined.
  Evidence: [`research/inventory/swar-byte-comparison/tools/swar.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/swar-byte-comparison/tools/swar.py), 59 of 59 checks pass ([`research/inventory/swar-byte-comparison/data/swar-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/swar-byte-comparison/data/swar-run.txt)); second reading 2026-12-08 (reproduce-and-verify--pf1a-broadword-second-reader, independent code from the printed text; fasc1a.ps.gz fetched afresh, sha256 9c86bfde... checked): agrees: (87), (88), (89), answers 88, 90, 92 and 93 exact over all 2^24 pairs at b = 4, n = 3, all byte pairs at all 8 positions of 64-bit words and 2e5 random pairs; (94)'s a maps the 256 flag patterns to 256 distinct top bytes; formulas read on the pp.19-21 and p.86 renders ([`research/verify/pf1a-broadword-second-reader/tools/check_b.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/tools/check_b.c), [`research/verify/pf1a-broadword-second-reader/data/check_b-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/data/check_b-output.txt))

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Zero-byte test (Mycroft)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/zero-byte-test/) | (observed) | pf1a p.20 eqs. (90)-(92) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz)) |
| → applied-to | [Bytewise comparison (SWAR less-than flags)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/bytewise-comparison/) | (observed) | pf1a p.21 eq. (93) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz)) |
| → requires | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/bitwise-boolean-operations/) | (observed) | pf1a p.19 eq. (89) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Algorithm 7.1.3B (Binary logarithm, Brodal)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7-1-3b/) | (provisional) | judgement: step B4 is a field-parallel comparison (p.22); second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader), p.20, p.22: kept provisional: step B4 compares all d-bit fields at once, but the text does not call it SWAR; p.20 gives that name to the bytewise computations (87)-(89) |
| ← generalised by | [Broadword computing](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/broadword-computing/) | (provisional) | judgement: SWAR is the byte-field case of broadword thinking (pp.19-21); second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader), p.20, p.21: kept provisional: p.21 introduces 'broadword' for n-bit computation on wide words and p.20 names SWAR; neither page states one as a generalisation of the other |
| ← specialised by | [Bytewise comparison (SWAR less-than flags)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/bytewise-comparison/) | (observed) | pf1a p.21 eq. (93) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz)) |
| ← specialised by | [Zero-byte test (Mycroft)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/zero-byte-test/) | (observed) | pf1a p.20 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f1.textxt:77`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f1-textxt-77) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f1/) | p. 164, last lines of answer 91 | program | Changes the last instructions of the MMIX alpha-blend routine; the total for eight blends becomes 66 oops. | (observed) |
| [`err4f1.textxt:13`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f1-textxt-13) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f1/) | p. 19, new sentence for bottom line | bibliography | Adds a closing citation to R. B. Lee's 1996 IEEE Micro article on subword parallelism. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/pf1a-facets-second-reader/) | `research/crosswalk/pf1a-facets-second-reader/` | 5 observation | 5 |
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [swar-byte-comparison](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/swar-byte-comparison/) | `research/inventory/swar-byte-comparison/` | 1 counterexample, 1 theorem, 1 errata-candidate, 1 observation, 1 derivation, 1 next | 1 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |
| [pf1a-broadword-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/verify/pf1a-broadword-second-reader/) | `research/verify/pf1a-broadword-second-reader/` | 4 observation | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68W10`](https://zbmath.org/classification/?q=cc%3A68W10) Parallel algorithms in computer science | related | (observed) | code and label 'Parallel algorithms in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.20: 'SIMD Within A Register' (Fisher and Dietz): arithmetic on all bytes of a word at once; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Parallel algorithms in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/acm-ccs-2012/) | `10003752.10003809.10010170` | related | (observed) | concept 'Theory of computation → Design and analysis of algorithms → Parallel algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.20: 'SIMD Within A Register' (Fisher and Dietz): arithmetic on all bytes of a word at once; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: concept 'Theory of computation → Design and analysis of algorithms → Parallel algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q3460296`](https://www.wikidata.org/wiki/Q3460296) | exact match | (observed) | item Q3460296 'SWAR', enwiki sitelink 'SWAR', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.20: 'SIMD Within A Register' (Fisher and Dietz): arithmetic on all bytes of a word at once; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'SWAR' is about Q3460296 ('SWAR') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:SWAR`](https://en.wikipedia.org/wiki/SWAR) | exact match | (observed) | 'SWAR' is the enwiki sitelink of Q3460296 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.20: 'SIMD Within A Register' (Fisher and Dietz): arithmetic on all bytes of a word at once; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

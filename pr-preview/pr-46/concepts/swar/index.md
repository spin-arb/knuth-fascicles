# SWAR: SIMD within a register

> SIMD within a register: arithmetic, averages and comparisons on all bytes of a word at once, with high-bit masks preventing carries from crossing fields.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/concepts/swar/

Concept `swar`, type technique.

# SWAR: SIMD within a register

SIMD within a register: arithmetic, averages and comparisons on all bytes of a word at once, with high-bit masks preventing carries from crossing fields.

- **Record**: `swar` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/swar.toml))
- **Type**: technique
- **Aliases**: SIMD within a register, multibyte techniques, parallel processing of subwords

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/works/pf1a/7.1.3/), p. 19 (draft pagination); observed): Treat the bytes (or other subfields) of a word as independent synchronized processors (pf1a p.19-20; Lamport 1975, name by Fisher and Dietz 1999).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/sources/#src-fasc1a-ps-gz) p.19-20

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/works/pf1a/7.1.3/), p. 19 (draft pagination); observed): Bytewise addition mod 256 (eq. (87)): with h = #8080808080808080, z = (x ^ y) & h; z = ((x & ~h) + (y & ~h)) ^ z: add the low 7 bits of each byte without inter-byte carries, then fix the top bits by XOR. MMIX cost 6 (plus loads/store), against about 24 + 32 for eight separate byte adds. Subtraction similar (exercise 88).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/sources/#src-fasc1a-ps-gz) p.19
- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/works/pf1a/7.1.3/), p. 19 (draft pagination); observed): Bytewise average floor((x_j + y_j)/2) (eq. (88), Dietz): with l = #0101010101010101, z = ((x ^ y) & ~l) \>\> 1; z = (x & y) + z, based on x + y = (x ^ y) + ((x & y) \<\< 1) (eq. (89)); four MMIX instructions using MOR.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/sources/#src-fasc1a-ps-gz) p.19
- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/works/pf1a/7.1.3/), p. 21 (draft pagination); observed): Bytewise comparison t_j = 128\[x_j \< y_j\] in 8 steps, via the median \<x ~y z\> of x, ~y and an auxiliary word z formed from x | h and y & ~h (eq. (93); exercise 96); with y = l it reduces to (91). Turning a flag word t into the byte index j: j = table\[((a\*t) mod 2^64) \>\> 56\] with a = (2^56 - 1)/(2^7 - 1), or three shift-adds (eq. (94)). Mixed-radix and modulo-m vector arithmetic in exercises 88-93, 100-104.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/sources/#src-fasc1a-ps-gz) p.21, p.20

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Zero-byte test (Mycroft)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/concepts/zero-byte-test/) | (observed) | pf1a p.20 eqs. (90)-(92) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/sources/#src-fasc1a-ps-gz)) |
| → requires | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/concepts/bitwise-boolean-operations/) | (observed) | pf1a p.19 eq. (89) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Algorithm 7.1.3B (Binary logarithm, Brodal)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/concepts/algorithm-7-1-3b/) | (provisional) | judgement: step B4 is a field-parallel comparison (p.22) |
| ← generalised by | [Broadword computing](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/concepts/broadword-computing/) | (provisional) | judgement: SWAR is the byte-field case of broadword thinking (pp.19-21) |
| ← specialised by | [Zero-byte test (Mycroft)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/concepts/zero-byte-test/) | (observed) | pf1a p.20 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/classifications/msc2020/) | [`68W10`](https://zbmath.org/classification/?q=cc%3A68W10) | related | (provisional) | code and label 'Parallel algorithms in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/classifications/acm-ccs-2012/) | `10003752.10003809.10010170` | related | (provisional) | concept 'Theory of computation → Design and analysis of algorithms → Parallel algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/classifications/wikidata/) | [`Q3460296`](https://www.wikidata.org/wiki/Q3460296) | exact match | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'SWAR' is about Q3460296 ('SWAR') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-46/classifications/wikipedia/) | [`en:SWAR`](https://en.wikipedia.org/wiki/SWAR) | exact match | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

# Cyclic redundancy check (CRC-16) by MXOR

> The 16-bit CRC remainder modulo x^16 + x^15 + x^2 + 1 over GF(2), computed a byte at a time with a table or eight bytes at a time with two MXOR matrix products.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/concepts/cyclic-redundancy-check/

Concept `cyclic-redundancy-check`, type algorithm.

# Cyclic redundancy check (CRC-16) by MXOR

The 16-bit CRC remainder modulo x^16 + x^15 + x^2 + 1 over GF(2), computed a byte at a time with a table or eight bytes at a time with two MXOR matrix products.

- **Record**: `cyclic-redundancy-check` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/cyclic-redundancy-check.toml))
- **Type**: algorithm
- **Aliases**: CRC, cyclic redundancy check

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/works/pf1a/7.1.3/), p. 51 (draft pagination); observed): Problem (pf1a p.51): append a 16-bit check to n bytes alpha_{n-1}..alpha_0 so that common transmission errors are detected (Peterson and Brown 1961). Read each byte as a polynomial alpha(x) = a7 x^7 + ... + a0 over GF(2) (eq. (179)) and take beta = (alpha_{n-1}(x) x^(8(n-1)) + ... + alpha_0(x)) x^16 mod p(x) with p(x) = x^16 + x^15 + x^2 + 1, as in MP3 (eq. (180)).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/sources/#src-fasc1a-ps-gz) p.51

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/works/pf1a/7.1.3/), p. 51 (draft pagination); observed): Bytewise method (Perez 1983; cf. Algorithm 4.6.1D): beta_m = ((beta_{m+1} \<\< 8) & #ff00) ^ crc_table\[(beta_{m+1} \>\> 8) ^ alpha_m\] with a 256-entry table of alpha(x) x^16 mod p(x) (eq. (181)).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/sources/#src-fasc1a-ps-gz) p.51
- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/works/pf1a/7.1.3/), p. 2 (draft pagination); observed): Eight bytes at a time: find 8x8 GF(2) matrices A and B with alpha(x) x^64 = (alpha A)(x) + (alpha B)(x) x^-8 (mod p(x) and 2) (eq. (182)), pad to a multiple of 8 bytes, and iterate: u = t A, v = t B (two MXORs), then form the new t by XOR-combining the next octabyte with u, a byte-shifted v and the carried byte c, and keep c = v & #ff (eq. (183)); the CRC is (t x^16 + c x^8) mod p(x). Running time (mu + 10) n/8 + O(1) (exercise 213).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/sources/#src-fasc1a-ps-gz) p.2, p.51

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/works/pf1a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [MMIX MOR and MXOR (8x8 Boolean matrix multiplication)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/concepts/mor-mxor-instructions/) | (observed) | pf1a p.51 eq. (183) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [MMIX MOR and MXOR (8x8 Boolean matrix multiplication)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/concepts/mor-mxor-instructions/) | (observed) | pf1a p.51 eq. (183) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f1.textxt:23`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/errata/#err4f1-textxt-23) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/works/v4f1/) | p. 51, line 14 | math | Corrects the exponents and summation range in the displayed byte-at-a-time CRC reduction modulo p(x). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/classifications/msc2020/) | [`94B15`](https://zbmath.org/classification/?q=cc%3A94B15) Cyclic codes | related | (provisional) | code and label 'Cyclic codes' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/classifications/acm-ccs-2012/) | `10003033.10003083.10003095.10010752` | related | (provisional) | concept 'Networks → Network properties → Network reliability → Error detection and error correction' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/classifications/wikidata/) | [`Q245471`](https://www.wikidata.org/wiki/Q245471) | broader external class | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Cyclic redundancy check' is about Q245471 ('cyclic redundancy check') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/classifications/wikipedia/) | [`en:Cyclic_redundancy_check`](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) | broader external class | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

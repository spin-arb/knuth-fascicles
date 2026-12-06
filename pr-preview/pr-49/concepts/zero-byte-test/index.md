# Zero-byte test (Mycroft)

> Mycroft's three-operation test h & (x - l) & ~x for a zero byte in a word, with a four-operation exact variant that flags every zero byte.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/concepts/zero-byte-test/

Concept `zero-byte-test`, type technique.

# Zero-byte test (Mycroft)

Mycroft's three-operation test h & (x - l) & ~x for a zero byte in a word, with a four-operation exact variant that flags every zero byte.

- **Record**: `zero-byte-test` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/zero-byte-test.toml))
- **Type**: technique
- **Aliases**: haszero, Mycroft's trick, find zero byte

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/works/pf1a/7.1.3/), p. 20 (draft pagination); observed): Decide whether any byte of a word is zero, e.g. to find the end of a 0-terminated string 8 bytes at a time (pf1a p.20). With h = #80...80 and l = #01...01: t = h & (x - l) & ~x is zero iff every byte is nonzero (eq. (90), Mycroft 1987, three operations): for x_j != 0, (x_j - 1) & ~x_j = 2^(rho x_j) - 1 \< #80; for the rightmost zero byte the subtraction yields #ff there. rho t = 8j + 7 locates the rightmost zero byte, but t does not determine the leftmost (exercise 94).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/sources/#src-fasc1a-ps-gz) p.20

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/works/pf1a/7.1.3/), p. 20 (draft pagination); observed): Exact flags t_j = 128\[x_j = 0\] in four operations: t = h & ~(x | ((x | h) - l)) (eq. (91)); then lambda t = 8j + 7 gives the leftmost zero byte. Variants: search for byte value c by testing x ^ (cc...c)_256; replace l by c\*l (c \<= 128) to flag bytes less than c; byte-difference mask '\*' substitution example 'beaching'/'belching' (eq. (92)). MMIX 'BDIF t,l,x' does it in one instruction since 1 monus x_j = \[x_j = 0\].
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/sources/#src-fasc1a-ps-gz) p.20

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [SWAR: SIMD within a register](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/concepts/swar/) | (observed) | pf1a p.20 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/sources/#src-fasc1a-ps-gz)) |
| → requires | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/concepts/ruler-function/) | (observed) | pf1a p.20 (rho t = 8j + 7) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/sources/#src-fasc1a-ps-gz)) |
| → requires | [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/concepts/binary-logarithm-function/) | (observed) | pf1a p.20 (lambda t = 8j + 7) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/sources/#src-fasc1a-ps-gz)) |
| ← generalised by | [Bytewise comparison (SWAR less-than flags)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/concepts/bytewise-comparison/) | (observed) | pf1a p.21: (93) reduces to (91) when y = l ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [SWAR: SIMD within a register](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/concepts/swar/) | (observed) | pf1a p.20 eqs. (90)-(92) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) | broader external class | (provisional) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/classifications/msc2020/) | [`68P10`](https://zbmath.org/classification/?q=cc%3A68P10) | related | (provisional) | code and label 'Searching and sorting' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

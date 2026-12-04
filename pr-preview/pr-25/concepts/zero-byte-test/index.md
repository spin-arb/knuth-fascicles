# Zero-byte test (Mycroft)

> Mycroft's three-operation test h & (x - l) & ~x for a zero byte in a word, with a four-operation exact variant that flags every zero byte.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/zero-byte-test/

Concept `zero-byte-test`, type technique.

# Zero-byte test (Mycroft)

Mycroft's three-operation test h & (x - l) & ~x for a zero byte in a word, with a four-operation exact variant that flags every zero byte.

- **Record**: `zero-byte-test` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/zero-byte-test.toml))
- **Type**: technique
- **Aliases**: haszero, Mycroft's trick, find zero byte

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [SWAR: SIMD within a register](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/swar/) | (observed) | pf1a p.20 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |
| → requires | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/ruler-function/) | (observed) | pf1a p.20 (rho t = 8j + 7) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |
| → requires | [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/binary-logarithm-function/) | (observed) | pf1a p.20 (lambda t = 8j + 7) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [SWAR: SIMD within a register](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/swar/) | (observed) | pf1a p.20 eqs. (90)-(92) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) | broader external class | (provisional) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/msc2020/) | [`68P10`](https://zbmath.org/classification/?q=cc%3A68P10) | related | (provisional) | code and label 'Searching and sorting' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

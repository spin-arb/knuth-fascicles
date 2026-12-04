# Scattered accumulator arithmetic

> Adding numbers whose bits are scattered under a mask among unrelated bits, by filling the gaps with 1s so that carries jump them: ((z & chi) + (z' | ~chi)) & chi.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/scattered-accumulator/

Concept `scattered-accumulator`, type technique.

# Scattered accumulator arithmetic

Adding numbers whose bits are scattered under a mask among unrelated bits, by filling the gaps with 1s so that carries jump them: ((z & chi) + (z' | ~chi)) & chi.

- **Record**: `scattered-accumulator` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/scattered-accumulator.toml))
- **Type**: technique
- **Aliases**: masked addition, addition in scattered fields

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Submask and subcube enumeration](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/submask-enumeration/) | (observed) | pf1a p.18-19 eqs. (84)-(86) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |
| ← specialised by | [Submask and subcube enumeration](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/submask-enumeration/) | (observed) | pf1a p.18 (successor is y + 1 inside a scattered accumulator) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) | broader external class | (provisional) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

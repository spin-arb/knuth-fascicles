# Branchless computation

> Replacing unpredictable conditional branches by masks or conditional-set instructions, e.g. a merge loop with one branch instead of four.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/branchless-computation/

Concept `branchless-computation`, type technique.

# Branchless computation

Replacing unpredictable conditional branches by masks or conditional-set instructions, e.g. a merge loop with one branch instead of four.

- **Record**: `branchless-computation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/branchless-computation.toml))
- **Type**: technique
- **Aliases**: branch-free code, predication by masks

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/bitwise-boolean-operations/) | (observed) | pf1a p.49 eq. (174) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) | broader external class | (provisional) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/msc2020/) | [`68M07`](https://zbmath.org/classification/?q=cc%3A68M07) | related | (provisional) | code and label 'Mathematical problems of computer architecture' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

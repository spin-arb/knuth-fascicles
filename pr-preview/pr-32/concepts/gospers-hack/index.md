# Gosper's hack

> Seven operations giving the next larger integer with the same number of 1 bits, used to step through all m-element subsets of an n-set.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/gospers-hack/

Concept `gospers-hack`, type algorithm.

# Gosper's hack

Seven operations giving the next larger integer with the same number of 1 bits, used to step through all m-element subsets of an n-set.

- **Record**: `gospers-hack` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/gospers-hack.toml))
- **Type**: algorithm
- **Aliases**: HAKMEM 175, snoob, next combination bit trick

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Rightmost-bit operations (x & (x-1), x & -x and relatives)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/rightmost-bit-operations/) | (observed) | pf1a exercise 20 (u = x & -x) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| → requires | [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/sideways-addition/) | (observed) | pf1a answer 20 p.75 (nu y = nu x) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003627` | related | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Permutations and combinations' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) | related | (provisional) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

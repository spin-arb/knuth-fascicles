# Gosper's hack

> Seven operations giving the next larger integer with the same number of 1 bits, used to step through all m-element subsets of an n-set.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/concepts/gospers-hack/

Concept `gospers-hack`, type algorithm.

# Gosper's hack

Seven operations giving the next larger integer with the same number of 1 bits, used to step through all m-element subsets of an n-set.

- **Record**: `gospers-hack` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/gospers-hack.toml))
- **Type**: algorithm
- **Aliases**: HAKMEM 175, snoob, next combination bit trick

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/works/pf1a/) [§7.1.3, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/works/pf1a/7.1.3/exercises/), p. 54 (draft pagination); observed): Seven operations u = x & -x; v = x + u; y = v + (((v ^ x) / u) \>\> 2) map a positive integer x to the least y \> x with nu y = nu x (pf1a exercise 20 \[21\], p.54; answer 20, p.75). Use: generate all m-element subsets of an n-set (combinations), as bit patterns in increasing order. HAKMEM item 175 (MIT AI Memo 239, 1972); the text (p.4) credits it with opening eyes to fast nontrivial bitwise functions. Exercise 21 inverts it; exercise 22 asks for MMIX code without division.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/sources/#src-fasc1a-ps-gz) p.54, p.75, p.4

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/works/pf1a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Rightmost-bit operations (x & (x-1), x & -x and relatives)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/concepts/rightmost-bit-operations/) | (observed) | pf1a exercise 20 (u = x & -x) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/sources/#src-fasc1a-ps-gz)) |
| → requires | [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/concepts/sideways-addition/) | (observed) | pf1a answer 20 p.75 (nu y = nu x) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003627` | related | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Permutations and combinations' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | related | (provisional) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

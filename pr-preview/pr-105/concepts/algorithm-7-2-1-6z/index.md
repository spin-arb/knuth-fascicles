# Algorithm 7.2.1.6Z (Index codes of nested parentheses, answer 2)

> Answer to exercise 2 (after S. Zaks 1980): Algorithm P rewritten to produce the left-parenthesis indices z1...zn directly in the same order, with an easy case decrementing z_n.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/concepts/algorithm-7-2-1-6z/

Concept `algorithm-7-2-1-6z`, type algorithm.

# Algorithm 7.2.1.6Z (Index codes of nested parentheses, answer 2)

Answer to exercise 2 (after S. Zaks 1980): Algorithm P rewritten to produce the left-parenthesis indices z1...zn directly in the same order, with an easy case decrementing z_n.

- **Record**: `algorithm-7-2-1-6z` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-6z.toml))
- **Type**: algorithm
- **Aliases**: Algorithm Z (7.2.1.6, answer 2)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/works/pf4a/7.2.1.6/exercises/), p. 46 (draft pagination); observed): Visits all z1...zn with z_{k-1} \< z_k \< 2k (n \>= 2) in the order corresponding to Algorithm P.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/sources/#src-fasc4a-ps-gz) p.46; answer 2 p.46

### How it works

- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/works/pf4a/7.2.1.6/exercises/), p. 46 (draft pagination); observed): Start from z_k = 2k-1; easy case: decrement z_n when it exceeds z_{n-1}+1; otherwise reset a run of consecutive indices to their maximal values 2k-1 and decrement the first z_j that can move, stopping at j = 1.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/sources/#src-fasc4a-ps-gz) p.46; answer 2 p.46

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/works/pf4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → variant-of | [Algorithm 7.2.1.6P (Nested parentheses in lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/concepts/algorithm-7-2-1-6p/) | (observed) | pf4a exercise 2 p.31; answer 2 p.46 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/sources/#src-fasc4a-ps-gz)) |
| → solves | [Strings of nested parentheses and their encodings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/concepts/nested-parentheses/) | (observed) | pf4a answer 2 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (provisional) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003628` | broader external class | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Combinatorial algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

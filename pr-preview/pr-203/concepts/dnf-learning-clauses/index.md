# Learning a short DNF from examples by SAT

> Given points where a hidden Boolean function is 1 or 0, encode 'some DNF with at most M terms agrees with every point' as clauses over term-membership variables; a satisfying assignment is a consistent DNF (Kamath, Karmarkar, Ramakrishnan and Resende).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/dnf-learning-clauses/

Concept `dnf-learning-clauses`, type technique.

# Learning a short DNF from examples by SAT

Given points where a hidden Boolean function is 1 or 0, encode 'some DNF with at most M terms agrees with every point' as clauses over term-membership variables; a satisfying assignment is a consistent DNF (Kamath, Karmarkar, Ramakrishnan and Resende).

- **Record**: `dnf-learning-clauses` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/dnf-learning-clauses.toml))
- **Type**: technique
- **Aliases**: Boolean function learning by SAT

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 15 (draft pagination); observed): Variables p_ij = \[term i contains x_j\] and q_ij = \[term i contains ~x_j\] (eq. (28)) for M terms and N inputs, plus z_ik for term i at the k-th positive point. A positive point gives the clause z_1k v ... v z_Mk (29) and the binary clauses (30) forbidding term i, if true there, from holding a literal false at that point; a negative point gives, for each term, one clause of length N (31) requiring a literal false at that point.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.15

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 16 (draft pagination); observed): Table 2 (N = 20, 16 positive and 16 negative points) with M = 4 gives 1360 clauses of total length 3904 in 224 variables; the solver returns the 4-term DNF (27).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.16
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 16 (draft pagination); observed): If the hidden function really has at most M terms, about 100 random training points almost always recover it: typically 3942 clauses in 344 variables, about 100 megamems; one 100-point run gave a near miss (32) agreeing with f more than 97% of the time (exercise 59), and nine further points determine f uniquely (exercise 61).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.16

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 16 (draft pagination); observed): Consistency with 32 points is no evidence: Table 2 arose another way and (27) has no predictive value (exercise 53), because there are many more than 2^32 short DNFs on 20 variables.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.16

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 16 (draft pagination); observed): A. P. Kamath, N. K. Karmarkar, K. G. Ramakrishnan and M. G. C. Resende, Mathematical Programming 57 (1992), 215-238.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.16

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → reduces-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/satisfiability-problem/) | (observed) | pf6a pp.14-16 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| → requires | [Disjunctive and conjunctive normal forms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/boolean-normal-forms/) | (observed) | pf6a p.14: DNF ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf6a-sat-applications](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/pf6a-sat-applications/) | `research/inventory/pf6a-sat-applications/` | 5  | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68Q32`](https://zbmath.org/classification/?q=cc%3A68Q32) Computational learning theory | broader external class | (provisional) | code and label 'Computational learning theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68T05`](https://zbmath.org/classification/?q=cc%3A68T05) | related | (provisional) | code and label 'Learning and adaptive systems in artificial intelligence' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/acm-ccs-2012/) | `10003752.10010070.10010071.10010073` | broader external class | (provisional) | concept 'Theory of computation → Theory and algorithms for application domains → Machine learning theory → Boolean function learning' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched 2026-12-08, digest checked); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

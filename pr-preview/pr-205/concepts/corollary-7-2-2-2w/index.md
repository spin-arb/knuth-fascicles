# Corollary 7.2.2.2W (repeated random walks on 3SAT)

> K(4/3)^n independent runs of Algorithm P with N = 2n succeed on satisfiable ternary clauses with probability above 1 - e^(-K/2).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/corollary-7-2-2-2w/

Concept `corollary-7-2-2-2w`, type theorem.

# Corollary 7.2.2.2W (repeated random walks on 3SAT)

K(4/3)^n independent runs of Algorithm P with N = 2n succeed on satisfiable ternary clauses with probability above 1 - e^(-K/2).

- **Record**: `corollary-7-2-2-2w` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/corollary-7-2-2-2w.toml))
- **Type**: theorem
- **Aliases**: Corollary W (7.2.2.2)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/7.2.2.2/), p. 79 (draft pagination); observed): When Algorithm P is applied K(4/3)^n times with N = 2n to a satisfiable set of ternary clauses, its success probability exceeds 1 - e^(-K/2).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc6a-ps-gz) p.79
- **proof** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/7.2.2.2/), p. 79 (draft pagination); observed): Exercise 297 extracts more from eq. (129) than the proof of Theorem U does.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc6a-ps-gz) p.79

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/7.2.2.2/), p. 79 (draft pagination); observed): With K = 100, failure on a satisfiable instance has probability below 10^-21, so repeated failure is strong evidence of unsatisfiability.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc6a-ps-gz) p.79

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/7.2.2.2/) |
| defined | `v4f6:7.2.2.2:cor-W` (no unit record yet) |
| defined | `v4b:7.2.2.2:cor-W` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4b/7.2.2.2/) |
| defines (unit record) | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.2.2.2P (Satisfiability by random walk)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/algorithm-7-2-2-2p/) | (observed) | pf6a p.79 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc6a-ps-gz)) |
| → generalises | [Theorem 7.2.2.2U (random walk on satisfiable 3SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/theorem-7-2-2-2u/) | (provisional) | judgement: the corollary sharpens Theorem U's single-run bound into a bound for repeated runs (pf6a p.79) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | broader external class | (provisional) | code and label 'Analysis of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68W20`](https://zbmath.org/classification/?q=cc%3A68W20) Randomized algorithms | related | (provisional) | code and label 'Randomized algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/acm-ccs-2012/) | `10003752.10010061.10010065` | broader external class | (provisional) | concept 'Theory of computation → Randomness, geometry and discrete structures → Random walks and Markov chains' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

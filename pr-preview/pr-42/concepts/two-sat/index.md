# 2SAT

> Satisfiability with clauses of at most two literals: solvable through the implication digraph, with random threshold exactly one clause per variable.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/concepts/two-sat/

Concept `two-sat`, type problem.

# 2SAT

Satisfiability with clauses of at most two literals: solvable through the implication digraph, with random threshold exactly one clause per variable.

- **Record**: `two-sat` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/two-sat.toml))
- **Type**: problem
- **Aliases**: 2-satisfiability, 2-CNF satisfiability

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/works/pf6a/7.2.2.2/), p. 52 (draft pagination); observed): Instances of SAT all of whose clauses have two literals; every instance corresponds to an implication digraph on the literals.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/sources/#src-fasc6a-ps-gz) p.52

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/works/pf6a/7.2.2.2/), p. 52 (draft pagination); observed): Decided by strong components: satisfiable iff no variable shares a strong component with its complement (Theorem 7.1.1K).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/sources/#src-fasc6a-ps-gz) p.52
- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/works/pf6a/7.2.2.2/), p. 51 (draft pagination); observed): Random threshold alpha_2 = 1 (Theorem C).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/sources/#src-fasc6a-ps-gz) p.51

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/works/pf6a/7.2.2.2/), p. 49 (draft pagination); observed): Random 2SAT on n = 5 variables has expected stopping time 11.60 +- 3.04.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/sources/#src-fasc6a-ps-gz) p.49
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/works/pf6a/7.2.2.2/), p. 52 (draft pagination); observed): Fig. 47: with n = 100 the satisfaction probability stays non-negligible until roughly 180 clauses; the transition around n clauses sharpens for n = 10^4 and 10^6.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/sources/#src-fasc6a-ps-gz) p.52

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/works/pf6a/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/concepts/satisfiability-problem/) | (observed) | pf6a p.51 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/sources/#src-fasc6a-ps-gz)) |
| → requires | [Implication digraph of 2SAT clauses](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/concepts/implication-digraph/) | (observed) | pf6a p.52 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Implication digraph of 2SAT clauses](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/concepts/implication-digraph/) | (observed) | pf6a p.52 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/sources/#src-fasc6a-ps-gz)) |
| ← analysed by | [Theorem 7.2.2.2C (the 2SAT threshold is 1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/concepts/theorem-7-2-2-2c/) | (observed) | pf6a p.52 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) | broader external class | (provisional) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) | related | (provisional) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

# Theorem 7.2.2.2M (Moser-Tardos bound)

> Under Lovasz's local condition, Algorithm M resamples Aj at most theta_j/(1 - theta_j) times on average.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/theorem-7-2-2-2m/

Concept `theorem-7-2-2-2m`, type theorem.

# Theorem 7.2.2.2M (Moser-Tardos bound)

Under Lovasz's local condition, Algorithm M resamples Aj at most theta_j/(1 - theta_j) times on average.

- **Record**: `theorem-7-2-2-2m` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2-2m.toml))
- **Type**: theorem
- **Aliases**: Theorem M (7.2.2.2)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/7.2.2.2/), p. 83 (draft pagination); observed): If (133) holds with probabilities satisfying condition (134) of Theorem L, step M3 is performed for Aj at most theta_j/(1 - theta_j) times on average.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc6a-ps-gz) p.83
- **proof** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/7.2.2.2/), p. 83 (draft pagination); observed): A corollary of the trace analysis that leads to Theorem K (exercise 352).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc6a-ps-gz) p.83

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf6a/7.2.2.2/) |
| defined | `v4f6:7.2.2.2:thm-M` (no unit record yet) |
| defined | `v4b:7.2.2.2:thm-M` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4b/7.2.2.2/) |
| defines (unit record) | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.2.2.2M (Local resampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/algorithm-7-2-2-2m/) | (observed) | pf6a p.83 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc6a-ps-gz)) |
| → requires | [Theorem 7.2.2.2L (Lovasz's local condition)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/theorem-7-2-2-2l/) | (observed) | pf6a p.83 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc6a-ps-gz)) |
| ← generalised by | [Theorem 7.2.2.2K (Kolipaka-Szegedy bound for local resampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/theorem-7-2-2-2k/) | (observed) | pf6a p.83 (Theorem M is a corollary of this analysis, exercise 352) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | broader external class | (provisional) | code and label 'Analysis of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/msc2020/) | [`05D40`](https://zbmath.org/classification/?q=cc%3A05D40) Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.) | related | (provisional) | code and label 'Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/acm-ccs-2012/) | `10002950.10003648.10003671` | broader external class | (provisional) | concept 'Mathematics of computing → Probability and statistics → Probabilistic algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

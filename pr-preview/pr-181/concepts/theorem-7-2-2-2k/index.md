# Theorem 7.2.2.2K (Kolipaka-Szegedy bound for local resampling)

> Whenever p is in R(G), Algorithm M resamples each event a bounded expected number of times given by ratios of Mobius polynomials, at most m/slack in total.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/theorem-7-2-2-2k/

Concept `theorem-7-2-2-2k`, type theorem.

# Theorem 7.2.2.2K (Kolipaka-Szegedy bound for local resampling)

Whenever p is in R(G), Algorithm M resamples each event a bounded expected number of times given by ratios of Mobius polynomials, at most m/slack in total.

- **Record**: `theorem-7-2-2-2k` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2-2k.toml))
- **Type**: theorem
- **Aliases**: Theorem K (7.2.2.2), Kolipaka-Szegedy theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **assumption** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 90 (draft pagination); observed): Theorem F treats 1/M\*_G as a formal series; for p in R(G) it converges, with positive slack.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.90

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 90 (draft pagination); observed): If p is in R(G), Algorithm M resamples Xi_j at most E_j = p_j M_{G\\N\[j\]}(p1,...,pm)/M_G(p1,...,pm) times on average (eq. (152)); the expected total number of M3 steps is at most E1 + ... + Em \<= m/delta, delta the slack of p.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.90
- **proof** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 90 (draft pagination); observed): The extreme distribution maximizes each resampling count; its generating function is M_G(p1,...,pm)/M_G(p1,...,pj z,...,pm) (eq. (153)); differentiating at z = 1 gives (152) because the denominator's derivative is p_j M_{G\\N\[j\]}(p). The m/delta bound is exercise 355.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.90

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 90 (draft pagination); observed): K. Kolipaka and M. Szegedy, STOC 43 (2011), 235-243.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.90

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/) |
| defined | `v4f6:7.2.2.2:thm-K` (no unit record yet) |
| defined | `v4b:7.2.2.2:thm-K` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4b/7.2.2.2/) |
| defines (unit record) | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.2.2.2M (Local resampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/algorithm-7-2-2-2m/) | (observed) | pf6a p.90 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |
| → requires | [Theorem 7.2.2.2F (Cartier-Foata: the sum of all traces is 1/M_G)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/theorem-7-2-2-2f/) | (observed) | pf6a p.90 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |
| → generalises | [Theorem 7.2.2.2M (Moser-Tardos bound)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/theorem-7-2-2-2m/) | (observed) | pf6a p.83 (Theorem M is a corollary of this analysis, exercise 352) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | broader external class | (provisional) | code and label 'Analysis of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`05D40`](https://zbmath.org/classification/?q=cc%3A05D40) Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.) | related | (provisional) | code and label 'Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/acm-ccs-2012/) | `10002950.10003648.10003671` | broader external class | (provisional) | concept 'Mathematics of computing → Probability and statistics → Probabilistic algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

# Reluctant doubling (Luby-Sinclair-Zuckerman restart sequence)

> The sequence 1,1,2,1,1,2,4,... of powers of 2 used as a universal restart schedule for randomized algorithms with unknown best cutoff.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/reluctant-doubling/

Concept `reluctant-doubling`, type sequence.

# Reluctant doubling (Luby-Sinclair-Zuckerman restart sequence)

The sequence 1,1,2,1,1,2,4,... of powers of 2 used as a universal restart schedule for randomized algorithms with unknown best cutoff.

- **Record**: `reluctant-doubling` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/reluctant-doubling.toml))
- **Type**: sequence
- **Aliases**: Luby sequence, reluctant doubling sequence

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/7.2.2.2/), p. 80 (draft pagination); observed): S1, S2, ... = 1, 1, 2, 1, 1, 2, 4, 1, 1, 2, 1, 1, 2, 4, 8, 1, ... (eq. (130)); every term is a power of 2.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc6a-ps-gz) p.80

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/7.2.2.2/), p. 81 (draft pagination); observed): Run the randomized algorithm (e.g. Algorithm W) with N = cS1, cS2, cS3, ... until success, where c is a constant, ideally a best guess at the optimum cutoff N\*.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc6a-ps-gz) p.81

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/7.2.2.2/), p. 81 (draft pagination); observed): The expected running time X obtained this way exceeds the optimum by at most a factor O(log X) (exercise 308); other sequences share the property and are sometimes better (exercise 311).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc6a-ps-gz) p.81
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/7.2.2.2/), p. 81 (draft pagination); observed): S(n+1) = 2 S(n) if the value S(n) has already occurred an even number of times, otherwise S(n+1) = 1. Generator: (u1,v1) = (1,1); (u(n+1), v(n+1)) = (un & -un = vn ? (un + 1, 1) : (un, 2vn)) (eq. (131)), and S(n) = v(n); the pairs run (1,1), (2,1), (2,2), (3,1), (4,1), (4,2), (4,4), (5,1), ...
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc6a-ps-gz) p.81

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/7.2.2.2/), p. 77 (draft pagination); observed): The same sequence schedules the agility-threshold checks of literal flushing in Algorithm C (exercise 293).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc6a-ps-gz) p.77

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/7.2.2.2/), p. 80 (draft pagination); observed): M. Luby, A. Sinclair and D. Zuckerman, Information Proc. Letters 47 (1993), 173-180.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc6a-ps-gz) p.80

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/satisfiability-problem/) | (observed) | pf6a p.81 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc6a-ps-gz)) |
| → requires | [Literal flushing and restarts in CDCL](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/sat-restarts/) | (provisional) | judgement: the p.77 use inside the flushing schedule of Algorithm C ties it to the restart machinery recorded there |
| ← implemented by | [Algorithm 7.2.2.2W (WalkSAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/algorithm-7-2-2-2w/) | (provisional) | judgement: reluctant doubling is presented as the restart schedule for Algorithm W (pf6a p.80-81) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-satisfiability-monte-carlo](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/concepts-satisfiability-monte-carlo/) | `research/inventory/concepts-satisfiability-monte-carlo/` | 4 observation | 3 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/msc2020/) | [`68W20`](https://zbmath.org/classification/?q=cc%3A68W20) Randomized algorithms | broader external class | (provisional) | code and label 'Randomized algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | related | (provisional) | code and label 'Analysis of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/acm-ccs-2012/) | `10002950.10003648.10003671` | broader external class | (provisional) | concept 'Mathematics of computing → Probability and statistics → Probabilistic algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/oeis/) | [`A182105`](https://oeis.org/A182105) | exact match | (provisional) | OEIS A182105 read 2026-12-08 ([`research/inventory/concepts-satisfiability-monte-carlo/data/oeis-A182105.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability-monte-carlo/data/oeis-A182105.json)): data 1,1,2,1,1,2,4,1,1,2,1,1,2,4,8,...; its references cite TAOCP 7.2.2.2 eq. (130) (Fascicle 6 p.80; Volume 4B p.264) and Luby, Sinclair and Zuckerman (1993); the same terms as eq. (130) on pf6a p.80. Note: its reference to Pre-Fascicle 6A gives eq. (97), not (130) as printed in the pinned draft |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

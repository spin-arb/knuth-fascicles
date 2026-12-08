# Survey propagation

> A message-passing heuristic from statistical physics: clauses send literals 'surveys' of how urgently they need them true, literals answer with biases, and the resulting fields pick variables to fix.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/survey-propagation/

Concept `survey-propagation`, type technique.

# Survey propagation

A message-passing heuristic from statistical physics: clauses send literals 'surveys' of how urgently they need them true, literals answer with biases, and the resulting fields pick variables to fix.

- **Record**: `survey-propagation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/survey-propagation.toml))
- **Type**: technique
- **Aliases**: SP, survey propagation with reinforcement

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 90 (draft pagination); observed): Viewpoint of statistical mechanics: variables are spins, a SAT instance a distribution whose minimum-energy states satisfy the most clauses; variables and clauses form a bipartite network exchanging messages until it settles.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.90
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 91 (draft pagination); observed): A survey message eta_{C-\>l} in \[0,1\] says how urgently clause C needs literal l true (1: desperately; 0: not at all); initially random. Reinforcement messages eta_l (initially 0) act as an external force on each literal (the extension of Chavas, Furtlehner, Mezard and Zecchina and of Braunstein and Zecchina).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.91

### Results

- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 91 (draft pagination); observed): Flexibility coefficient of literal l: pi_l = (1 - eta_l) prod_{C containing l} (1 - eta_{C-\>l}) (eq. (154)). Example: v positive in A, B and negative in C with eta_v = eta_~v = 0 and all three surveys 2/3 gives pi_v = 1/9, pi_~v = 1/3.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.91
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 91 (draft pagination); observed): Field of variable v: p = (1 - pi_v) pi_~v / (pi_v + pi_~v - pi_v pi_~v), q = (1 - pi_~v) pi_v / (same), r = pi_v pi_~v / (same), with p + q + r = 1, the tendencies to be true, false or wild (\*) (eq. (155)). The example gives (8/11, 2/11, 1/11); with surveys 1/3 on A and B it gives (5/17, 8/17, 4/17). Fig. 51 draws lines of constant p - q; the field is undefined when pi_v = pi_~v = 0.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.91
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 92 (draft pagination); observed): Bias message from l to C: gamma_{l-\>C} = (1 - pi_~l) pi'_l / (pi_~l + (1 - pi_~l) pi'_l) with pi'_l = pi_l/(1 - eta_{C-\>l}) (eq. (156)); new surveys eta'_{C-\>l} = (prod_{l' in C} gamma_{l'-\>C}) / gamma_{l-\>C} (eq. (157); division by zero handled in exercise 359).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.92
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 92 (draft pagination); observed): Reinforcement update eta'_l = kappa (pi_~l monus pi_l) / (pi_l + pi_~l - pi_l pi_~l), where x monus y = max(x - y, 0) and kappa is a reinforcement parameter (eq. (158)); eta'_l \> 0 only if eta'_~l = 0.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.92

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 92 (draft pagination); observed): Table (159): a fixed point of the messages for the seven clauses of (7), whose only solutions are those listed on p.92; every solution of a satisfiable clause set yields a fixed point of (154), (156), (157) with eta_l = \[l is true in the solution\] (exercise 361).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.92

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 95 (draft pagination); observed): An extension of belief propagation in Bayesian networks (J. Pearl, 1988, Chapter 4) from {0,1} to the three values {0,1,\*}; analogous heuristics by H. A. Bethe and R. E. Peierls (Proc. Royal Society of London A150 (1935), 552-575) and R. G. Gallager (IRE Transactions IT-8 (1962), 21-28); see Mezard and Montanari, Information, Physics, and Computation (2009), Chapters 14-22.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.95
- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 90 (draft pagination); observed): Survey propagation: A. Braunstein, M. Mezard and R. Zecchina, Random Structures & Algorithms 27 (2005), 201-226; astonishingly good on random instances just below the satisfiability threshold.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.90

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/satisfiability-problem/) | (observed) | pf6a p.90-91 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |
| → applied-to | [Random k-SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/random-k-sat/) | (observed) | pf6a p.91 (random instances near the threshold) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |
| → requires | [Satisfiability threshold (phase transition of random k-SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/sat-threshold/) | (observed) | pf6a p.91 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.2S (Survey propagation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2s/) | (observed) | pf6a p.93 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-satisfiability-monte-carlo](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/concepts-satisfiability-monte-carlo/) | `research/inventory/concepts-satisfiability-monte-carlo/` | 4 observation | 3 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (provisional) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`82B44`](https://zbmath.org/classification/?q=cc%3A82B44) Disordered systems (random Ising models, random Schrödinger operators, etc.) in equilibrium statistical mechanics | related | (provisional) | code and label 'Disordered systems (random Ising models, random Schrödinger operators, etc.) in equilibrium statistical mechanics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`68T37`](https://zbmath.org/classification/?q=cc%3A68T37) Reasoning under uncertainty in the context of artificial intelligence | related | (provisional) | code and label 'Reasoning under uncertainty in the context of artificial intelligence' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/acm-ccs-2012/) | `10002950.10003648.10003670.10003674` | related | (provisional) | concept 'Mathematics of computing → Probability and statistics → Probabilistic reasoning algorithms → Loopy belief propagation' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | related | (provisional) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikidata/) | [`Q4060686`](https://www.wikidata.org/wiki/Q4060686) | broader external class | (provisional) | Wikidata Query Service 2026-12-08: enwiki article 'Belief propagation' is about Q4060686 ('belief propagation') ([`research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json)); match strength is a classification judgement: p.95 presents survey propagation as an extension of belief propagation; no item for survey propagation itself (the enwiki title 'Survey propagation' returned no item in the same query) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

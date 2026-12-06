# Master profile chart

> The n-cube on subsets of the variables, each edge X -> X+{x} weighted by the number of subfunctions (over all settings of X) that depend on x; every root-to-top path is a variable ordering and its weight plus 2 is that ordering's BDD size, so a least-weight path gives Bmin(f).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/concepts/master-profile-chart/

Concept `master-profile-chart`, type mathematical-object.

# Master profile chart

The n-cube on subsets of the variables, each edge X -> X+{x} weighted by the number of subfunctions (over all settings of X) that depend on x; every root-to-top path is a variable ordering and its weight plus 2 is that ordering's BDD size, so a least-weight path gives Bmin(f).

- **Record**: `master-profile-chart` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/master-profile-chart.toml))
- **Type**: mathematical-object
- **Aliases**: Bmin, Bmax, optimal variable ordering

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/works/pf1b/7.1.4/), p. 37 (draft pagination); observed): Bmin(f) and Bmax(f) are the least and greatest B(f^pi) over orderings pi. The chart has 2^n vertices (subsets of variables) and n 2^(n-1) edges; the weight from X to X + {x} counts distinct subfunctions, with X set to constants in all 2^|X| ways, that depend on x.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/sources/#src-fasc1b-ps-gz) p.37

### Results

- **theorem** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/works/pf1b/7.1.4/), p. 37 (draft pagination); observed): The path emptyset -\> {a1} -\> {a1, a2} -\> ... corresponds to the ordering with a1 first; its weight plus 2 (sinks) is B(f^pi). For (92) the single minimal path emptyset -\> {4} -\> {2,4} -\> {1,2,4} -\> all gives B = 6.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/sources/#src-fasc1b-ps-gz) p.37; recomputed by [`research/inventory/pf1b-bdd/tools/verify_numbers.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/tools/verify_numbers.py) (line 'B(f^pi), pi = (3,2,4,1)')

### Cost and measurements

- **cost** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/works/pf1b/7.1.4/), p. 38 (draft pagination); observed): The chart, though exponential, is far smaller than n!; for n up to about 25 it is computable and yields an optimum ordering (exercise 138, via the QDD and Algorithm E in its answer); partial exploration can find a least path (exercise 140); windows of 16 consecutive levels can be optimised (exercise 139). Finding the best ordering is NP-complete (exercise 137).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/sources/#src-fasc1b-ps-gz) p.38
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/works/pf1b/7.1.4/), p. 38 (draft pagination); observed): Hidden weighted bit, n = 25: Bmin = 2090 with ordering (3,5,...,17,25,24,...,18,16,...,2,1) and Bmax = 35,441.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/sources/#src-fasc1b-ps-gz) p.38
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/works/pf1b/7.1.4/), p. 43 (draft pagination); observed): USA independent sets: window optimisation of width 16 (34 windows, about 9.6 gigamems, exercise 139) improves sifting's 354 to 339 with ordering (110), unimprovable by sifting or by width-25 windows, so perhaps optimum; but ordering (111) is likewise locally unimprovable and has 606 nodes (p.44).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/sources/#src-fasc1b-ps-gz) p.43

### Examples

- **example** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/works/pf1b/7.1.4/), p. 37 (draft pagination); observed): Order sensitivity: the subset function (x1-bar OR x2) AND (x3-bar OR x4) AND ... (n even) has B = Bmin = n + 2, but organ-pipe order (pairing x1 with xn, x2 with x(n-1), ...) gives Bmax = 2^(n/2+1) (eqs. (100)-(101)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/sources/#src-fasc1b-ps-gz) p.37; recomputed by [`research/inventory/pf1b-bdd/tools/verify_numbers.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/tools/verify_numbers.py) (line 'B in organ-pipe order, n=8')

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/works/pf1b/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Profile and quasi-profile of a BDD](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/concepts/bdd-profile/) | (observed) | pf1b p.37 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/sources/#src-fasc1b-ps-gz)) |
| → analyses | [Binary decision diagram (BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/concepts/binary-decision-diagram/) | (observed) | pf1b p.37 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1b-bdd](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/research/inventory/pf1b-bdd/) | `research/inventory/pf1b-bdd/` | 9 observation, 4 next, 1 obstruction | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) Analysis of algorithms and problem complexity | related | (provisional) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (provisional) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-60/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.) | related | (provisional) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

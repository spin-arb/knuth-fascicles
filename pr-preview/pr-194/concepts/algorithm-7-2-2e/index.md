# Algorithm 7.2.2E (Estimated cost of backtrack)

> A single random root-to-leaf probe of a backtrack tree that returns S, an unbiased estimate of the tree's total cost: at each level it lists the d legal children, multiplies the running weight D by d, picks one child uniformly, and adds D times the next node's cost. It never backtracks.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/algorithm-7-2-2e/

Concept `algorithm-7-2-2e`, type algorithm.

# Algorithm 7.2.2E (Estimated cost of backtrack)

A single random root-to-leaf probe of a backtrack tree that returns S, an unbiased estimate of the tree's total cost: at each level it lists the d legal children, multiplies the running weight D by d, picks one child uniformly, and adds D times the next node's cost. It never backtracks.

- **Record**: `algorithm-7-2-2e` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2e.toml))
- **Type**: algorithm
- **Aliases**: Algorithm E, Knuth's estimator (algorithmic form)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/), p. 21 (draft pagination); observed): Input: domains Dk and cutoffs Pl as for Algorithm 7.2.2B, node costs c(x1...xl), and a source of uniform random integers. Output: a random S with E\[S\] = C(), the sum of c over all nodes of the backtrack tree.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz) p.21

### How it works

- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/), p. 21 (draft pagination); observed): Start with D = 1, S = 0 at level 1. At each level: add D \* c(current node) to S; stop if l \> n; otherwise collect all x in Dl with Pl(X1..Xl-1, x) into y0..yd-1; stop if d = 0; else set D \<- D\*d, Xl \<- yI for uniform I in {0..d-1}, update, and descend. Auxiliary array y needs size \>= max |Dk|.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz) p.21, steps E1-E5
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/), p. 22 (draft pagination); observed): Stopping rule (Diaconis-Chatterjee, via exercise MPR-124): with N independent estimates D(1..N), monitor QN = max D(k) / (D(1) + ... + D(N)) and stop sampling when QN is small; the usual error bars MN +- sqrt(VN/N) with VN the sample variance are also reported.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz) pp.22-23
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/), p. 21 (draft pagination); observed): Refinements: the child choice in step E5 need not be uniform (exercise 54; importance sampling); improved estimators are deferred to Section 7.2.2.9.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz) p.21
- **invariant** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/), p. 21 (draft pagination); observed): At step E2, P(l-1)(X1,...,X(l-1)) holds and D = d1 d2 ... d(l-1), the reciprocal of the probability of having reached the current node.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz) pp.20-21

### Results

- **formula** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/), p. 21 (draft pagination); observed): Counting solutions: if the probe never dead-ends (never d = 0 before a solution), the final D has expectation equal to the number of solutions, since each solution is reached with probability 1/D. Expectation of l\*D at termination gives the total length of all solutions (any additive property can be estimated the same way).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz) pp.21, 23

### Cost and measurements

- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/), p. 20 (draft pagination); observed): Distribution of the tree-size estimate: 8 queens min 489, mean 2057, max 7409, standard deviation sqrt(1146640) ~ 1071; 16 queens min 2,597,105, mean 1,141,190,303, max 131,048,318,769, deviation ~ 1.234e9. Ten 16-queens probes averaged 1.195 billion; a thousand 64-queens probes suggest about 3e65 nodes.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz) p.20 (exercise 53 for the 8-queens study)

### Examples

- **example** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/), p. 19 (draft pagination); observed): 8 queens by hand, using random bits of pi, e, phi, gamma: four probes (Fig. 69) estimate the tree size as 2129, 2689, 1489, 2609 against the true 2057. Exactly 10, 20, 13 and 13 bits were consumed; non-power-of-two degrees use the rejection method of 3.4.1.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz) pp.18-20, Fig. 69
- **example** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/), p. 22 (draft pagination); observed): Corner-to-corner simple king paths on 8x8 (probe never moves so as to disconnect from the goal): a single probe gives D = 1^2 2^4 3^4 4^10 5^9 6^6 7^1 ~ 8.7e20; 10,000 probes settle near 5e25 with total length (2.66 +- .14)e27, average length ~ 53. Exact ZDD values: 50,819,542,770,311,581,606,906,543 paths, total length 2,700,911,171,651,251,701,712,099,831 (average ~ 53.15). Knight paths: estimated (8.6 +- 1.2)e19.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz) pp.22-23, Fig. 70

### Limitations

- **limitation** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/), p. 21 (draft pagination); observed): Unbiased but possibly wildly dispersed: for Pl = 'x1 \> ... \> xl' on domains {1..n} the tree is the binomial tree Tn with 2^n nodes, yet S is almost always below e^((ln n)^2 ln ln n) and the probe's final level averages H(n+1); for n = 100, P(l \>= 20 at termination) ~ 2.7e-9 while most nodes lie near level 51 (exercise 52). Quantities concentrated on rare deep paths, such as the number of maximum-length (63-move) king paths, 2,811,002,302,704,446,996,926, are not estimated well without additional heuristics.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz) pp.21, 23

## Where it is treated

| How | Section |
|---|---|
| defined | `pf5b:7.2.2:alg-E` (no unit record yet) |
| defined | `v4f5:7.2.2:alg-E` (no unit record yet) |
| defined | `v4b:7.2.2:alg-E` (no unit record yet) |
| occurs | pf9c [§7.2.2.9 Estimating backtrack costs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf9c/7.2.2.9/) |
| defines (unit record) | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/) |
| defines (unit record) | v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4b/7.2.2/) |
| defines (unit record) | v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f5/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/backtrack-cost-estimation/) | (observed) | pf5b:7.2.2 p.21 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz)) |
| → requires | [Theorem 7.2.2E and Corollary 7.2.2E (unbiased Monte Carlo cost of a backtrack tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/theorem-7-2-2e/) | (observed) | pf5b:7.2.2 pp.20-21: E(S) = C() is Theorem E ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz)) |
| → variant-of | [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/algorithm-7-2-2b/) | (observed) | pf5b:7.2.2 p.21: looks like Algorithm B but never backtracks ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz)) |
| → attributed-to | `person:donald-e-knuth` (no concept record yet) | (observed) | pf5b:7.2.2 p.26: Hall and Knuth (1965), Knuth Math. Comp. 29 (1975) 121-136 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz)) |
| ← has variant | [Algorithm 7.2.2.9P (Path sampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/algorithm-7-2-2-9p/) | (observed) | pf9c:7.2.2.9 p.2: Algorithm 7.2.2E 'slightly reformulated' ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc9c-ps-gz)) |
| ← analysed by | [Theorem 7.2.2E and Corollary 7.2.2E (unbiased Monte Carlo cost of a backtrack tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/theorem-7-2-2e/) | (observed) | pf5b:7.2.2 p.21: E(S) is the true cost ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4b.textxt:22`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/errata/#err4b-textxt-22) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4b/) | p. 49, first line of step E5 | algorithm | Reorders step E5 so that D is multiplied by d before the test for termination when d = 0. | (observed) |
| [`err4b.textxt:23`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/errata/#err4b-textxt-23) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4b/) | p. 49, replacement for the final six lines | new-text | Rewrites the last six lines of the discussion of Algorithm E: the expected final D equals the number of solutions because each is reached with probability 1/D, and step E2 may terminate successfully before l exceeds n. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/concepts-backtracking/) | `research/inventory/concepts-backtracking/` | 2 observation, 1 operation, 1 obstruction, 1 conjecture | – |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`65C05`](https://zbmath.org/classification/?q=cc%3A65C05) Monte Carlo methods | broader external class | (observed) | MSC2020 'Monte Carlo methods'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`68W20`](https://zbmath.org/classification/?q=cc%3A68W20) Randomized algorithms | broader external class | (observed) | MSC2020 'Randomized algorithms'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/oeis/) | [`A140518`](https://oeis.org/A140518) | related | (observed) | a(8) = 50819542770311581606906543 equals the exact 8x8 king-path count of pf5b p.23; entry pinned in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (oeis) |

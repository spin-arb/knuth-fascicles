# Algorithm 7.2.2E (Estimated cost of backtrack)

> A single random root-to-leaf probe of a backtrack tree that returns S, an unbiased estimate of the tree's total cost: at each level it lists the d legal children, multiplies the running weight D by d, picks one child uniformly, and adds D times the next node's cost. It never backtracks.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2e/

Concept `algorithm-7-2-2e`, type algorithm.

# Algorithm 7.2.2E (Estimated cost of backtrack)

A single random root-to-leaf probe of a backtrack tree that returns S, an unbiased estimate of the tree's total cost: at each level it lists the d legal children, multiplies the running weight D by d, picks one child uniformly, and adds D times the next node's cost. It never backtracks.

- **Record**: `algorithm-7-2-2e` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2e.toml))
- **Type**: algorithm
- **Aliases**: Algorithm E, Knuth's estimator (algorithmic form)

## Where it is treated

| How | Section |
|---|---|
| defined | `pf5b:7.2.2:alg-E` (no unit record yet) |
| defines (unit record) | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/backtrack-cost-estimation/) | (observed) | pf5b:7.2.2 p.21 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → requires | [Theorem 7.2.2E and Corollary 7.2.2E (unbiased Monte Carlo cost of a backtrack tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/theorem-7-2-2e/) | (observed) | pf5b:7.2.2 pp.20-21: E(S) = C() is Theorem E ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → variant-of | [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2b/) | (observed) | pf5b:7.2.2 p.21: looks like Algorithm B but never backtracks ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → attributed-to | `person:donald-e-knuth` (no concept record yet) | (observed) | pf5b:7.2.2 p.26: Hall and Knuth (1965), Knuth Math. Comp. 29 (1975) 121-136 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← analysed by | [Theorem 7.2.2E and Corollary 7.2.2E (unbiased Monte Carlo cost of a backtrack tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/theorem-7-2-2e/) | (observed) | pf5b:7.2.2 p.21: E(S) is the true cost ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`65C05`](https://zbmath.org/classification/?q=cc%3A65C05) | broader external class | (observed) | MSC2020 'Monte Carlo methods'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`68W20`](https://zbmath.org/classification/?q=cc%3A68W20) | broader external class | (observed) | MSC2020 'Randomized algorithms'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/oeis/) | [`A140518`](https://oeis.org/A140518) | related | (observed) | a(8) = 50819542770311581606906543 equals the exact 8x8 king-path count of pf5b p.23; entry pinned in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (oeis) |

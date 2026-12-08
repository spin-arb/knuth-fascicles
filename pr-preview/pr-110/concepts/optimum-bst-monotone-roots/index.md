# Monotone roots and the quadratic optimum-search-tree bound

> Adjacent interval optima bound the next optimum root, so the total number of candidate roots telescopes to O(n^2). The general sufficient-condition theorem uses interval monotonicity and the quadrangle inequality.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/concepts/optimum-bst-monotone-roots/

Concept `optimum-bst-monotone-roots`, type theorem.

# Monotone roots and the quadratic optimum-search-tree bound

Adjacent interval optima bound the next optimum root, so the total number of candidate roots telescopes to O(n^2). The general sufficient-condition theorem uses interval monotonicity and the quadrangle inequality.

- **Record**: `optimum-bst-monotone-roots` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/optimum-bst-monotone-roots.toml))
- **Type**: theorem
- **Aliases**: Knuth optimization, Knuth-Yao speedup

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **assumption** (`unknown`; provisional): The speedup needs the root inequalities, not merely an interval recurrence. In the general split recurrence D(i,j)=min_{i\<=k\<j}(D(i,k)+D(k+1,j)+C(i,j)), sufficient conditions are D(i,i)=0, C(b,c)\<=C(a,d), and C(a,c)+C(b,d)\<=C(a,d)+C(b,c) for a\<=b\<=c\<=d.
  Evidence: [cp-knuth-optimization.md](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/sources/#src-cp-knuth-optimization-md), Conditions / Algorithm / Complexity / On practice / Proof of correctness Conditions and Proof of correctness (base-cost assumption stated in the proof)

### Results

- **theorem** (`unknown`; provisional): For optimum binary search tree interval costs with nonnegative key weights, choose R(i,j) consistently as the largest minimizing root. Then R(i,j-1)\<=R(i,j)\<=R(i+1,j) for i\<j. This is a secondary-source assertion, with independent finite checks; the consulted textbook item sheet does not establish its TAOCP theorem number.
  Evidence: [cp-knuth-optimization.md](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/sources/#src-cp-knuth-optimization-md), Conditions / Algorithm / Complexity / On practice / Proof of correctness Conditions defines the largest minimizer; On practice explicitly names the optimum-BST application; [`research/inventory/v3-optimum-bst/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v3-optimum-bst/check.py) and check-results.json (independent finite computation)
- **proof** (`unknown`; provisional): For that general split recurrence, induction on interval span passes the quadrangle inequality from C to D. Applying it to two candidate splits p\<=q shows that if q is at least as good as p on \[i,j-1\], extending the right endpoint cannot make p strictly better. Choosing the largest minimizer yields the lower root bound; the symmetric argument yields the upper bound.
  Evidence: [cp-knuth-optimization.md](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/sources/#src-cp-knuth-optimization-md), Conditions / Algorithm / Complexity / On practice / Proof of correctness Proof of correctness; this paragraph concerns the general split recurrence
- **proof** (`unknown`; provisional): For the successful-search recurrence, E(a,c)+E(b,d)\<=E(a,d)+E(b,c) when a\<=b\<=c+1\<=d+1. At an empty overlap, pruning an optimum tree to the two key intervals cannot increase cost. Otherwise induct on the outer interval, choosing roots of the outer and inner intervals; the four relative-root cases reduce to shorter quadrangle inequalities and interval-weight monotonicity or cancellation.
  Evidence: [`research/inventory/v3-optimum-bst/monotonicity-proof.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v3-optimum-bst/monotonicity-proof.md), Quadrangle inequality; independent derivation, not Knuth’s printed proof
- **proof** (`unknown`; provisional): Let B_r(i,j)=E(i,r-1)+E(r+1,j). The quadrangle inequality makes B_p-B_q nondecreasing when the right endpoint is extended for p\<q, yielding the lower root bound. Extending left gives the symmetric comparison; for p greater than the largest old optimum q, the old cost difference is strictly positive, excluding p and yielding the upper bound. Hence the largest-root convention handles zero-weight ties as well.
  Evidence: [`research/inventory/v3-optimum-bst/monotonicity-proof.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v3-optimum-bst/monotonicity-proof.md), Largest roots are monotone; independent derivation

### Cost and measurements

- **cost** (`unknown`; provisional): For fixed length l\>=2, put m=n-l+1. The number of candidates is sum_{i=1}^m (R(i+1,i+l-1)-R(i,i+l-2)+1) = R(m+1,n)-R(1,l-1)+m = O(n). Interior terms cancel because both root terms lie on the previous interval-length diagonal. Summing the n length layers gives O(n^2) arithmetic operations.
  Evidence: [cp-knuth-optimization.md](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/sources/#src-cp-knuth-optimization-md), Conditions / Algorithm / Complexity / On practice / Proof of correctness Complexity; the displayed per-diagonal indexing is a direct derivation

### Examples

- **example** (`unknown`; provisional): When all weights vanish, every root minimizes the cost. Unrelated tie choices can break monotonicity: on three keys, choosing R(1,2)=2 and R(1,3)=1 violates the lower bound. A fixed largest-root rule gives R(i,j)=j and avoids this ambiguity.
  Evidence: [`research/inventory/v3-optimum-bst/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v3-optimum-bst/check.py) and check-results.json (independent finite computation); direct zero-cost counterexample to arbitrary tie selection

### Limitations

- **limitation** (`unknown`; provisional): The general split recurrence retains both sides of a split, whereas a binary-search-tree recurrence removes its root key. Their indices and base cases are not interchangeable. The source names optimum BSTs as an application but does not supply the full specialization proof; the two preceding statements provide an independently derived specialization, without identifying it with the printed TAOCP proof.
  Evidence: [cp-knuth-optimization.md](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/sources/#src-cp-knuth-optimization-md), Conditions / Algorithm / Complexity / On practice / Proof of correctness On practice; [`research/inventory/v3-optimum-bst/monotonicity-proof.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v3-optimum-bst/monotonicity-proof.md)
- **limitation** (`unknown`; provisional): The executable oracle checked all 1,093 weight vectors with n=0..6 and wi in {0,1,2}: 107,725 complete-tree scores and 19,956 interval roots. Cubic and restricted dynamic programs agreed everywhere. This finite check does not prove the theorem for arbitrary real weights or arbitrary n.
  Evidence: [`research/inventory/v3-optimum-bst/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v3-optimum-bst/check.py) and check-results.json (independent finite computation)

## Where it is treated

No locations recorded yet.

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Interval dynamic programming for optimum binary search trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/concepts/optimum-bst-dynamic-programming/) | (provisional) | [cp-knuth-optimization.md](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/sources/#src-cp-knuth-optimization-md), Conditions / Algorithm / Complexity / On practice / Proof of correctness |
| → applied-to | [Weighted binary search tree optimization](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/concepts/optimum-binary-search-tree/) | (provisional) | [cp-knuth-optimization.md](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/sources/#src-cp-knuth-optimization-md), Conditions / Algorithm / Complexity / On practice / Proof of correctness |
| ← uses (from) | [Interval dynamic programming for optimum binary search trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/concepts/optimum-bst-dynamic-programming/) | (provisional) | [cp-knuth-optimization.md](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/sources/#src-cp-knuth-optimization-md), Conditions / Algorithm / Complexity / On practice / Proof of correctness |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [Optimum binary search trees: bounded investigation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/research/inventory/v3-optimum-bst/) | `research/inventory/v3-optimum-bst/` | 2 observation, 2 operation, 1 obstruction | – |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | related | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv); label verified in the pinned authority extract; mapping is a judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/classifications/msc2020/) | [`68P10`](https://zbmath.org/classification/?q=cc%3A68P10) Searching and sorting | related | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv); label verified in the pinned authority extract; mapping is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.

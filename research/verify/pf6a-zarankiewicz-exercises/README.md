# reproduce-and-verify--pf6a-zarankiewicz-exercises

Append-only investigation record. Acquired 2026-12-09 02:27Z (session `7cb062d2cace`) under run `20261209T021829Z-73f632`: `take one` with preference for independent verification of #210 and nearby numerical results in Fascicle 6. Because PR #210's second-reader audit (`reproduce-and-verify--zarankiewicz-table-5-second-reader`) was already held by another peer, this investigation takes the distinct companion numerical exercises immediately adjacent to Table 5 in Section 7.2.2.2 (`pf6a` exercises 447–451 and 497, plus `err4f6.textxt` line 1430 on answer 448).

Mechanisms: `verify:pf6a:ex-447`, `verify:pf6a:ex-448`, `verify:pf6a:ex-449`, `verify:pf6a:ex-450`, `verify:pf6a:ex-451`, `verify:pf6a:ex-497`, `verify:err4f6:ex-448`.

## Pinned Sources

- **pf6a**, `fasc6a.ps.gz` (`sources/registry.tsv`: SHA-256 `a200492143d9717988041b83cbc1ceab9ee837d8c8f2e393b91d9dbe9e634cbf`, re-fetched 2026-12-09 02:23Z, digest matched), Section 7.2.2.2, draft dated 23 September 2015:
  - Text pp. 106–107 (PDF pp. 114–115): equations `(184)`–`(186)`, Table 5.
  - Exercises p. 176 (447–451) and p. 183 (497).
  - Answers pp. 274–275 (PDF pp. 282–283: answers 447–451, figures and 9 matrices) and p. 284 (PDF p. 292: answer 497).
- **err4f6.textxt** (vendored `sources/knuth/errata/err4f6.textxt`, SHA-256 `150809ff5caee54008a0a52523130b723ec1fdea7fe5cb8259b2a8349c4a8bfa`), lines 1430–1433 (`\amendpage 4f6.274 end of answer 448 (19.08.17)`): Horsley's formula `Z(m,n) = 3n + floor(1 - m/14)`.
- **reproduce-and-verify--zarankiewicz-table-5** (`51913f976110d9c44030c1058b8147cc8bf378a7`, provenance only; no code reused from it).

## Frozen rule and budget (frozen 2026-12-09 02:30Z, before any computation)

- **Claims to settle (15 sub-claims across 6 exercises + 1 erratum):**
  1. `447.clause-count`: Number of 6-cycle clauses in answer 447 equals $m^{\underline 3} n^{\underline 3}/3!$.
  2. `447.printed-graph`: The 19-edge graph illustrated in answer 447 (p. 274) is a subgraph of $K_{8,8}$ with 19 edges and girth $\ge 8$.
  3. `447.upper-bound`: No subgraph of $K_{8,8}$ with 20 edges has girth $\ge 8$.
  4. `448.odd-sts`: When $m$ is odd and $n = m(m-1)/6$, $Z(m,n) = 3n + 1$ (proof + explicit STS witnesses for $m \in \{3,7,9,13,15\}$).
  5. `448.even-horsley`: When $m$ is even and $\binom{m}{2} = 3n$, Horsley's formula $Z(m,n) = 3n + \lfloor 1 - m/14 \rfloor$ (`err4f6.textxt:1430`): general proof of upper bound plus exact witnesses/verification for $m \in \{4, 6, 10, 12, 16\}$ (including $(16, 40)$, beyond Table 5).
  6. `449.printed-matrices`: All 9 printed $n \times n$ matrices ($8 \le n \le 16$) on p. 274 are quad-free, achieve $Z(n,n)-1$ ones, and satisfy `(185)` and `(186)`.
  7. `449.symmetric-claims`: For each $n \in \{8,\dots,16\}$, certify existence or impossibility of a symmetric ($x_{ij}=x_{ji}$) maximum quad-free matrix obeying `(185)`–`(186)` (Knuth claims impossible for $n = 9, 12, 13$, and also for $n = 15, 16$ with five 1s in the top row; possible otherwise). Also determine existence without `(185)`–`(186)` to isolate what is due to symmetry breaking.
  8. `449.projective-plane`: Verify $n = 13$ printed matrix is an incidence matrix of $PG(2,3)$ with $m = n = q^2+q+1 = 13$ and $Z(13,13) = (q+1)n + 1 = 53$.
  9. `450.unary-clause`: Check the printed statement "add the unary clause $(\bar x_{15})$ to the others; this problem is rapidly found to be unsatisfiable, hence no line has more than 4 points" against `(184)`–`(186)` and $\sum x_{ij} \ge 34$, testing both $(\bar x_{15})$ and $(x_{15})$.
  10. `450.no-5-line`: Certify without a SAT solver that no $10 \times 10$ quad-free matrix with 34 ones has a row or column of weight $\ge 5$ or $\le 2$ (including certifying $Z(9,10)=32$).
  11. `450.uniqueness`: Certify both Knuth's combinatorial deduction and by exhaustive enumeration that all $10 \times 10$ quad-free matrices with 34 ones lie in a single $S_{10} \times S_{10}$ isomorphism class.
  12. `451.printed-boards`: Extract both printed $10 \times 10$ 3-colored boards on p. 275 directly from `fasc6a.ps` and verify they avoid monochromatic rectangles with distributions $\{34,34,32\}$ and $\{33,33,33\}$ (with one cell deleted).
  13. `451.no-34-33-33`: Certify without a SAT solver that after fixing the unique 34-cell color class, no 2-coloring of the remaining 66 cells avoiding 0-quads and 1-quads has odd class size (ruling out $\{34,33,33\}$).
  14. `451.any-square-removed`: Certify that removing any single cell of $10 \times 10$ admits a $\{33,33,33\}$ nonchromatic-rectangle 3-coloring.
  15. `497.total-and-gf` and `497.polya`: Independently compute the exact generating function $\sum_{r=0}^{64} a_r z^r$ of all $8 \times 8$ binary matrices with nondecreasing rows and columns (exact DP, verified against brute force for $n \le 4$ and against an independent transposed/row-wise DP), verify every printed integer in answer 497 (`818,230,288,201`, $a_0..a_4$, $a_{24}, a_{25}, a_{39}, a_{40}$, $a_{60}..a_{64}$), and independently compute the Pólya/Burnside count (`14,685,630,688`) with OEIS cross-check.

- **Independent method & certification policy:**
  - Every primary verification is implemented from scratch in standalone Python/C without using external SAT solvers or BDD libraries.
  - Every verdict records its certification standing: `certified-algebraic`, `certified-witness` (independent direct check), `certified-exhaustive` (complete solver-free backtrack or exact DP with soundness/completeness argument and cross-check), or `solver-dependent` (used only if an exhaustive solver-free check exceeds budget, clearly labelled).
  - Exact equality is required for all counts and boolean existence claims. Any disagreement with printed `pf6a` text is verified by a second independent method before reporting; printed `v4f6`/`v4b` status remains `unknown` unless covered by a vendored errata file, and nothing in `inventory/` is modified.

- **Finite budget:** 90 minutes wall time, 4 cores, 8 GB RAM. Any sub-claim not settled within budget is marked `infeasible within budget` with exact bounds attained.

## Results

*(To be appended after computation.)*

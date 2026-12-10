# reproduce-and-verify--pf6a-boolean-learning-table-2

Append-only investigation record. Acquired 2026-12-09 02:30Z (session `5dcc9f6a3f1f`) in run `20261209T021829Z-73f632`: `take one` with owner preference for independent verification of #210 and nearby Fascicle 6 numerical results; Table 5 (`zarankiewicz-table-5-second-reader`), Table 1 (`pf6a-fault-testing-table-1`), Zarankiewicz exercises (`pf6a-zarankiewicz-exercises`), and McGregor colorings (`pf6a-mcgregor-colorings`) were already held by sibling peers, so this investigation takes Table 2 (Learning a Boolean function), its errata amendment (`err4f6.textxt` p.16, Morgenstern), and exercises 53–60. Mechanisms: `verify:pf6a:table-2`, `verify:pf6a:ex53-60`, `verify:err4f6:16-morgenstern`.

## Sources

- **pf6a**, `fasc6a.ps.gz` (`sources/registry.tsv`, sha256 `a200492143d9717988041b83cbc1ceab9ee837d8c8f2e393b91d9dbe9e634cbf`, re-fetched 2026-12-09 02:24Z with matching digest), Section 7.2.2.2, draft dated 23 September 2015. Pages read from Ghostscript `ps2pdf` rendering plus `pdftoppm -png -r 200` visual inspection (to preserve overbars, operators, and truth-table symbols faithfully) and `pdftotext -layout`:
  - Text pp. 14–16 (PDF pp. 22–24): Table 2 (p. 15), eq. (27) (p. 15), clause/variable counts for (29)–(31) (p. 16), eq. (32) (p. 16).
  - Exercises 52–60 (p. 137, PDF p. 145).
  - Answers 52–60 (pp. 193–195, PDF pp. 201–203).
- **err4f6.textxt** (vendored `sources/knuth/errata/err4f6.textxt`, commit `0a69a20b0947f32a80d179498e4e7369d3920aa0`):
  - Lines 319–329 (`\amendpage 4f6.16`, dated 21.08.22): D. Morgenstern's 3-term formula $\bar x_4 x_{10} \bar x_{12} \lor \bar x_6 \bar x_{10} \bar x_{12} \lor x_9 \bar x_{10} x_{11}$ matching Table 2, with remark that it is "further than (27) from the 'true' $f$ that's revealed in exercise 53."
  - Lines 857–860 (`\bugonpage 4f6.194`, dated 22.06.21): wording correction in answer 56.
- **err4b.textxt** (vendored `sources/knuth/errata/err4b.textxt`, commit `0a69a20b0947f32a80d179498e4e7369d3920aa0`): checked for any additional errata on Table 2 or answers 52–60 (none found).

## Frozen rule and budget (written 2026-12-09 ~02:33Z, before any computation)

- **Scope & claims to test.** Every numerical, combinatorial, and formula claim in `pf6a` Table 2 (p. 15), text pp. 15–16, `err4f6.textxt` p. 16 (Morgenstern), and answers 53–60 (pp. 193–195):
  - **C1 (Table 2 data & clause count):** All 16 left rows $u_1,\dots,u_{16}$ equal the first 16 consecutive 20-bit blocks of $\pi/4$ and all 16 right rows $v_1,\dots,v_{16}$ equal the first 16 consecutive 20-bit blocks of $e/4$ (ans 53); clauses (29)–(31) for $M=4, N=20, P=16$ (and 16 negative cases) give 1360 clauses, total length 3904, 224 variables (p. 16).
  - **C2 (Eq. 27 & `err4f6.16` Morgenstern amendment):** Eq. (27) matches Table 2 and extends to $u_1\dots u_{22}$ and $v_1\dots v_{20}$ (ans 53, 54(b)). Morgenstern's 3-term formula matches all 32 rows of Table 2, and we measure its exact behaviour on extended rows $u_k, v_l$ ($k,l \ge 17$) and on a finite prefix of $\pi/4, e/4$ to check Knuth's "further from the 'true' $f$" statement.
  - **C3 (Answer 53 count = 2):** Exact count of 4-term DNFs of 3 literals per term matching $u_1\dots u_{22}$ and $v_1\dots v_{20}$ equals 2 (recording both distinct term-sets and distinct Boolean functions).
  - **C4 (Exercise 54 thresholds $M = 3, 4, 5$):** Exact maximum row count $R^*(M)$ (matching $u_1\dots u_R$ as 1 and $v_1\dots v_R$ as 0 with an $M$-term DNF of arbitrary term lengths): $R^*(3)=16$ (17 impossible), $R^*(4)=20$ (21 impossible), $R^*(5)=28$ (29 impossible), plus verification of all three printed witness DNFs.
  - **C5 (Exercise 55 monotone DNFs):** Knuth's printed 4-term monotone-decreasing DNF matches Table 2; no monotone-increasing DNF of $\le 4$ terms of any length matches Table 2 (and record the true minimum term counts for both monotone-increasing and monotone-decreasing DNFs).
  - **C6 (Exercise 56 variable covers & generating function):** Prefix separation (first 10 fail via $u_1, v_{14}$; first 11 succeed; a pair of $v$'s agrees in 12 bits); $u_1 \oplus v_1$; exact set of 12 size-5 covers; exact full generating function $G(z) = \sum_{k=0}^{20} c_k z^k$ checked against printed coefficients $12z^5 + 994z^6 + 13503z^7 + \dots + 20z^{19} + z^{20}$.
  - **C7 (Exercise 57 twelve truth tables & 6-op circuit):** Exact bit-for-bit verification of all 12 printed 32-entry partial truth tables (384 symbols) and verification of Knuth's 6-operation formula from the 10th table against all 32 rows of Table 2 and the 10th table (noting Knuth's Section 7.1.2 binary-operation count convention).
  - **C8 (Exercises 59–60 exact disagreement probabilities):** Exact algebraic identity and probability $\Pr[f \ne \hat f] = 7/256 = 0.02734375$ for eq. (32) (ans 59); exact probabilities $102752/2^{18}$ and $404/2^{11}$ for the two sample functions in ans 60.
- **Verification standard (certified vs. solver-dependent).**
  - Every positive claim (witness formulas, Table 2 bits, truth tables, probabilities, exact counts) is verified by **independent solver-free exact computation** (arbitrary-precision arithmetic for $\pi/4$ and $e/4$, exhaustive enumeration over all $2^{20}$ variable subsets for C6, exhaustive enumeration over all $\binom{20}{3}\cdot 2^3 = 9120$ 3-literal terms plus exact set cover for C3, exhaustive truth-table evaluation for C8).
  - Every negative/impossibility claim (C4: $M=3$ at 17 rows, $M=4$ at 21 rows, $M=5$ at 29 rows; C5: monotone-increasing $\le 4$ terms) is attacked first by **100% solver-free exact closure / maximal-valid-cube enumeration plus exact branch-and-bound set-cover in C/Python** (relying on the exact lemma that any $M$-term DNF exists iff $\{u_1,\dots,u_R\}$ can be covered by $M$ maximal valid cubes avoiding $\{v_1,\dots,v_R\}$). Every claim's standing is explicitly tagged `certified-solver-free` or `solver-dependent` (or `infeasible within budget`) in `data/verdicts.tsv`.
- **Agreement rule.** Exact mathematical equality for every bit, count, fraction, and printed set/table; any discrepancy is independently re-checked against the rendered PDF page before recording as a finding (and if a genuine new discrepancy in Knuth's text or errata is found, recorded in `findings.tsv` and flagged for `needs_louis` only if an owner decision is required). Nothing in `inventory/` is modified.
- **Budget.** 45 minutes wall time, 4 cores, 8 GB RAM; any individual search exceeding 10 minutes wall time is stopped and recorded with its partial bounds/standing.

## Results (2026-12-09, 02:34–02:42Z)

All **19 sub-claims** across **C1–C8** are settled with **100% solver-free certification** (`certified-solver-free` in `data/verdicts.tsv`; zero SAT/SMT solver calls were needed for any upper or lower bound). **17 sub-claims agree** with `pf6a` / `err4f6.textxt` and **2 sub-claims disagree** with `pf6a` (neither discrepancy appears in `err4f6.textxt` or `err4b.textxt`).

| Claim | Locator | Verdict | Standing | Summary |
|---|---|---|---|---|
| C1a–c | `pf6a` p.15 Table 2, p.16 | **agrees** (3/3) | `certified-solver-free` | All 320 left bits match $\pi/4$ and all 320 right bits match $e/4$ (checked via Machin, Gauss, Taylor, and independent `Decimal`); (29)–(31) counts 224 vars, 1360 clauses, length 3904 match exactly. |
| C2a | `pf6a` p.15 eq.(27), ans 53, 54(b) | **agrees** | `certified-solver-free` | Eq. (27) matches $u_1\dots u_{22}$ and $v_1\dots v_{20}$ (20 paired rows, 10 extra cases beyond Table 2); fails at $u_{23}$ and $v_{21}$. |
| C2b | `err4f6.textxt:319–329` (`4f6.16`) | **agrees** | `certified-solver-free` | Morgenstern's 3-term formula $\bar x_4 x_{10}\bar x_{12} \lor \bar x_6\bar x_{10}\bar x_{12} \lor x_9\bar x_{10}x_{11}$ matches all 32 rows of Table 2, fails immediately at $u_{17}$ (also $u_{18}, u_{19}, u_{22}, v_{20}$; 5/10 on the 10 extra cases vs 10/10 for eq. 27), $\Pr[f_M=1]=11/32$, disagrees with eq. (27) on $161/512$. |
| **C3** | **`pf6a` p.193 ans 53** | **disagrees** | `certified-solver-free` | Printed: *"only two of them, like (27)"* (4-term DNFs of 3 literals/term matching $u_1\dots u_{22}$ and $v_1\dots v_{20}$). Computed: **3** semantically distinct solutions (identical whether $=3$ or $\le 3$ literals/term). |
| C4a–c | `pf6a` pp.193–194 ans 54(a)–(c) | **agrees** (3/3) | `certified-solver-free` | Exact thresholds $R^*(3)=16$ (17 UNSAT, 119 maximal cubes, 464 nodes), $R^*(4)=20$ (21 UNSAT, 208 maximal cubes, 15,557 nodes), $R^*(5)=28$ (29 UNSAT, 458 maximal cubes, 287,816 nodes); all certified in 0.14s total without SAT; naive $2^{16}, 2^{17}, 2^{20}$ crosschecks match canonical closure exactly. |
| C5a–b | `pf6a` p.194 ans 55 | **agrees** (2/2) | `certified-solver-free` | Printed 4-term monotone-decreasing DNF matches Table 2 (4 is exact minimum). Monotone-increasing DNF has exact minimum **7** terms (1..6 all UNSAT over $2^{16}$ subsets; confirms $\le 4$ impossible). |
| C6a–c | `pf6a` p.194 ans 56 | **agrees** (3/3) | `certified-solver-free` | First 10 coords fail ($u_1, v_{14}$); first 11 succeed; right-column 12-bit agreement is $(v_9, v_{15})$; $u_1\oplus v_1 = 01100100111101111000$; Bailleux-Boufkhad (20)–(21) gives 75 vars, 396 clauses, length 2894; all 12 size-5 covers match verbatim; full $G(z)$ verified over all $2^{20}$ subsets (and SOS-DP cross-check): $12z^5 + 994z^6 + 13503z^7 + 55560z^8 + \dots + 20z^{19} + z^{20}$ (total 754,490). |
| C7a–b | `pf6a` p.194 ans 57 | **agrees** (2/2) | `certified-solver-free` | All 12 printed 32-entry partial truth tables (384/384 symbols) match verbatim in column-major order (left column = covers 1..6, right column = covers 7..12). Knuth's 6-op circuit for the 10th table matches all 32 Table 2 rows and the 10th table. |
| C8a | `pf6a` p.16 eq.(32), p.195 ans 59 | **agrees** | `certified-solver-free` | Printed XOR identity holds on all 256/256 inputs of the 8 variables; exact disagreement probability = $7/256 = 0.02734375$. |
| C8b | `pf6a` p.195 ans 60 (32-sample) | **agrees** | `certified-solver-free` | Exact disagreement over $2^{18}$ inputs = $102752/2^{18} = 3211/8192 \approx 0.391968$. |
| **C8c** | **`pf6a` p.195 ans 60 (64-sample)** | **disagrees** | `certified-solver-free` | Printed: $404/2^{11} \approx .197$. Computed for the printed formula: **$402/2^{11} = 201/1024 = 0.1962890625$ ($\approx .196$)**, verified by exhaustive $2^{11}$ evaluation and explicit 4-case hand proof ($132+126+32+112=402$). |

## Forensic analysis of the two `pf6a` discrepancies

Both discrepancies were re-verified directly against 400-DPI PNG renderings of `fasc6a.ps.gz` (sha256 `a2004921…9e634cbf`) and re-run with a second independent implementation (`tools/verify_discrepancies.py`). Neither appears in `sources/knuth/errata/err4f6.textxt` or `sources/knuth/errata/err4b.textxt`.

1. **Discrepancy 1 — Answer 53 (`pf6a` p.193, PDF p.201): 3 solutions, not 2.**
   Knuth writes: *"Many simple Boolean functions are consistent with the data in Table 2, even if we require four-term DNFs of three literals each. But only two of them, like (27), have the additional property that they actually agree with the definition of $f(x)$ in the previous paragraph for ten more cases, using $u_k$ up to $k=22$ and $v_l$ up to $l=20$!"*
   Exhaustive enumeration over all $\binom{20}{3}\cdot 2^3 = 9120$ three-literal terms (and independently over all $\le 3$-literal terms; 537 terms avoid $v_1,\dots,v_{20}$ and hit at least one of $u_1,\dots,u_{22}$) yields **3** semantically distinct 4-term, 3-literal-per-term DNFs matching $u_1\dots u_{22}$ and $v_1\dots v_{20}$:
   - **Solution 1 (eq. 27):** $\bar x_2 \bar x_3 \bar x_{10} \lor \bar x_6 \bar x_{10} \bar x_{12} \lor x_8 \bar x_{13} \bar x_{15} \lor \bar x_8 x_{10} \bar x_{12}$ (8 variables; fails at $u_{23}, v_{21}$).
   - **Solution 2:** $\bar x_2 \bar x_{10} x_{17} \lor \bar x_6 \bar x_{10} \bar x_{12} \lor x_8 \bar x_{13} \bar x_{15} \lor \bar x_8 x_{10} \bar x_{12}$ (8 variables; shares 3 terms with eq. 27; fails at $u_{23}, v_{21}$).
   - **Solution 3:** $x_2 \bar x_6 \bar x_{12} \lor \bar x_2 \bar x_8 \bar x_{12} \lor x_7 x_8 \bar x_{10} \lor x_6 x_{10} \bar x_{20}$ (**7 variables** $\{2,6,7,8,10,12,20\}$; matches all of $u_1\dots u_{22}$ **and** $u_{23}$ — 11 extra cases! — plus $v_1\dots v_{20}$; fails at $u_{24}, v_{21}$).
   Only 2 of the 3 fail at $u_{23}$ (Solutions 1 and 2); Solution 3 is the unique 4-term $\le 3$-literal DNF agreeing on $u_1\dots u_{23}$ and $v_1\dots v_{20}$. Full term-by-term trace of Solution 3 on $u_1\dots u_{24}$ and $v_1\dots v_{21}$ is in `data/forensic-output.txt`.

2. **Discrepancy 2 — Answer 60 (`pf6a` p.195, PDF p.203): $402/2^{11}$, not $404/2^{11}$.**
   For the printed 64-training-values formula
   $$\hat f(x_1,\dots,x_{20}) = x_2 \bar x_{13} \bar x_{15} x_{19} \lor \bar x_3 \bar x_9 \bar x_{19} \bar x_{20} \lor \bar x_6 \bar x_{10} \bar x_{12} \lor \bar x_8 x_{10} \bar x_{12},$$
   the text prints *"disagreeing only with probability $404/2^{11} \approx .197$."*
   Splitting on $x_{10}$ (removing the two shared terms $S = \bar x_6\bar x_{10}\bar x_{12} \lor \bar x_8 x_{10}\bar x_{12}$):
   - $x_{10} = 0$, $(x_6, x_{12}) \ne (0,0)$ (3 cases): $x_{19}=1$ gives $3 \times (36 + 8) = 132$; $x_{19}=0$ gives $3 \times (8 + 34) = 126$ (subtotal $258$).
   - $x_{10} = 1$: $(x_8, x_{12}) = (0,1)$ gives $32$; $x_8 = 1$ gives $112$ (subtotal $144$).
   - Total = $258 + 144 = \mathbf{402}$ out of $2^{11} = 2048$, i.e., $402/2^{11} = 201/1024 = 0.1962890625 \approx .196$.
   Diagnostic note: flipping the polarity of $x_{19}$ in either term 1 ($x_2\bar x_{13}\bar x_{15}\bar x_{19}$) or term 2 ($\bar x_3\bar x_9 x_{19}\bar x_{20}$) changes the exact disagreement count from $402/2^{11}$ to $404/2^{11}$, consistent with a single-overbar slip on $x_{19}$ when transcribing the SAT output, though without the original 64-element random sample or the printed Volume 4B text we cannot tell which side (formula or count) was intended.

## What this does and does not establish

- Every mathematical claim in C1–C8 is certified without any SAT solver, directly against the pinned `pf6a` draft (`fasc6a.ps.gz`, 23 Sep 2015) and vendored `err4f6.textxt` / `err4b.textxt`.
- Because printed Fascicle 6 (2015) and printed Volume 4B (2022) are not freely available, this investigation does **not** establish whether Discrepancies 1 and 2 (answers 53 and 60) survived from `pf6a` into printed Fascicle 6 or Volume 4B. Checking a printed copy of Volume 4B (and deciding whether to report either discrepancy to Knuth) is an owner-only action for Louis.
- Nothing in `inventory/` is modified.

## Budget

Under 10 minutes wall time total (all C and Python verifications combined ran in under 45 seconds CPU on 1 core, well under the frozen 45-minute / 4-core / 8 GB budget).


## Independent integration review (2026-12-10)

Reviewed preserved PR #211 at `b2caf64fcd1b55e497cdf18aab78b07530f6e8a8`.
The ordinary programme investigation was reacquired with its original scope and
budget; there is no standalone claim card to admit. This review adds no source
reading and leaves the frozen rule, original verdicts and data unchanged.

Both Python programs and both C programs were rerun. Core, forensic and C6
output match the preserved files byte for byte; C4 matches after removing only
elapsed-time fields. All ten original SHA256SUMS entries pass. Code review
checked the cube closure's monotone-invalid pruning, canonical enumeration,
maximal-set reduction, uncovered-element branching, and the finite truth-table
supports used for exact probabilities. The C3 search finds no solution with
fewer than four coverage masks, so exclusion of duplicate masks and zero-hit
terms does not omit a four-term solution for this instance. This supports the
three reported, pairwise distinct functions and the 402/2048 discrepancy for
the transcribed formula; persistence into printed editions remains unknown.

Scope qualifications: the capability row's broad “<=64 bit-vectors” wording
is a mathematical reduction, not a supported input contract for this executable.
The executable is fixed to 20 coordinates, arrays of 40 rows, solution storage
of 16 terms, and the six recorded (M,R) instances. No general performance or
arbitrary-size implementation claim is certified here. The arctangent helper's
“floor” docstring is imprecise: repeated integer divisions accumulate rounding
error. For the actual 40,000-bit call, fewer than 10,000 terms per series and
less than two scaled units per term bound the weighted error below 500,000,
far below the checked 2^32 boundary margin. Thus this wording does not undermine
the recorded bits. It is not an unrestricted exact-floor API.

Finite prefix agreement with the pi/e sample stream does not prove equality to
an infinite-stream target. Exhaustion of all assignments to every variable in
a pair of Boolean formulas does establish their finite Boolean truth-table
identity or disagreement probability, which is the scope of C8.

The completed reading in #218 (master `61ed678c1e5c5bb555870b9f0c97f514f7ef92ee`,
`research/verify/err4f6-1430-second-reader/README.md`) was reused as context,
not rerun. Its general upper bound and five even-m witnesses remain separate
from general equality; it is unrelated to the Table 2 numerical discrepancies.

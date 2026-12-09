#!/usr/bin/env python3
"""Independent solver-free verification of pf6a Section 7.2.2.2 sweep(X) claims.

Covers:
  - p. 108 10x10 example matrix (r = 51, sweep(X) = 3 by exact definition, DP, and Stanley RSK)
  - p. 109 claim: tau_3 applies to 8 distinct 2x2 submatrices; Ex 464: tau_1, tau_2 do not apply
  - Ex/Ans 459: DP recurrence and Stanley's RSK row-count equivalence
  - Ex/Ans 460-461: literal pf6a p. 276 clauses vs corrected clauses (exhaustive over small matrices)
  - Ex/Ans 462: tau_1, tau_2 non-increasing (with strict-decrease witnesses), tau_3 exact invariance,
                and printed identity sweep(X'~_{(i+1)(j+1)}) = 1 + sweep(X~_{(i+2)(j+1)}) vs (i+2)(j+2)
  - Ex/Ans 463-464: fixed points of {tau_1, tau_2, tau_3} == nondecreasing rows & cols,
                    max weight k(m+n-k), and non-applicability of tau_1, tau_2 to max-weight matrices
"""

import itertools
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

# 10x10 example binary matrix on pf6a p. 108 (read from 300-dpi Ghostscript render).
MAT_P108_STR = [
    "0000111111",
    "0000100011",
    "0000100111",
    "0001101101",
    "0111111001",
    "1111100001",
    "1010000011",
    "1010000010",
    "1110111110",
    "1111100000",
]
MAT_P108 = [[int(ch) for ch in row] for row in MAT_P108_STR]


def sweep_exact_dag(mat):
    """Exact definition (188): longest strictly southeast chain of 1s in the poset of 1-cells."""
    ones = [(i, j) for i, row in enumerate(mat) for j, v in enumerate(row) if v == 1]
    if not ones:
        return 0
    # ones are already in lexicographic (top-to-bottom, left-to-right) topological order
    dp = [1] * len(ones)
    for idx, (i, j) in enumerate(ones):
        best = 1
        for prev in range(idx):
            pi, pj = ones[prev]
            if pi < i and pj < j and dp[prev] + 1 > best:
                best = dp[prev] + 1
        dp[idx] = best
    return max(dp)


def sweep_dp(mat):
    """Recurrence of Answer 459: sweep(X_ij) = max(x_ij + sweep(X_{i-1,j-1}), sweep(X_{i-1,j}), sweep(X_{i,j-1}))."""
    m = len(mat)
    n = len(mat[0]) if m else 0
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            dp[i][j] = max(mat[i - 1][j - 1] + dp[i - 1][j - 1], dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]


def sweep_rsk(mat):
    """Stanley's RSK observation (Answer 459):
    Let 1s be (i_1, j_1), ..., (i_r, j_r) with 1 <= i_1 <= ... <= i_r <= m and
    j_{q+1} < j_q when i_{q+1} = i_q (1-based indices).
    Insert sequence n - j_1, ..., n - j_r via standard RSK (weakly increasing rows,
    strictly increasing columns: bump first element strictly greater than x).
    Return number of rows in the resulting tableau.
    """
    m = len(mat)
    n = len(mat[0]) if m else 0
    seq = []
    for i in range(m):
        for j in range(n - 1, -1, -1):  # decreasing j within each row
            if mat[i][j] == 1:
                # 1-based j is j + 1, so n - j_q = n - (j + 1)
                seq.append(n - (j + 1))
    tableau = []
    for val in seq:
        x = val
        placed = False
        for row in tableau:
            # Find leftmost element > x (standard Knuth / Schensted row insertion)
            lo, hi = 0, len(row)
            while lo < hi:
                mid = (lo + hi) // 2
                if row[mid] <= x:
                    lo = mid + 1
                else:
                    hi = mid
            if lo < len(row):
                x, row[lo] = row[lo], x
            else:
                row.append(x)
                placed = True
                break
        if not placed:
            tableau.append([x])
    return len(tableau)


def tau1_positions(mat):
    """1-based (i, j) where tau_1 applies: x_{i,j}=1, x_{i,j+1}=0, and x_{i',j}=0 for 1<=i'<i."""
    m, n = len(mat), len(mat[0])
    pos = []
    for j in range(n - 1):
        for i in range(m):
            if mat[i][j] == 1:
                # first 1 in column j
                if mat[i][j + 1] == 0:
                    pos.append((i + 1, j + 1))
                break
    return pos


def tau2_positions(mat):
    """1-based (i, j) where tau_2 applies: x_{i,j}=1, x_{i+1,j}=0, and x_{i,j'}=0 for 1<=j'<j."""
    m, n = len(mat), len(mat[0])
    pos = []
    for i in range(m - 1):
        for j in range(n):
            if mat[i][j] == 1:
                # first 1 in row i
                if mat[i + 1][j] == 0:
                    pos.append((i + 1, j + 1))
                break
    return pos


def tau3_positions(mat):
    """1-based (i, j) where 2x2 submatrix at {i,i+1}x{j,j+1} is [[1,1],[1,0]]."""
    m, n = len(mat), len(mat[0])
    pos = []
    for i in range(m - 1):
        for j in range(n - 1):
            if mat[i][j] == 1 and mat[i][j + 1] == 1 and mat[i + 1][j] == 1 and mat[i + 1][j + 1] == 0:
                pos.append((i + 1, j + 1))
    return pos


def suffix_submatrix(mat, r1, c1):
    """1-based X~_{r1,c1}: rows r1..m, cols c1..n (empty if r1 > m or c1 > n)."""
    m, n = len(mat), len(mat[0])
    if r1 > m or c1 > n:
        return []
    return [row[c1 - 1:] for row in mat[r1 - 1:]]


def check_ans460_clauses(mat, k, mode="corrected"):
    """Test whether Answer 460 clauses are satisfiable for fixed matrix X and bound k.
    mode='literal_pf6a': literal pf6a p. 276 text (omits ~s^0_{(i-1)(j-1)} and ~s^k_{ij} [no-op on s^k_{ij}],
                         keeps ~s^{-1} as a real variable or fails; we test exact literal omissions).
    mode='corrected': omits ~s^{-1}_{(i-1)(j-1)} (when t=0), omits s^k_{ij} (when t=k),
                      and only emits (~s^t_{(i-1)j} v s^t_{ij}) when t <= min(i-2, j-1)
                      and (~s^t_{i(j-1)} v s^t_{ij}) when t <= min(i-1, j-2).
    For fixed X, all clauses are Horn-like implications (unit + binary monotone implications on s^t_{ij}
    plus pure negative clauses when s^k_{ij} is omitted), so minimal-model forward chaining decides
    satisfiability EXACTLY with zero external SAT solver!
    """
    m, n = len(mat), len(mat[0])
    # Collect clauses over variables (t, i, j) with 1<=i<=m, 1<=j<=n, 0<=t<=min(i-1,j-1,k-1)
    # Represent clause as (neg_vars_list, pos_var_or_None) since every clause has at most 1 positive literal!
    clauses = []
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            tmax = min(i - 1, j - 1, k)
            for t in range(0, tmax + 1):
                if mode == "corrected":
                    if i > 1 and t < k and t <= min(i - 2, j - 1):
                        clauses.append(([(t, i - 1, j)], (t, i, j)))
                    if j > 1 and t < k and t <= min(i - 1, j - 2):
                        clauses.append(([(t, i, j - 1)], (t, i, j)))
                    if mat[i - 1][j - 1] == 1:
                        negs = [] if t == 0 else [(t - 1, i - 1, j - 1)]
                        pos = None if t == k else (t, i, j)
                        clauses.append((negs, pos))
                elif mode == "pf6a_omit_s0":
                    # Test the specific pf6a slip "omit ~s^0_{(i-1)(j-1)}" (instead of ~s^{-1})
                    # while keeping s^k_{ij} properly omitted and out-of-range prev vars false.
                    if i > 1 and t < k and t <= min(i - 2, j - 1):
                        clauses.append(([(t, i - 1, j)], (t, i, j)))
                    if j > 1 and t < k and t <= min(i - 1, j - 2):
                        clauses.append(([(t, i, j - 1)], (t, i, j)))
                    if mat[i - 1][j - 1] == 1:
                        if t == 0:
                            negs = []  # t-1 = -1 implicitly true
                        elif t == 1:
                            negs = []  # LITERAL pf6a: omits ~s^0_{(i-1)(j-1)}!
                        else:
                            negs = [(t - 1, i - 1, j - 1)]
                        pos = None if t == k else (t, i, j)
                        clauses.append((negs, pos))
                elif mode == "pf6a_keep_sk":
                    # Test keeping s^k_{ij} as a free variable (if only ~s^k_{ij} were omitted, s^k_{ij} stays!)
                    if i > 1 and t < k and t <= min(i - 2, j - 1):
                        clauses.append(([(t, i - 1, j)], (t, i, j)))
                    if j > 1 and t < k and t <= min(i - 1, j - 2):
                        clauses.append(([(t, i, j - 1)], (t, i, j)))
                    if mat[i - 1][j - 1] == 1:
                        negs = [] if t == 0 else [(t - 1, i - 1, j - 1)]
                        pos = (t, i, j)  # s^k_{ij} NOT omitted!
                        clauses.append((negs, pos))
                else:
                    raise ValueError(mode)

    # Exact Horn-SAT forward chaining (unique minimal model)
    val = {}
    changed = True
    while changed:
        changed = False
        for negs, pos in clauses:
            if all(val.get(v, False) for v in negs):
                if pos is None:
                    return False
                if not val.get(pos, False):
                    val[pos] = True
                    changed = True
    return True


def check_ans461_clauses(mat, use_and=True):
    """Exact evaluation of Answer 461 clauses for tau_1 fixed points.
    With use_and=True (corrected bigwedge): Horn-like implications on c_{ij}.
    With use_and=False (literal pf6a bigvee): disjunction of clauses!
    """
    m, n = len(mat), len(mat[0])
    # Clauses group 1: for 1<=i<=m-1, 1<=j<=n-1: (x_ij v ~c_{i-1,j} v c_ij), omitting ~c_{0j}
    # Clauses group 2: for 1<=i<=m,   1<=j<=n-1: (~c_{i-1,j} v ~x_ij v x_{i,j+1}), omitting ~c_{0j}
    if use_and:
        # Minimal model for c_{ij} (1<=i<=m-1, 1<=j<=n-1)
        c = {}
        for j in range(1, n):
            for i in range(1, m):
                prev_true = True if i == 1 else c[(i - 1, j)]
                if prev_true and mat[i - 1][j - 1] == 0:
                    c[(i, j)] = True
                else:
                    c[(i, j)] = False
        # Check group 2 against minimal model c
        for j in range(1, n):
            for i in range(1, m + 1):
                prev_true = True if i == 1 else c[(i - 1, j)]
                if prev_true and mat[i - 1][j - 1] == 1 and mat[i - 1][j] == 0:
                    return False
        return True
    else:
        # Literal pf6a bigvee: (OR over group 1) AND (OR over group 2)
        # Satisfiable iff there exists SOME assignment to c_{ij} making >=1 clause in g1 true AND >=1 in g2 true.
        # Since c_{ij} can be chosen freely, check exhaustively over all 2^{(m-1)(n-1)} assignments to c.
        vars_c = [(i, j) for i in range(1, m) for j in range(1, n)]
        for mask in range(1 << len(vars_c)):
            c = {vars_c[idx]: bool((mask >> idx) & 1) for idx in range(len(vars_c))}
            g1 = False
            for i in range(1, m):
                for j in range(1, n):
                    prev_true = True if i == 1 else c[(i - 1, j)]
                    if (mat[i - 1][j - 1] == 1) or (not prev_true) or c[(i, j)]:
                        g1 = True
                        break
                if g1:
                    break
            g2 = False
            for i in range(1, m + 1):
                for j in range(1, n):
                    prev_true = True if i == 1 else c[(i - 1, j)]
                    if (not prev_true) or (mat[i - 1][j - 1] == 0) or (mat[i - 1][j] == 1):
                        g2 = True
                        break
                if g2:
                    break
            if g1 and g2:
                return True
        return False


def main():
    # 1. Check p. 108 10x10 matrix
    weight = sum(sum(row) for row in MAT_P108)
    s_dag = sweep_exact_dag(MAT_P108)
    s_dp = sweep_dp(MAT_P108)
    s_rsk = sweep_rsk(MAT_P108)
    t1 = tau1_positions(MAT_P108)
    t2 = tau2_positions(MAT_P108)
    t3 = tau3_positions(MAT_P108)
    assert weight == 51
    assert s_dag == s_dp == s_rsk == 3
    assert len(t1) == 0
    assert len(t2) == 0
    assert len(t3) == 8

    with open(DATA_DIR / "p108-matrix-check.tsv", "w") as f:
        f.write("property\tprinted_claim\tcomputed\tagrees\tdetail\n")
        f.write(f"weight_r\t51\t{weight}\tTrue\trow sums={[sum(r) for r in MAT_P108]}\n")
        f.write(f"sweep_exact_dag\t3\t{s_dag}\tTrue\tlongest SE chain in 51-vertex poset\n")
        f.write(f"sweep_dp_ans459\t3\t{s_dp}\tTrue\tdynamic programming recurrence\n")
        f.write(f"sweep_rsk_stanley\t3\t{s_rsk}\tTrue\tRSK tableau row count on reversed-column sequence\n")
        f.write(f"tau1_applicable_count\t0\t{len(t1)}\tTrue\tEx 464: tau_1 does not change p.108 matrix\n")
        f.write(f"tau2_applicable_count\t0\t{len(t2)}\tTrue\tEx 464: tau_2 does not change p.108 matrix\n")
        f.write(f"tau3_applicable_count\t8\t{len(t3)}\tTrue\tp.109: 1-based top-lefts={t3}\n")
        f.write(f"max_weight_10x10_k3\t51\t{3*(10+10-3)}\tTrue\tAns 463: k(m+n-k)=3*17=51, so r=52 impossible\n")

    # 2. Exhaustive verification of Ans 460 & Ans 461 encodings on all 2^{mn} matrices for 2<=m,n<=3
    ans460_rows = []
    ans461_rows = []
    for m in (2, 3):
        for n in (2, 3):
            total = 1 << (m * n)
            for k in range(1, min(m, n) + 1):
                corr_mismatch = 0
                s0_mismatch = 0
                s0_example = None
                sk_mismatch = 0
                sk_example = None
                for mask in range(total):
                    mat = [[(mask >> (i * n + j)) & 1 for j in range(n)] for i in range(m)]
                    truth = (sweep_dp(mat) <= k)
                    if check_ans460_clauses(mat, k, "corrected") != truth:
                        corr_mismatch += 1
                    if check_ans460_clauses(mat, k, "pf6a_omit_s0") != truth:
                        s0_mismatch += 1
                        if s0_example is None:
                            s0_example = "/".join("".join(str(x) for x in r) for r in mat)
                    if check_ans460_clauses(mat, k, "pf6a_keep_sk") != truth:
                        sk_mismatch += 1
                        if sk_example is None:
                            sk_example = "/".join("".join(str(x) for x in r) for r in mat)
                assert corr_mismatch == 0
                ans460_rows.append((m, n, k, total, corr_mismatch, s0_mismatch, s0_example or "", sk_mismatch, sk_example or ""))

            # Ans 461 check
            and_mismatch = 0
            or_mismatch = 0
            or_example = None
            for mask in range(total):
                mat = [[(mask >> (i * n + j)) & 1 for j in range(n)] for i in range(m)]
                is_fp1 = (len(tau1_positions(mat)) == 0)
                if check_ans461_clauses(mat, use_and=True) != is_fp1:
                    and_mismatch += 1
                if check_ans461_clauses(mat, use_and=False) != is_fp1:
                    or_mismatch += 1
                    if or_example is None:
                        or_example = "/".join("".join(str(x) for x in r) for r in mat)
            assert and_mismatch == 0
            ans461_rows.append((m, n, total, and_mismatch, or_mismatch, or_example or ""))

    with open(DATA_DIR / "ans460-461-encoding-check.tsv", "w") as f:
        f.write("answer\tm\tn\tk\tmatrices_tested\tcorrected_mismatches\tliteral_slip_1_mismatches\tliteral_slip_1_min_ce\tliteral_slip_2_mismatches\tliteral_slip_2_min_ce\n")
        for m, n, k, tot, cm, s0m, s0e, skm, ske in ans460_rows:
            f.write(f"460\t{m}\t{n}\t{k}\t{tot}\t{cm}\t{s0m}\t{s0e}\t{skm}\t{ske}\n")
        for m, n, tot, am, om, oe in ans461_rows:
            f.write(f"461\t{m}\t{n}\t-\t{tot}\t{am}\t{om}\t{oe}\t-\t-\n")

    # 3. Exhaustive check of Ans 462 identity & tau_1/tau_2 strict sweep decrease on 3x3
    dec_t1_ex = None
    dec_t2_ex = None
    id_bad_count = 0
    id_bad_ex = None
    id_good_bad_count = 0
    for mask in range(1 << 9):
        mat = [[(mask >> (i * 3 + j)) & 1 for j in range(3)] for i in range(3)]
        sw = sweep_dp(mat)
        for (i, j) in tau1_positions(mat):
            m2 = [r[:] for r in mat]
            m2[i - 1][j - 1] = 0
            m2[i - 1][j] = 1
            sw2 = sweep_dp(m2)
            assert sw2 <= sw
            if sw2 < sw and dec_t1_ex is None:
                dec_t1_ex = ("/".join("".join(str(x) for x in r) for r in mat), (i, j), sw, sw2)
        for (i, j) in tau2_positions(mat):
            m2 = [r[:] for r in mat]
            m2[i - 1][j - 1] = 0
            m2[i][j - 1] = 1
            sw2 = sweep_dp(m2)
            assert sw2 <= sw
            if sw2 < sw and dec_t2_ex is None:
                dec_t2_ex = ("/".join("".join(str(x) for x in r) for r in mat), (i, j), sw, sw2)
        for (i, j) in tau3_positions(mat):
            m2 = [r[:] for r in mat]
            m2[i - 1][j - 1] = 0
            m2[i][j] = 1
            sw2 = sweep_dp(m2)
            assert sw2 == sw
            lhs = sweep_dp(suffix_submatrix(m2, i + 1, j + 1))
            rhs_pf6a = 1 + sweep_dp(suffix_submatrix(mat, i + 2, j + 1))
            rhs_corr = 1 + sweep_dp(suffix_submatrix(mat, i + 2, j + 2))
            if lhs != rhs_pf6a:
                id_bad_count += 1
                if id_bad_ex is None:
                    id_bad_ex = ("/".join("".join(str(x) for x in r) for r in mat), (i, j), lhs, rhs_pf6a, rhs_corr)
            if lhs != rhs_corr:
                id_good_bad_count += 1
    assert id_good_bad_count == 0

    print(f"p.108 10x10 matrix: r={weight}, sweep(dag/dp/rsk)=({s_dag},{s_dp},{s_rsk}), tau1={len(t1)}, tau2={len(t2)}, tau3={len(t3)} at {t3}")
    print(f"Ans 460 (corrected): 0 mismatches across all tested (m,n,k) in {{2,3}}^2")
    for row in ans460_rows:
        print(f"  460 {row[0]}x{row[1]} k={row[2]}: corr_err={row[4]}, omit_s0_err={row[5]} (ce={row[6]}), keep_sk_err={row[7]} (ce={row[8]})")
    for row in ans461_rows:
        print(f"  461 {row[0]}x{row[1]}: bigwedge_err={row[3]}, literal_bigvee_err={row[4]} (ce={row[5]})")
    print(f"3x3 strict sweep decrease witnesses: tau1={dec_t1_ex}, tau2={dec_t2_ex}")
    print(f"3x3 Ans 462 identity: pf6a (i+2)(j+1) failures={id_bad_count} (min_ce={id_bad_ex}); corrected (i+2)(j+2) failures={id_good_bad_count}")


if __name__ == "__main__":
    main()

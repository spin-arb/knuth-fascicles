/*
 * independent_check.c
 *
 * Independent C verifier (zero shared code with the Python scripts, zero SAT solver)
 * for pf6a Section 7.2.2.2 "Satisfiability-preserving maps":
 *   - Digraph (187), Exercises/Answers 455-456
 *   - p. 108 10x10 sweep(X) matrix, Stanley RSK equivalence, tau_1/tau_2/tau_3 properties
 *   - Exhaustive sweep(X) checks over all 2^(m*n) binary matrices up to 4x5 and 5x4
 *     (2,235,888 matrices total), including Answer 462's printed vs corrected identity.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* Digraph (187) on 4-bit integers 0..15 (x1 is bit 3, x4 is bit 0) */
static const int TAU187[16] = {
    /* 0000 -> 0011 */ 3,
    /* 0001 -> 0010 */ 2,
    /* 0010 -> 0100 */ 4,
    /* 0011 -> 0011 */ 3,
    /* 0100 -> 1111 */ 15,
    /* 0101 -> 0110 */ 6,
    /* 0110 -> 1010 */ 10,
    /* 0111 -> 1000 */ 8,
    /* 1000 -> 1000 */ 8,
    /* 1001 -> 1000 */ 8,
    /* 1010 -> 0101 */ 5,
    /* 1011 -> 1010 */ 10,
    /* 1100 -> 0011 */ 3,
    /* 1101 -> 0000 */ 0,
    /* 1110 -> 1000 */ 8,
    /* 1111 -> 1101 */ 13,
};

static int is_endo187(uint32_t mask) {
    for (int x = 0; x < 16; ++x) {
        if ((mask >> x) & 1u) {
            if (!((mask >> TAU187[x]) & 1u)) return 0;
        }
    }
    return 1;
}

static void check_endomorphisms_c(void) {
    int count = 0;
    uint32_t compat[512];
    for (uint32_t m = 0; m < 65536u; ++m) {
        if (is_endo187(m)) {
            compat[count++] = m;
        }
    }
    if (count != 405) {
        fprintf(stderr, "FAIL: Ex 456 count=%d expected 405\n", count);
        exit(1);
    }

    /* Clause bitmasks for Ex 455(a)-(d) */
    uint32_t cmask[4] = {0, 0, 0, 0};
    for (int x = 0; x < 16; ++x) {
        int x1 = (x >> 3) & 1, x2 = (x >> 2) & 1, x3 = (x >> 1) & 1, x4 = x & 1;
        if ((!x1) || x2 || (!x4)) cmask[0] |= (1u << x); /* (a) ~1 2 ~4 */
        if (x2 || (!x3) || (!x4)) cmask[1] |= (1u << x); /* (b) 2 ~3 ~4 */
        if (x1 || x2 || x3)       cmask[2] |= (1u << x); /* (c) 1 2 3   */
        if (x1 || (!x3) || x4)    cmask[3] |= (1u << x); /* (d) 1 ~3 4  */
    }
    const char *names[4] = {"455(a)", "455(b)", "455(c)", "455(d)"};
    int exp_equisat[4] = {1, 0, 1, 1};
    int exp_endo[4] = {1, 0, 0, 0};
    for (int p = 0; p < 4; ++p) {
        int eq_ok = 1, en_ok = 1;
        for (int i = 0; i < count; ++i) {
            uint32_t m = compat[i];
            if ((m != 0) != ((m & cmask[p]) != 0)) eq_ok = 0;
            if (!is_endo187(m & cmask[p])) en_ok = 0;
        }
        if (eq_ok != exp_equisat[p] || en_ok != exp_endo[p]) {
            fprintf(stderr, "FAIL: %s eq=%d en=%d\n", names[p], eq_ok, en_ok);
            exit(1);
        }
    }
    /* Check falsified assignments of 455(a): must be {9 (1001), 11 (1011)} */
    uint32_t falsified_a = (~cmask[0]) & 0xFFFFu;
    if (falsified_a != ((1u << 9) | (1u << 11))) {
        fprintf(stderr, "FAIL: 455(a) falsified mask=0x%x\n", falsified_a);
        exit(1);
    }
    printf("C-CHECK Ex 455-456: PASS (405/65536 = %.6f%%, 455(a) falsifies 1001 & 1011)\n",
           100.0 * count / 65536.0);
}

static int sweep_dp_grid(int m, int n, const uint8_t a[12][12]) {
    int dp[13][13];
    memset(dp, 0, sizeof(dp));
    for (int i = 1; i <= m; ++i) {
        for (int j = 1; j <= n; ++j) {
            int v = dp[i - 1][j - 1] + a[i - 1][j - 1];
            if (dp[i - 1][j] > v) v = dp[i - 1][j];
            if (dp[i][j - 1] > v) v = dp[i][j - 1];
            dp[i][j] = v;
        }
    }
    return dp[m][n];
}

static int sweep_dp_suffix(int m, int n, const uint8_t a[12][12], int r0, int c0) {
    if (r0 >= m || c0 >= n) return 0;
    int rm = m - r0, cn = n - c0;
    int dp[13][13];
    memset(dp, 0, sizeof(dp));
    for (int i = 1; i <= rm; ++i) {
        for (int j = 1; j <= cn; ++j) {
            int v = dp[i - 1][j - 1] + a[r0 + i - 1][c0 + j - 1];
            if (dp[i - 1][j] > v) v = dp[i - 1][j];
            if (dp[i][j - 1] > v) v = dp[i][j - 1];
            dp[i][j] = v;
        }
    }
    return dp[rm][cn];
}

static int sweep_rsk_grid(int m, int n, const uint8_t a[12][12]) {
    /* Standard RSK row insertion of n - j_q (decreasing j within each row) */
    int rows[12][120];
    int len[12];
    int nrows = 0;
    for (int i = 0; i < m; ++i) {
        for (int j = n - 1; j >= 0; --j) {
            if (!a[i][j]) continue;
            int x = n - (j + 1);
            int placed = 0;
            for (int r = 0; r < nrows; ++r) {
                int lo = 0, hi = len[r];
                while (lo < hi) {
                    int mid = (lo + hi) >> 1;
                    if (rows[r][mid] <= x) lo = mid + 1;
                    else hi = mid;
                }
                if (lo < len[r]) {
                    int tmp = rows[r][lo];
                    rows[r][lo] = x;
                    x = tmp;
                } else {
                    rows[r][len[r]++] = x;
                    placed = 1;
                    break;
                }
            }
            if (!placed) {
                rows[nrows][0] = x;
                len[nrows] = 1;
                nrows++;
            }
        }
    }
    return nrows;
}

static void check_p108_matrix_c(void) {
    static const char *S[10] = {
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
    };
    uint8_t a[12][12];
    memset(a, 0, sizeof(a));
    int ones = 0;
    for (int i = 0; i < 10; ++i)
        for (int j = 0; j < 10; ++j) {
            a[i][j] = (uint8_t)(S[i][j] - '0');
            ones += a[i][j];
        }
    int sdp = sweep_dp_grid(10, 10, a);
    int srsk = sweep_rsk_grid(10, 10, a);
    int t1 = 0, t2 = 0, t3 = 0;
    for (int j = 0; j < 9; ++j) {
        for (int i = 0; i < 10; ++i) {
            if (a[i][j]) {
                if (!a[i][j + 1]) t1++;
                break;
            }
        }
    }
    for (int i = 0; i < 9; ++i) {
        for (int j = 0; j < 10; ++j) {
            if (a[i][j]) {
                if (!a[i + 1][j]) t2++;
                break;
            }
        }
    }
    for (int i = 0; i < 9; ++i)
        for (int j = 0; j < 9; ++j)
            if (a[i][j] && a[i][j + 1] && a[i + 1][j] && !a[i + 1][j + 1])
                t3++;
    if (ones != 51 || sdp != 3 || srsk != 3 || t1 != 0 || t2 != 0 || t3 != 8) {
        fprintf(stderr, "FAIL: p108 matrix ones=%d sdp=%d srsk=%d t1=%d t2=%d t3=%d\n",
                ones, sdp, srsk, t1, t2, t3);
        exit(1);
    }
    printf("C-CHECK p.108 10x10 matrix: PASS (r=%d, dp=%d, rsk=%d, tau1=%d, tau2=%d, tau3=%d)\n",
           ones, sdp, srsk, t1, t2, t3);
}

static void exhaustive_sweep_box(int m, int n, FILE *tsv) {
    uint32_t total = 1u << (m * n);
    int max_w[6];
    for (int k = 0; k < 6; ++k) max_w[k] = -1;

    uint64_t rsk_err = 0;
    uint64_t t1_inc = 0, t1_dec = 0, t2_inc = 0, t2_dec = 0, t3_chg = 0;
    uint64_t fp_err = 0;
    uint64_t fp_count = 0;
    uint64_t ans462_pf6a_fail = 0, ans462_corr_fail = 0;
    uint64_t ans464_err = 0;

    uint8_t a[12][12];
    memset(a, 0, sizeof(a));

    for (uint32_t mask = 0; mask < total; ++mask) {
        int ones = 0;
        for (int i = 0; i < m; ++i) {
            for (int j = 0; j < n; ++j) {
                uint8_t bit = (uint8_t)((mask >> (i * n + j)) & 1u);
                a[i][j] = bit;
                ones += bit;
            }
        }
        int sw = sweep_dp_grid(m, n, a);
        int sr = sweep_rsk_grid(m, n, a);
        if (sw != sr) rsk_err++;
        if (ones > max_w[sw]) max_w[sw] = ones;

        int has_t1 = 0, has_t2 = 0, has_t3 = 0;
        /* tau_1 */
        for (int j = 0; j < n - 1; ++j) {
            for (int i = 0; i < m; ++i) {
                if (a[i][j]) {
                    if (!a[i][j + 1]) {
                        has_t1 = 1;
                        a[i][j] = 0; a[i][j + 1] = 1;
                        int sw2 = sweep_dp_grid(m, n, a);
                        a[i][j] = 1; a[i][j + 1] = 0;
                        if (sw2 > sw) t1_inc++;
                        else if (sw2 < sw) t1_dec++;
                    }
                    break;
                }
            }
        }
        /* tau_2 */
        for (int i = 0; i < m - 1; ++i) {
            for (int j = 0; j < n; ++j) {
                if (a[i][j]) {
                    if (!a[i + 1][j]) {
                        has_t2 = 1;
                        a[i][j] = 0; a[i + 1][j] = 1;
                        int sw2 = sweep_dp_grid(m, n, a);
                        a[i][j] = 1; a[i + 1][j] = 0;
                        if (sw2 > sw) t2_inc++;
                        else if (sw2 < sw) t2_dec++;
                    }
                    break;
                }
            }
        }
        /* tau_3 */
        for (int i = 0; i < m - 1; ++i) {
            for (int j = 0; j < n - 1; ++j) {
                if (a[i][j] && a[i][j + 1] && a[i + 1][j] && !a[i + 1][j + 1]) {
                    has_t3 = 1;
                    a[i][j] = 0; a[i + 1][j + 1] = 1;
                    int sw2 = sweep_dp_grid(m, n, a);
                    int lhs = sweep_dp_suffix(m, n, a, i + 1, j + 1);
                    a[i][j] = 1; a[i + 1][j + 1] = 0;
                    if (sw2 != sw) t3_chg++;
                    int rhs_pf6a = 1 + sweep_dp_suffix(m, n, a, i + 2, j + 1);
                    int rhs_corr = 1 + sweep_dp_suffix(m, n, a, i + 2, j + 2);
                    if (lhs != rhs_pf6a) ans462_pf6a_fail++;
                    if (lhs != rhs_corr) ans462_corr_fail++;
                }
            }
        }

        /* Nondecreasing rows and columns check (Ans 463) */
        int nondec = 1;
        for (int i = 0; i < m && nondec; ++i)
            for (int j = 0; j < n - 1; ++j)
                if (a[i][j] > a[i][j + 1]) { nondec = 0; break; }
        for (int i = 0; i < m - 1 && nondec; ++i)
            for (int j = 0; j < n; ++j)
                if (a[i][j] > a[i + 1][j]) { nondec = 0; break; }

        int is_fp = (!has_t1 && !has_t2 && !has_t3);
        if (is_fp) fp_count++;
        if (is_fp != nondec) fp_err++;

        /* Ans 464: max-weight matrix of sweep sw has weight sw*(m+n-sw); neither tau_1 nor tau_2 may apply */
        int expected_max_w = sw * (m + n - sw);
        if (ones == expected_max_w && (has_t1 || has_t2)) {
            ans464_err++;
        }
    }

    int min_mn = (m < n) ? m : n;
    int maxw_err = 0;
    for (int k = 0; k <= min_mn; ++k) {
        if (max_w[k] != k * (m + n - k)) maxw_err++;
    }

    if (rsk_err || t1_inc || t2_inc || t3_chg || fp_err || maxw_err || ans462_corr_fail || ans464_err) {
        fprintf(stderr, "FAIL %dx%d: rsk=%llu t1inc=%llu t2inc=%llu t3chg=%llu fp=%llu maxw=%d corr=%llu a464=%llu\n",
                m, n, (unsigned long long)rsk_err, (unsigned long long)t1_inc,
                (unsigned long long)t2_inc, (unsigned long long)t3_chg,
                (unsigned long long)fp_err, maxw_err,
                (unsigned long long)ans462_corr_fail, (unsigned long long)ans464_err);
        exit(1);
    }

    fprintf(tsv, "%d\t%d\t%u\t%llu\t%llu\t%llu\t%llu\t%llu\t%llu\t%llu\t%llu\t%llu\n",
            m, n, total,
            (unsigned long long)rsk_err,
            (unsigned long long)t1_dec,
            (unsigned long long)t2_dec,
            (unsigned long long)t3_chg,
            (unsigned long long)fp_count,
            (unsigned long long)fp_err,
            (unsigned long long)ans464_err,
            (unsigned long long)ans462_pf6a_fail,
            (unsigned long long)ans462_corr_fail);
}

int main(int argc, char **argv) {
    const char *out_path = (argc > 1) ? argv[1] : "data/sweep-exhaustive-c.tsv";
    check_endomorphisms_c();
    check_p108_matrix_c();

    FILE *tsv = fopen(out_path, "w");
    if (!tsv) {
        perror("fopen");
        return 1;
    }
    fprintf(tsv, "m\tn\tmatrices\trsk_err\ttau1_strict_dec\ttau2_strict_dec\ttau3_chg\tfp_count\tfp_err\tans464_err\tans462_pf6a_fail\tans462_corr_fail\n");

    const int shapes[][2] = {
        {1,1},{1,2},{1,3},{1,4},
        {2,1},{2,2},{2,3},{2,4},
        {3,1},{3,2},{3,3},{3,4},{3,5},
        {4,1},{4,2},{4,3},{4,4},{4,5},
        {5,3},{5,4}
    };
    int nshapes = (int)(sizeof(shapes) / sizeof(shapes[0]));
    uint64_t grand_total = 0;
    for (int s = 0; s < nshapes; ++s) {
        int m = shapes[s][0], n = shapes[s][1];
        exhaustive_sweep_box(m, n, tsv);
        grand_total += (1ull << (m * n));
    }
    fclose(tsv);
    printf("C-CHECK exhaustive sweep (%d shapes, %llu matrices): ALL INVARIANTS PASS (0 errors)\n",
           nshapes, (unsigned long long)grand_total);
    return 0;
}

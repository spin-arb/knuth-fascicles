/*
 * Independent solver-free exhaustive certifier for pf6a Exercise 449:
 * Existence / nonexistence of SYMMETRIC (x_{ij} = x_{ji}) n x n quad-free
 * binary matrices with R ones obeying Knuth's lexicographic constraints
 * (185) and (186): rows nonincreasing and columns nonincreasing.
 *
 * Because x_{ij} = x_{ji}, (185) and (186) are identical.
 *
 * Exact, lossless search formulation (every pruning rule is a 100% sound
 * mathematical consequence of quad-freeness, symmetry, and (185)-(186)):
 *   1. Row 0 = Col 0 = 1^k 0^{n-k} for some k in [1, n].
 *   2. Rows 1..k-1 have x_{i,0} = 1, 0 in cols 1..k-1, and pairwise disjoint
 *      contiguous blocks of lengths s_1, ..., s_{k-1} in cols k..n-1, with any
 *      s_i = 0 following all s_i > 0.
 *   3. Row-by-row symmetric extension for row = k..n-1:
 *      - Prefix 0..row-1 is fixed by symmetry.
 *      - Suffix row..n-1 is chosen subject to exact quad-free against rows 0..row-1,
 *        no shared pair with col_adj among chosen suffix cols, and exact lex (185).
 *      - Sound pruning at each completed row:
 *        (a) Full-matrix column-degree convexity bound:
 *              min_final_pairs(row+1, deg, rem_ones) <= C(n, 2).
 *        (b) Remaining (n-row-1) x (n-row-1) submatrix pair-budget bound:
 *              pairs of rows {r1, r2} in [row+1..n-1] that already share a column
 *              j <= row (tracked exactly by col_adj[r1] & bit_of(r2) via symmetry)
 *              cannot co-occur in any remaining column c >= row+1. Thus
 *              sum_{c=row+1}^{n-1} C(w_c, 2) <= C(n-row-1, 2) - used_sub_pairs.
 *        (c) Remaining row-capacity bound: for each future row r >= row+1,
 *              count columns c >= row+1 still compatible with row r's fixed prefix;
 *              their sum is an upper bound on rem_ones.
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

static int N, TARGET_R, ONLY_K, STOP_AT_FIRST;
static uint64_t nodes_visited = 0;
static uint64_t solutions_found = 0;
static uint32_t witness[20];
static uint32_t cur_row[20]; /* bit (N-1-j) is x_{i,j}, so uint32_t order == lex order */
static int MAX_PAIRS;

static inline uint32_t bit_of(int j) { return 1u << (N - 1 - j); }

static inline int min_uniform_pairs(int m, int total_ones) {
    if (total_ones <= 0) return 0;
    if (m <= 0) return 1000000;
    int q = total_ones / m;
    int r = total_ones % m;
    return r * (q + 1) * q / 2 + (m - r) * q * (q - 1) / 2;
}

static inline int min_final_pairs(int row, const int deg[20], int rem_ones) {
    int pairs = 0;
    for (int c = 0; c < row; c++) pairs += deg[c] * (deg[c] - 1) / 2;
    int freq[22];
    memset(freq, 0, sizeof(freq));
    int min_d = N;
    for (int c = row; c < N; c++) {
        freq[deg[c]]++;
        if (deg[c] < min_d) min_d = deg[c];
    }
    int left = rem_ones;
    for (int lv = min_d; lv <= N && left > 0; lv++) {
        int take = freq[lv] < left ? freq[lv] : left;
        freq[lv] -= take;
        freq[lv + 1] += take;
        left -= take;
    }
    if (left > 0) return 1000000;
    for (int lv = 0; lv <= N; lv++) {
        if (freq[lv]) pairs += freq[lv] * (lv * (lv - 1) / 2);
    }
    return pairs;
}

/* Sound submatrix check for remaining indices [start..N-1] */
static inline int submatrix_feasible(int start, int rem_ones, const uint32_t col_adj[20]) {
    int m = N - start;
    if (rem_ones < 0) return 0;
    if (rem_ones == 0) return 1;
    if (m <= 0 || rem_ones > m * m) return 0;

    uint32_t sub_mask = (1u << m) - 1u;
    int used_sub_pairs = 0;
    for (int r = start; r < N; r++) {
        /* Count neighbors of r strictly greater than r inside [start..N-1] */
        uint32_t lower_bits = (1u << (N - 1 - r)) - 1u;
        used_sub_pairs += __builtin_popcount(col_adj[r] & lower_bits);
    }
    int avail_sub_pairs = m * (m - 1) / 2 - used_sub_pairs;
    if (min_uniform_pairs(m, rem_ones) > avail_sub_pairs) return 0;

    /* Row-capacity bound: for each r in [start..N-1], its available cols in [start..N-1]
     * are those not already in col_adj[r] when row r already shares a col < start?
     * Careful! If row r shares a column j < start with row j', wait:
     * If r and c (both >= start) satisfy (col_adj[r] & bit_of(c)) != 0, does that
     * forbid x_{r, c} = 1?
     * CHECK CAREFULLY!
     * (col_adj[r] & bit_of(c)) != 0 means there is some j < start with x_{j,r}=1 AND x_{j,c}=1.
     * Can we STILL have x_{r,c} = 1?!
     * If x_{r,c} = 1, then row j has (r, c), and row r has (j, c) — rows j and r share ONLY column c!
     * What about x_{r,r} = 1? Then rows j and r share BOTH r and c (a quad!).
     * So (col_adj[r] & bit_of(c)) != 0 does NOT forbid x_{r,c} = 1 by itself!
     * What DOES forbid x_{r,c} = 1?
     * If there is some j < start with x_{r,j} = 1 AND x_{j,c} = 1 (a path r - j - c),
     * wait: that's the SAME as x_{j,r} = 1 AND x_{j,c} = 1! No! In row r and row j,
     * row r has 1 at col j (and col c if x_{r,c}=1), while row j has 1 at col r and col c:
     * they share ONLY col c unless x_{j,j} = 1!
     * What DOES forbid x_{r, c} = 1 is: there exists j < start such that row r and row j
     * ALREADY share some col t < start (i.e. popcount(pref[r] & cur_row[j]) == 1) AND x_{j, c} = 1!
     * That exact check is: */
    int cap_sum = 0;
    for (int r = start; r < N; r++) {
        uint32_t pref_r = 0;
        for (int j = 0; j < start; j++) {
            if (cur_row[j] & bit_of(r)) pref_r |= bit_of(j);
        }
        uint32_t av = sub_mask;
        for (int j = 0; j < start; j++) {
            int ov = __builtin_popcount(cur_row[j] & pref_r);
            if (ov > 1) return 0;
            if (ov == 1) av &= ~cur_row[j];
        }
        cap_sum += __builtin_popcount(av);
        if (cap_sum >= rem_ones) continue;
    }
    if (cap_sum < rem_ones) return 0;
    return 1;
}

static void dfs_row(int row, int placed_ones, const int deg_in[20], const uint32_t col_adj[20]);

static void gen_suffix(int row, int col, uint32_t rmask, uint32_t avail_mask,
                       int placed_ones, int deg[20], const uint32_t col_adj[20]) {
    if (STOP_AT_FIRST && solutions_found > 0) return;

    if (col == N) {
        if (rmask > cur_row[row - 1]) return;
        int rem_ones = TARGET_R - placed_ones;
        if (rem_ones < 0) return;
        if (min_final_pairs(row + 1, deg, rem_ones) > MAX_PAIRS) return;

        cur_row[row] = rmask;
        uint32_t new_adj[20];
        memcpy(new_adj, col_adj, sizeof(uint32_t) * N);
        uint32_t tmp = rmask;
        while (tmp) {
            int b = __builtin_ctz(tmp);
            tmp &= tmp - 1;
            int c = N - 1 - b;
            new_adj[c] |= rmask ^ (1u << b);
        }
        if (!submatrix_feasible(row + 1, rem_ones, new_adj)) return;

        dfs_row(row + 1, placed_ones, deg, new_adj);
        return;
    }

    uint32_t high_mask = ~((1u << (N - col)) - 1u);
    if ((rmask & high_mask) > (cur_row[row - 1] & high_mask)) return;

    uint32_t cb = bit_of(col);

    /* Branch 1: x_{row, col} = 1 */
    if (avail_mask & cb) {
        int add_ones = (col == row) ? 1 : 2;
        if (placed_ones + add_ones <= TARGET_R) {
            uint32_t new_rmask = rmask | cb;
            uint32_t next_high = ~((1u << (N - col - 1)) - 1u);
            if ((new_rmask & next_high) <= (cur_row[row - 1] & next_high)) {
                uint32_t next_avail = avail_mask & ~col_adj[col];
                deg[row] += 1;
                if (col > row) deg[col] += 1;
                gen_suffix(row, col + 1, new_rmask, next_avail,
                           placed_ones + add_ones, deg, col_adj);
                deg[row] -= 1;
                if (col > row) deg[col] -= 1;
            }
        }
    }

    /* Branch 2: x_{row, col} = 0 */
    gen_suffix(row, col + 1, rmask, avail_mask, placed_ones, deg, col_adj);
}

static void dfs_row(int row, int placed_ones, const int deg_in[20], const uint32_t col_adj[20]) {
    nodes_visited++;
    if (STOP_AT_FIRST && solutions_found > 0) return;

    if (row == N) {
        if (placed_ones == TARGET_R) {
            for (int i = 0; i < N; i++) {
                if (i > 0 && cur_row[i - 1] < cur_row[i]) return;
                for (int j = i + 1; j < N; j++) {
                    if (__builtin_popcount(cur_row[i] & cur_row[j]) > 1) return;
                }
            }
            solutions_found++;
            if (solutions_found == 1) {
                memcpy(witness, cur_row, sizeof(uint32_t) * N);
            }
        }
        return;
    }

    uint32_t pref = 0;
    for (int j = 0; j < row; j++) {
        if (cur_row[j] & bit_of(row)) pref |= bit_of(j);
    }

    uint32_t high_mask = ~((1u << (N - row)) - 1u);
    if ((pref & high_mask) > (cur_row[row - 1] & high_mask)) return;

    uint32_t avail = (1u << (N - row)) - 1u;
    for (int j = 0; j < row; j++) {
        int ov = __builtin_popcount(cur_row[j] & pref);
        if (ov > 1) return;
        if (ov == 1) avail &= ~cur_row[j];
    }

    int deg[20];
    memcpy(deg, deg_in, sizeof(int) * N);
    gen_suffix(row, row, pref, avail, placed_ones, deg, col_adj);
}

static int s_len[20];

static void enum_top_blocks(int k, int i, int used_cols, int zero_started) {
    if (STOP_AT_FIRST && solutions_found > 0) return;
    if (i == k) {
        memset(cur_row, 0, sizeof(cur_row));
        int deg[20];
        uint32_t col_adj[20];
        memset(deg, 0, sizeof(deg));
        memset(col_adj, 0, sizeof(col_adj));

        for (int c = 0; c < k; c++) cur_row[0] |= bit_of(c);
        int placed = k;
        deg[0] = k;
        for (int c = 1; c < k; c++) deg[c] = 1;

        int pos = k;
        for (int r = 1; r < k; r++) {
            cur_row[r] = bit_of(0);
            for (int t = 0; t < s_len[r]; t++) {
                int c = pos++;
                cur_row[r] |= bit_of(c);
                deg[r]++;
                deg[c]++;
            }
            placed += 1 + 2 * s_len[r];
        }

        int rem_ones = TARGET_R - placed;
        if (rem_ones < 0) return;
        if (min_final_pairs(k, deg, rem_ones) > MAX_PAIRS) return;

        for (int r = 0; r < k; r++) {
            uint32_t tmp = cur_row[r];
            while (tmp) {
                int b = __builtin_ctz(tmp);
                tmp &= tmp - 1;
                int c = N - 1 - b;
                col_adj[c] |= cur_row[r] ^ (1u << b);
            }
        }
        if (!submatrix_feasible(k, rem_ones, col_adj)) return;

        dfs_row(k, placed, deg, col_adj);
        return;
    }

    int rem_cols = (N - k) - used_cols;
    int max_s = zero_started ? 0 : rem_cols;
    for (int s = max_s; s >= 0; s--) {
        s_len[i] = s;
        enum_top_blocks(k, i + 1, used_cols + s, zero_started || (s == 0));
    }
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "Usage: %s N R [only_k (0=all)] [stop_at_first (1=yes,0=count)]\n", argv[0]);
        return 2;
    }
    N = atoi(argv[1]);
    TARGET_R = atoi(argv[2]);
    ONLY_K = (argc >= 4) ? atoi(argv[3]) : 0;
    STOP_AT_FIRST = (argc >= 5) ? atoi(argv[4]) : 1;
    MAX_PAIRS = N * (N - 1) / 2;

    if (ONLY_K) {
        enum_top_blocks(ONLY_K, 1, 0, 0);
    } else {
        /* Try all k in 1..N (order starting near sqrt(N)+1 finds witnesses fastest,
         * and for UNSAT all k in 1..N are exhausted completely). */
        int tried[21] = {0};
        int order[20], cnt = 0;
        for (int k = 4; k <= N; k++) { order[cnt++] = k; tried[k] = 1; }
        for (int k = 3; k >= 1; k--) if (!tried[k] && k <= N) order[cnt++] = k;
        for (int idx = 0; idx < cnt; idx++) {
            if (STOP_AT_FIRST && solutions_found > 0) break;
            enum_top_blocks(order[idx], 1, 0, 0);
        }
    }

    printf("N=%d R=%d only_k=%d solutions=%llu nodes=%llu\n",
           N, TARGET_R, ONLY_K,
           (unsigned long long)solutions_found,
           (unsigned long long)nodes_visited);
    if (solutions_found > 0) {
        printf("WITNESS:\n");
        for (int i = 0; i < N; i++) {
            for (int j = 0; j < N; j++) {
                putchar((witness[i] & bit_of(j)) ? '1' : '0');
            }
            putchar('\n');
        }
    }
    return 0;
}

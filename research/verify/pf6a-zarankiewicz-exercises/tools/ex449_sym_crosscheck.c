/*
 * Completely independent minimal second verifier for pf6a Exercise 449:
 * checks existence / exact solution counts of symmetric (x_{ij}=x_{ji})
 * n x n quad-free binary matrices with R ones obeying (185) and (186).
 *
 * Unlike ex449_sym_certify.c, this uses NO top-block parameterization and
 * NO submatrix pair-budget bound: it assigns rows 0..N-1 in order, tracking
 * the exact column-tie mask for (186) and checking ONLY:
 *   (1) symmetry x_{ij} = x_{ji};
 *   (2) exact (185) row lex nonincreasing and (186) column lex nonincreasing;
 *   (3) exact quad-free condition popcount(row[i] & row[j]) <= 1;
 *   (4) trivial full-matrix column-degree convexity bound sum C(d_c, 2) <= C(N, 2).
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

static int N, TARGET_R, ONLY_K;
static uint32_t row_mask[20];
static int deg[20];
static uint64_t nodes = 0, sols = 0;

static inline uint32_t bit_of(int j) { return 1u << (N - 1 - j); }

static inline int full_pair_lb(int start_col, int rem_ones) {
    int pairs = 0;
    for (int c = 0; c < start_col; c++) pairs += deg[c] * (deg[c] - 1) / 2;
    int freq[22] = {0};
    int mn = N;
    for (int c = start_col; c < N; c++) {
        freq[deg[c]]++;
        if (deg[c] < mn) mn = deg[c];
    }
    int left = rem_ones;
    for (int lv = mn; lv <= N && left > 0; lv++) {
        int take = freq[lv] < left ? freq[lv] : left;
        freq[lv] -= take;
        freq[lv + 1] += take;
        left -= take;
    }
    if (left > 0) return 1000000;
    for (int lv = 0; lv <= N; lv++) pairs += freq[lv] * (lv * (lv - 1) / 2);
    return pairs;
}

static void search_row(int r, int placed, uint32_t col_tie);

/* col_tie bit j (0 <= j < N-1) is 1 iff cols j and j+1 are equal on rows 0..r-1. */
static void fill_cols(int r, int c, uint32_t cur, uint32_t forb, int placed,
                      uint32_t col_tie, uint32_t next_tie) {
    if (c == N) {
        if (r == 0 && ONLY_K > 0 && __builtin_popcount(cur) != ONLY_K) return;
        if (r > 0 && cur > row_mask[r - 1]) return;
        int rem = TARGET_R - placed;
        if (rem < 0 || rem > (N - 1 - r) * (N - 1 - r)) return;
        if (full_pair_lb(r + 1, rem) > N * (N - 1) / 2) return;
        row_mask[r] = cur;
        search_row(r + 1, placed, next_tie);
        return;
    }

    uint32_t b = bit_of(c);
    uint32_t hi = ~((1u << (N - c - 1)) - 1u);
    int prev_bit = (c > 0) ? ((cur & bit_of(c - 1)) != 0) : 1;
    int tied_with_prev = (c > 0) && ((col_tie >> (c - 1)) & 1u);

    /* Option 1: set x_{r,c} = 1 (allowed only if not (tied_with_prev && prev_bit == 0)) */
    if (!(forb & b) && !(tied_with_prev && prev_bit == 0)) {
        int add = (c == r) ? 1 : 2;
        uint32_t ncur = cur | b;
        if (placed + add <= TARGET_R && (r == 0 || (ncur & hi) <= (row_mask[r - 1] & hi))) {
            int ok = 1;
            uint32_t nforb = forb;
            for (int j = 0; j < r; j++) {
                if (row_mask[j] & b) {
                    int ov = __builtin_popcount(row_mask[j] & ncur);
                    if (ov > 1) { ok = 0; break; }
                    if (ov == 1) nforb |= row_mask[j];
                }
            }
            if (ok) {
                uint32_t nt = next_tie;
                if (tied_with_prev && prev_bit == 1) nt |= (1u << (c - 1));
                deg[r]++;
                if (c > r) deg[c]++;
                fill_cols(r, c + 1, ncur, nforb, placed + add, col_tie, nt);
                deg[r]--;
                if (c > r) deg[c]--;
            }
        }
    }

    /* Option 2: set x_{r,c} = 0 */
    if (r == 0 || (cur & hi) <= (row_mask[r - 1] & hi)) {
        uint32_t nt = next_tie;
        if (tied_with_prev && prev_bit == 0) nt |= (1u << (c - 1));
        fill_cols(r, c + 1, cur, forb, placed, col_tie, nt);
    }
}

static void search_row(int r, int placed, uint32_t col_tie) {
    nodes++;
    if (r == N) {
        if (placed == TARGET_R) {
            for (int i = 0; i < N; i++) {
                if (i > 0 && row_mask[i] > row_mask[i - 1]) return;
                for (int j = i + 1; j < N; j++) {
                    if (__builtin_popcount(row_mask[i] & row_mask[j]) > 1) return;
                }
            }
            sols++;
        }
        return;
    }

    uint32_t pref = 0;
    for (int j = 0; j < r; j++) {
        if (row_mask[j] & bit_of(r)) pref |= bit_of(j);
    }
    uint32_t hi = ~((1u << (N - r)) - 1u);
    if (r > 0 && (pref & hi) > (row_mask[r - 1] & hi)) return;

    /* Check (186) on fixed prefix cols 0..r-1 and build initial next_tie for j < r-1 */
    uint32_t next_tie = 0;
    for (int j = 0; j < r - 1; j++) {
        if ((col_tie >> j) & 1u) {
            int b0 = (pref & bit_of(j)) != 0;
            int b1 = (pref & bit_of(j + 1)) != 0;
            if (b0 < b1) return;
            if (b0 == b1) next_tie |= (1u << j);
        }
    }

    uint32_t forb = 0;
    for (int j = 0; j < r; j++) {
        int ov = __builtin_popcount(row_mask[j] & pref);
        if (ov > 1) return;
        if (ov == 1) forb |= row_mask[j];
    }
    fill_cols(r, r, pref, forb, placed, col_tie, next_tie);
}

int main(int argc, char **argv) {
    if (argc < 3) return 2;
    N = atoi(argv[1]);
    TARGET_R = atoi(argv[2]);
    ONLY_K = (argc >= 4) ? atoi(argv[3]) : 0;
    uint32_t init_tie = (N > 1) ? ((1u << (N - 1)) - 1u) : 0u;
    fill_cols(0, 0, 0, 0, 0, init_tie, 0);
    printf("CROSSCHECK N=%d R=%d only_k=%d sols=%llu nodes=%llu\n",
           N, TARGET_R, ONLY_K, (unsigned long long)sols, (unsigned long long)nodes);
    return 0;
}

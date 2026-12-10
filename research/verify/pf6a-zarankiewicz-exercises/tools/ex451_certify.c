/*
 * Independent solver-free exhaustive certifier for pf6a Exercise 451:
 * Fix Color 0 to the unique 10 x 10 quad-free design of 34 incidences
 * (Exercise 450). Exhaustively enumerate ALL 2-colorings of the remaining
 * 66 cells into Color 1 and Color 2 such that neither Color 1 nor Color 2
 * contains a 2x2 monochromatic rectangle.
 *
 * Uses ONLY 100% lossless exact constraints:
 *   1. Exact pair-budget bound: sum_{r} [C(a_r, 2) + C(k_r - a_r, 2)] <= 2*C(10, 2) = 90,
 *      with minimum per unplaced row of 6 (for k_r=6) or 9 (for k_r=7).
 *   2. Exact forward-checking + MRV (pick the unplaced row with fewest valid
 *      submasks consistent with current adj1, adj2 and remaining pair slack).
 *   3. Zero heuristic pruning, zero SAT solver, zero symmetry breaking (every
 *      valid 2-coloring of all 66 cells is counted exactly once).
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

static uint16_t C0[10];
static uint16_t FREE_MASK[10];
static int ROW_COLS[10][10];
static int ROW_K[10];
static int ROW_MIN_PAIRS[10];
static uint16_t ALL_S1[10][128];
static uint16_t ALL_S2[10][128];
static int ALL_PADD[10][128];
static int ALL_C1[10][128];

static uint64_t count_by_c1[67];
static uint64_t nodes_visited = 0;

static void dfs(int placed_mask, int c1_sum, int pairs1, int pairs2, int rem_min_pairs,
                const uint16_t adj1[10], const uint16_t adj2[10]) {
    nodes_visited++;
    if (placed_mask == 1023) {
        count_by_c1[c1_sum]++;
        return;
    }

    int slack = 90 - (pairs1 + pairs2 + rem_min_pairs);
    if (slack < 0) return;

    /* Forward-check every unplaced row and pick the MRV row (fewest valid choices) */
    int best_r = -1;
    int best_cnt = 1000;
    uint16_t best_list[128];

    for (int r = 0; r < 10; r++) {
        if (placed_mask & (1 << r)) continue;
        int lim = 1 << ROW_K[r];
        int max_padd = ROW_MIN_PAIRS[r] + slack;
        int cnt = 0;
        uint16_t valid_idx[128];

        for (int idx = 0; idx < lim; idx++) {
            int padd = ALL_PADD[r][idx];
            if (padd > max_padd) continue;
            uint16_t s1 = ALL_S1[r][idx];
            uint16_t s2 = ALL_S2[r][idx];
            int p1 = ALL_C1[r][idx] * (ALL_C1[r][idx] - 1) / 2;
            int c2 = ROW_K[r] - ALL_C1[r][idx];
            int p2 = c2 * (c2 - 1) / 2;
            if (pairs1 + p1 > 45 || pairs2 + p2 > 45) continue;

            int ok = 1;
            uint16_t t = s1;
            while (t) {
                int c = __builtin_ctz(t);
                t &= t - 1;
                if (adj1[c] & s1) { ok = 0; break; }
            }
            if (!ok) continue;
            t = s2;
            while (t) {
                int c = __builtin_ctz(t);
                t &= t - 1;
                if (adj2[c] & s2) { ok = 0; break; }
            }
            if (!ok) continue;

            valid_idx[cnt++] = (uint16_t)idx;
            if (cnt >= best_cnt) break; /* no need to finish if already worse than best_r */
        }

        if (cnt == 0) return; /* dead end! */
        if (cnt < best_cnt) {
            best_cnt = cnt;
            best_r = r;
            for (int i = 0; i < cnt; i++) best_list[i] = valid_idx[i];
            if (best_cnt == 1) break; /* forced move */
        }
    }

    int r = best_r;
    int next_rem_min = rem_min_pairs - ROW_MIN_PAIRS[r];
    for (int i = 0; i < best_cnt; i++) {
        int idx = best_list[i];
        uint16_t s1 = ALL_S1[r][idx];
        uint16_t s2 = ALL_S2[r][idx];
        int c1 = ALL_C1[r][idx];
        int c2 = ROW_K[r] - c1;
        int p1 = c1 * (c1 - 1) / 2;
        int p2 = c2 * (c2 - 1) / 2;

        uint16_t nadj1[10], nadj2[10];
        for (int c = 0; c < 10; c++) {
            nadj1[c] = adj1[c];
            nadj2[c] = adj2[c];
        }
        uint16_t t = s1;
        while (t) {
            int c = __builtin_ctz(t);
            t &= t - 1;
            nadj1[c] |= (uint16_t)(s1 ^ (1u << c));
        }
        t = s2;
        while (t) {
            int c = __builtin_ctz(t);
            t &= t - 1;
            nadj2[c] |= (uint16_t)(s2 ^ (1u << c));
        }
        dfs(placed_mask | (1 << r), c1_sum + c1, pairs1 + p1, pairs2 + p2,
            next_rem_min, nadj1, nadj2);
    }
}

int main(void) {
    const int lines[10][4] = {
        {0, 4, 5, 6},  /* A */
        {1, 4, 7, 8},  /* B */
        {2, 5, 7, 9},  /* C */
        {3, 6, 8, 9},  /* D */
        {0, 1, 9, -1}, /* AB */
        {0, 2, 8, -1}, /* AC */
        {0, 3, 7, -1}, /* AD */
        {1, 2, 6, -1}, /* BC */
        {1, 3, 5, -1}, /* BD */
        {2, 3, 4, -1}, /* CD */
    };
    for (int col = 0; col < 10; col++) {
        for (int t = 0; t < 4; t++) {
            int pt = lines[col][t];
            if (pt >= 0) C0[pt] |= (uint16_t)(1u << col);
        }
    }
    int total_min_pairs = 0;
    for (int r = 0; r < 10; r++) {
        FREE_MASK[r] = (uint16_t)(((1u << 10) - 1u) ^ C0[r]);
        int k = 0;
        for (int c = 0; c < 10; c++) {
            if (FREE_MASK[r] & (1u << c)) ROW_COLS[r][k++] = c;
        }
        ROW_K[r] = k;
        int a = k / 2, b = k - a;
        ROW_MIN_PAIRS[r] = a * (a - 1) / 2 + b * (b - 1) / 2;
        total_min_pairs += ROW_MIN_PAIRS[r];

        int lim = 1 << k;
        for (int sub = 0; sub < lim; sub++) {
            uint16_t s1 = 0, s2 = 0;
            int c1 = 0;
            for (int i = 0; i < k; i++) {
                if (sub & (1 << i)) { s1 |= (uint16_t)(1u << ROW_COLS[r][i]); c1++; }
                else                { s2 |= (uint16_t)(1u << ROW_COLS[r][i]); }
            }
            int c2 = k - c1;
            ALL_S1[r][sub] = s1;
            ALL_S2[r][sub] = s2;
            ALL_C1[r][sub] = c1;
            ALL_PADD[r][sub] = c1 * (c1 - 1) / 2 + c2 * (c2 - 1) / 2;
        }
    }

    uint16_t adj1[10] = {0}, adj2[10] = {0};
    dfs(0, 0, 0, 0, total_min_pairs, adj1, adj2);

    uint64_t total = 0, odd_total = 0;
    printf("nodes_visited=%llu\n", (unsigned long long)nodes_visited);
    for (int s = 0; s <= 66; s++) {
        if (count_by_c1[s] > 0) {
            printf("c1=%d c2=%d count=%llu\n", s, 66 - s, (unsigned long long)count_by_c1[s]);
            total += count_by_c1[s];
            if (s & 1) odd_total += count_by_c1[s];
        }
    }
    printf("total_valid_2colorings=%llu\n", (unsigned long long)total);
    printf("odd_c1_total=%llu\n", (unsigned long long)odd_total);
    return 0;
}

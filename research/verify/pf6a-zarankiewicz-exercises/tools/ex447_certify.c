/*
 * Independent solver-free exhaustive certifier for pf6a Exercise 447:
 * Maximum number of edges in a girth >= 8 subgraph of K_{m, n}.
 *
 * Exact characterization of girth >= 8 for an m x n bipartite graph (m rows, n cols):
 * Maintain the simple graph H on {0, ..., n-1} whose edges are all pairs {c1, c2}
 * that co-occur in some already-placed row.
 * Placing a new row with column bitmask S preserves girth >= 8 iff:
 *   (1) No two distinct c1, c2 in S are adjacent in H (no C_4);
 *   (2) No two distinct c1, c2 in S share a common neighbor in H (no C_6).
 *
 * Completeness of symmetry breaking:
 *   - Permute rows so row weights satisfy r_0 >= r_1 >= ... >= r_{m-1}.
 *   - Among rows of equal weight, enforce descending bitmask order (since permuting
 *     rows of equal weight preserves girth and row-weight order).
 *   - For row 0, permute columns so its r_0 ones occupy columns 0..r_0-1.
 *   - For row 1, its overlap with {0..r_0-1} is at most 1 (no C_4); permute
 *     columns within {0..r_0-1} so any overlap is at col 0, and within {r_0..n-1}
 *     so its remaining ones occupy the lowest indices starting at r_0.
 *
 * Notice this uses NO heuristic pruning, NO SAT solver, and NO unproven lex
 * assumption; every isomorphism class of girth >= 8 subgraphs of K_{m,n} with
 * E edges has at least one representative visited by this search.
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

static int M, N, TARGET_E;
static uint64_t nodes_visited = 0;
static int solutions_found = 0;
static int witness_rows[16];
static int cur_rows[16];
static int popcnt[1 << 12];
static int masks_by_w[13][1 << 12];
static int masks_cnt[13];

static void dfs(int row, int rem_e, int max_w, int prev_w, int prev_mask,
                const uint16_t adj[12]) {
    nodes_visited++;
    int rem_rows = M - row;
    if (rem_e == 0) {
        solutions_found++;
        if (solutions_found == 1) {
            for (int i = 0; i < row; i++) witness_rows[i] = cur_rows[i];
            for (int i = row; i < M; i++) witness_rows[i] = 0;
        }
        return;
    }
    if (rem_rows == 0) return;
    if (rem_rows * max_w < rem_e) return;

    int min_w = (rem_e + rem_rows - 1) / rem_rows;
    int hi_w = max_w < rem_e ? max_w : rem_e;

    for (int w = hi_w; w >= min_w; w--) {
        if (row == 0) {
            /* Row 0 canonically uses columns 0..w-1 */
            int s = (1 << w) - 1;
            uint16_t nadj[12];
            for (int c = 0; c < N; c++) nadj[c] = adj[c];
            for (int c = 0; c < w; c++) nadj[c] |= (uint16_t)(s ^ (1 << c));
            cur_rows[0] = s;
            dfs(1, rem_e - w, w, w, s, nadj);
            if (solutions_found > 0 && TARGET_E < 0) return;
            continue;
        }

        if (row == 1) {
            /* Row 1 overlaps {0..r0-1} in either 0 or 1 column.
             * By column symmetry inside {0..r0-1} and inside {r0..N-1},
             * we need only test 2 canonical masks for each w. */
            int r0 = prev_w;
            for (int ov = 0; ov <= 1 && ov <= r0; ov++) {
                int need_outside = w - ov;
                if (need_outside < 0 || r0 + need_outside > N) continue;
                int s = (ov ? 1 : 0) | (((1 << need_outside) - 1) << r0);
                /* Check girth >= 8 against adj (trivially ok for row 1 since ov <= 1) */
                uint16_t nadj[12];
                for (int c = 0; c < N; c++) nadj[c] = adj[c];
                for (int c = 0; c < N; c++) {
                    if (s & (1 << c)) nadj[c] |= (uint16_t)(s ^ (1 << c));
                }
                cur_rows[1] = s;
                /* Note: since we canonicalized row 1's columns, equal-weight
                 * row-order pruning is skipped between row 0 and row 1; safe! */
                dfs(2, rem_e - w, w, w, s, nadj);
            }
            continue;
        }

        /* Precompute forbidden neighbor masks: if we pick c, we forbid adj[c] and dist-2(c) */
        uint16_t forb[12];
        for (int c = 0; c < N; c++) {
            uint16_t f = adj[c];
            uint16_t nb = adj[c];
            while (nb) {
                int u = __builtin_ctz(nb);
                nb &= nb - 1;
                f |= adj[u];
            }
            f &= ~(uint16_t)(1 << c);
            forb[c] = f;
        }

        int cnt = masks_cnt[w];
        const int *mlist = masks_by_w[w];
        for (int idx = 0; idx < cnt; idx++) {
            int s = mlist[idx];
            if (row >= 3 && w == prev_w && s > prev_mask) continue;

            /* Check that s is valid: for every c in s, (s & forb[c]) == 0 */
            int ok = 1;
            int tmp = s;
            while (tmp) {
                int c = __builtin_ctz(tmp);
                tmp &= tmp - 1;
                if (s & forb[c]) { ok = 0; break; }
            }
            if (!ok) continue;

            uint16_t nadj[12];
            for (int c = 0; c < N; c++) nadj[c] = adj[c];
            tmp = s;
            while (tmp) {
                int c = __builtin_ctz(tmp);
                tmp &= tmp - 1;
                nadj[c] |= (uint16_t)(s ^ (1 << c));
            }
            cur_rows[row] = s;
            dfs(row + 1, rem_e - w, w, w, s, nadj);
        }
    }
}

int main(int argc, char **argv) {
    if (argc != 4) {
        fprintf(stderr, "Usage: %s M N E\n", argv[0]);
        return 2;
    }
    M = atoi(argv[1]);
    N = atoi(argv[2]);
    TARGET_E = atoi(argv[3]);
    if (M > 12 || N > 12) {
        fprintf(stderr, "M, N must be <= 12\n");
        return 2;
    }
    for (int s = 0; s < (1 << N); s++) {
        popcnt[s] = __builtin_popcount(s);
        masks_by_w[popcnt[s]][masks_cnt[popcnt[s]]++] = s;
    }
    uint16_t adj[12] = {0};
    dfs(0, TARGET_E, N, N + 1, 1 << N, adj);
    printf("M=%d N=%d E=%d solutions=%d nodes=%llu\n",
           M, N, TARGET_E, solutions_found, (unsigned long long)nodes_visited);
    if (solutions_found > 0) {
        printf("WITNESS:");
        for (int i = 0; i < M; i++) {
            printf(" ");
            for (int c = 0; c < N; c++) putchar((witness_rows[i] & (1 << c)) ? '1' : '0');
        }
        printf("\n");
    }
    return 0;
}

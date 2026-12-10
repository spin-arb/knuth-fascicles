/*
 * Independent solver-free verifier for Claim C4 (pf6a Section 7.2.2.2 Ex. 54):
 *   Exact maximum paired row count R*(M) for which an M-term DNF (of arbitrary
 *   term lengths) satisfies f(u_k) = 1 (1 <= k <= R) and f(v_l) = 0 (1 <= l <= R),
 *   where u_k, v_l are the consecutive 20-bit blocks of pi/4 and e/4.
 *
 *   Knuth's printed claims (pf6a pp.193-194, ans 54):
 *     (a) M = 3: R = 16 possible (witness printed), R = 17 IMPOSSIBLE.
 *     (b) M = 4: R = 20 possible (eq. 27),          R = 21 IMPOSSIBLE.
 *     (c) M = 5: R = 28 possible (witness printed), R = 29 IMPOSSIBLE.
 *
 * Proof method (100% solver-free):
 *   Lemma (Maximal Valid Cube Reduction):
 *     For U = {u_0,...,u_{R-1}} and V = {v_0,...,v_{R-1}}, a nonempty subset
 *     S subseteq U is coverable by SOME conjunction of literals avoiding all v in V
 *     iff the tightest conjunction cube(S) (forcing every bit position where all
 *     u in S agree) vanishes on every v in V.
 *     Hence an M-term DNF (of arbitrary term lengths) exists iff U can be covered
 *     by M sets from M_R, the family of inclusion-maximal valid subsets of U.
 *
 *   We enumerate ALL closed valid subsets via recursive DFS over sorted indices
 *   (pruning immediately whenever cube(S) covers any v in V, since adding more
 *   elements to S can only weaken cube(S) and thus can never un-cover that v).
 *   We filter to inclusion-maximal valid subsets M_R, verify M_R's soundness and
 *   maximality, and run exact branch-and-bound set cover (branching on the
 *   uncovered element u with fewest covering sets in M_R, plus greedy-size
 *   upper bound pruning: if remaining_uncovered > remaining_terms * max_set_size
 *   on remaining sets, prune).
 *
 *   For R = 17, we ALSO independently cross-check the maximal valid subsets by
 *   naive exhaustive enumeration over all 2^17 - 1 nonempty subsets!
 *
 * Pure C99, standard library only.
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

#define MAX_R 40
#define ALL20 ((1u << 20) - 1u)

static uint32_t U_ALL[MAX_R], V_ALL[MAX_R];
static int N_LOADED = 0;

static inline int cube_hits_any_v(uint32_t ones_mask, uint32_t zeros_mask, int R) {
    /* A vector v matches cube(ones_mask, zeros_mask) iff:
     *   (v & ones_mask) == ones_mask  AND  ((~v) & zeros_mask) == zeros_mask
     */
    for (int i = 0; i < R; i++) {
        uint32_t v = V_ALL[i];
        if ((v & ones_mask) == ones_mask && ((~v) & zeros_mask) == zeros_mask) {
            return 1;
        }
    }
    return 0;
}

static inline uint64_t closure_of_cube(uint32_t ones_mask, uint32_t zeros_mask, int R) {
    uint64_t mask = 0;
    for (int i = 0; i < R; i++) {
        uint32_t u = U_ALL[i];
        if ((u & ones_mask) == ones_mask && ((~u) & zeros_mask) == zeros_mask) {
            mask |= (1ULL << i);
        }
    }
    return mask;
}

/* Dynamic array of valid subsets */
typedef struct {
    uint64_t *items;
    size_t len;
    size_t cap;
} MaskVec;

static void mv_init(MaskVec *mv) {
    mv->cap = 1024;
    mv->len = 0;
    mv->items = (uint64_t *)malloc(mv->cap * sizeof(uint64_t));
}

static void mv_push(MaskVec *mv, uint64_t x) {
    if (mv->len == mv->cap) {
        mv->cap *= 2;
        mv->items = (uint64_t *)realloc(mv->items, mv->cap * sizeof(uint64_t));
    }
    mv->items[mv->len++] = x;
}

static void mv_free(MaskVec *mv) {
    free(mv->items);
    mv->items = NULL;
    mv->len = mv->cap = 0;
}

static int cmp_u64_desc_pop(const void *a, const void *b) {
    uint64_t x = *(const uint64_t *)a;
    uint64_t y = *(const uint64_t *)b;
    int px = __builtin_popcountll(x);
    int py = __builtin_popcountll(y);
    if (px != py) return py - px;
    if (x < y) return -1;
    if (x > y) return 1;
    return 0;
}

/*
 * Generate ALL closed valid subsets using canonical closure DFS:
 * At state (closed_mask, ones_mask, zeros_mask, start_idx),
 * every element < start_idx that belongs to closed_mask is already included.
 * For each i in [start_idx, R-1] not already in closed_mask:
 *   new_ones  = ones_mask & U[i]
 *   new_zeros = zeros_mask & (~U[i] & ALL20)
 *   if cube(new_ones, new_zeros) hits any v in V[0..R-1]: prune!
 *   new_closed = closure(new_ones, new_zeros)
 *   canonicality check: if new_closed contains any j < i that was NOT in closed_mask,
 *     then this closed set was already generated via branch j, so skip!
 *   Otherwise record new_closed and recurse from i + 1.
 *
 * Theorem (Ganter / Kuznetsov canonical closure enumeration):
 *   Every nonempty closed valid subset is generated EXACTLY ONCE.
 */
static uint64_t g_dfs_calls = 0;

static void enum_closed_valid(
    int R,
    uint64_t closed_mask,
    uint32_t ones_mask,
    uint32_t zeros_mask,
    int start_idx,
    MaskVec *out
) {
    g_dfs_calls++;
    for (int i = start_idx; i < R; i++) {
        if ((closed_mask >> i) & 1ULL) continue;
        uint32_t no = ones_mask & U_ALL[i];
        uint32_t nz = zeros_mask & ((~U_ALL[i]) & ALL20);
        if (cube_hits_any_v(no, nz, R)) continue;
        uint64_t nc = closure_of_cube(no, nz, R);
        /* Canonicality test: no newly added element j < i */
        uint64_t added_before_i = (nc & ~closed_mask) & ((1ULL << i) - 1ULL);
        if (added_before_i != 0) continue;
        mv_push(out, nc);
        enum_closed_valid(R, nc, no, nz, i + 1, out);
    }
}

/* Filter closed valid subsets to inclusion-maximal valid subsets */
static void filter_maximal(const MaskVec *closed, MaskVec *maximal) {
    /* Sort by descending popcount: a set can only be a subset of an earlier (strictly larger) set */
    uint64_t *sorted = (uint64_t *)malloc(closed->len * sizeof(uint64_t));
    memcpy(sorted, closed->items, closed->len * sizeof(uint64_t));
    qsort(sorted, closed->len, sizeof(uint64_t), cmp_u64_desc_pop);

    for (size_t i = 0; i < closed->len; i++) {
        uint64_t s = sorted[i];
        int dominated = 0;
        for (size_t j = 0; j < maximal->len; j++) {
            if ((s & maximal->items[j]) == s) {
                dominated = 1;
                break;
            }
        }
        if (!dominated) {
            mv_push(maximal, s);
        }
    }
    free(sorted);
}

/* Exact branch-and-bound set cover */
typedef struct {
    int R;
    const uint64_t *sets;
    int n_sets;
    int *inc_list[MAX_R];
    int inc_len[MAX_R];
    int max_set_size;
    uint64_t nodes;
    int chosen[16];
    int sol[16];
    int found;
} SetCoverCtx;

static void sc_search(SetCoverCtx *ctx, uint64_t uncov, int depth, int limit) {
    ctx->nodes++;
    if (uncov == 0) {
        ctx->found = 1;
        for (int i = 0; i < depth; i++) ctx->sol[i] = ctx->chosen[i];
        return;
    }
    int rem_terms = limit - depth;
    if (rem_terms == 0) return;

    int rem_elems = __builtin_popcountll(uncov);
    /* Global upper bound: cannot cover more than rem_terms * max_set_size */
    if (rem_elems > rem_terms * ctx->max_set_size) return;

    /* Tighter bound: compute max gain among sets covering any uncovered element?
     * Even simpler & exact: pick uncovered element u with fewest sets in inc_list[u].
     * Also compute max intersection with uncov among sets available if rem_terms == 1.
     */
    if (rem_terms == 1) {
        /* Exact check: does any single set covering the first uncovered bit cover all of uncov? */
        int u0 = __builtin_ctzll(uncov);
        for (int k = 0; k < ctx->inc_len[u0]; k++) {
            int si = ctx->inc_list[u0][k];
            if ((ctx->sets[si] & uncov) == uncov) {
                ctx->chosen[depth] = si;
                ctx->found = 1;
                for (int i = 0; i <= depth; i++) ctx->sol[i] = ctx->chosen[i];
                return;
            }
        }
        return;
    }

    /* Pick uncovered element with minimum number of covering sets */
    int best_u = -1;
    int best_cnt = 1000000000;
    uint64_t tmp = uncov;
    while (tmp) {
        int u = __builtin_ctzll(tmp);
        tmp &= tmp - 1;
        if (ctx->inc_len[u] < best_cnt) {
            best_cnt = ctx->inc_len[u];
            best_u = u;
        }
    }

    /* Try every maximal set covering best_u (already ordered by descending popcount!) */
    for (int k = 0; k < ctx->inc_len[best_u]; k++) {
        int si = ctx->inc_list[best_u][k];
        ctx->chosen[depth] = si;
        sc_search(ctx, uncov & ~ctx->sets[si], depth + 1, limit);
        if (ctx->found) return;
    }
}

static void print_cube_term(uint64_t smask, int R) {
    uint32_t ones = ALL20, zeros = ALL20;
    for (int i = 0; i < R; i++) {
        if ((smask >> i) & 1ULL) {
            ones &= U_ALL[i];
            zeros &= (~U_ALL[i]) & ALL20;
        }
    }
    for (int j = 1; j <= 20; j++) {
        uint32_t bit = 1u << (20 - j);
        if (ones & bit) {
            printf("x%d", j);
        } else if (zeros & bit) {
            printf("~x%d", j);
        }
    }
}

static void verify_instance(int M, int R, int do_naive_crosscheck) {
    struct timespec t0, t1;
    clock_gettime(CLOCK_MONOTONIC, &t0);

    MaskVec closed, maximal;
    mv_init(&closed);
    mv_init(&maximal);
    g_dfs_calls = 0;
    enum_closed_valid(R, 0ULL, ALL20, ALL20, 0, &closed);
    filter_maximal(&closed, &maximal);

    /* Sanity check: every maximal set must indeed avoid all v_0..v_{R-1}, and no single
     * added element from U[0..R-1] can keep it valid! */
    for (size_t i = 0; i < maximal.len; i++) {
        uint64_t sm = maximal.items[i];
        uint32_t o = ALL20, z = ALL20;
        for (int r = 0; r < R; r++) {
            if ((sm >> r) & 1ULL) {
                o &= U_ALL[r];
                z &= (~U_ALL[r]) & ALL20;
            }
        }
        if (cube_hits_any_v(o, z, R)) {
            fprintf(stderr, "ERROR: maximal set %zu hits a v!\n", i);
            exit(2);
        }
        for (int r = 0; r < R; r++) {
            if (!((sm >> r) & 1ULL)) {
                uint32_t no = o & U_ALL[r];
                uint32_t nz = z & ((~U_ALL[r]) & ALL20);
                if (!cube_hits_any_v(no, nz, R)) {
                    fprintf(stderr, "ERROR: set %zu is NOT maximal (can add u_%d)!\n", i, r + 1);
                    exit(2);
                }
            }
        }
    }

    if (do_naive_crosscheck) {
        /* Independent brute-force check over all 2^R - 1 nonempty subsets */
        MaskVec naive_valid, naive_max;
        mv_init(&naive_valid);
        mv_init(&naive_max);
        for (uint64_t s = 1; s < (1ULL << R); s++) {
            uint32_t o = ALL20, z = ALL20;
            uint64_t t = s;
            while (t) {
                int r = __builtin_ctzll(t);
                t &= t - 1;
                o &= U_ALL[r];
                z &= (~U_ALL[r]) & ALL20;
            }
            if (!cube_hits_any_v(o, z, R)) {
                mv_push(&naive_valid, s);
            }
        }
        filter_maximal(&naive_valid, &naive_max);
        if (naive_max.len != maximal.len) {
            fprintf(stderr, "NAIVE CROSSCHECK FAILED: %zu vs %zu\n", naive_max.len, maximal.len);
            exit(3);
        }
        for (size_t i = 0; i < maximal.len; i++) {
            if (naive_max.items[i] != maximal.items[i]) {
                fprintf(stderr, "NAIVE CROSSCHECK MISMATCH at %zu\n", i);
                exit(3);
            }
        }
        printf("  [crosscheck] Naive 2^%d subset enumeration matches canonical closure EXACTLY (%zu valid subsets, %zu maximal)\n",
               R, naive_valid.len, naive_max.len);
        mv_free(&naive_valid);
        mv_free(&naive_max);
    }

    /* Build SetCoverCtx */
    SetCoverCtx ctx;
    memset(&ctx, 0, sizeof(ctx));
    ctx.R = R;
    ctx.sets = maximal.items;
    ctx.n_sets = (int)maximal.len;
    ctx.max_set_size = (maximal.len > 0) ? __builtin_popcountll(maximal.items[0]) : 0;

    for (int u = 0; u < R; u++) {
        ctx.inc_list[u] = (int *)malloc(maximal.len * sizeof(int));
        ctx.inc_len[u] = 0;
        for (int si = 0; si < ctx.n_sets; si++) {
            if ((maximal.items[si] >> u) & 1ULL) {
                ctx.inc_list[u][ctx.inc_len[u]++] = si;
            }
        }
    }

    uint64_t FULL = (1ULL << R) - 1ULL;
    sc_search(&ctx, FULL, 0, M);

    clock_gettime(CLOCK_MONOTONIC, &t1);
    double elapsed = (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec);

    printf("[C4] M=%d, R=%2d: closed_valid=%zu, maximal=%zu, max_cube_cov=%d, sc_nodes=%llu, time=%.4fs -> %s\n",
           M, R, closed.len, maximal.len, ctx.max_set_size,
           (unsigned long long)ctx.nodes, elapsed,
           ctx.found ? "SAT (exists M-term DNF)" : "UNSAT (CERTIFIED NO M-term DNF of ANY length)");

    if (ctx.found) {
        /* Independent verification of the witness found */
        uint64_t covered = 0;
        printf("  witness (%d terms): ", M);
        for (int i = 0; i < M; i++) {
            uint64_t sm = maximal.items[ctx.sol[i]];
            covered |= sm;
            if (i > 0) printf(" | ");
            print_cube_term(sm, R);
        }
        printf("\n");
        if (covered != FULL) {
            fprintf(stderr, "ERROR: witness does not cover all U!\n");
            exit(4);
        }
    }

    for (int u = 0; u < R; u++) free(ctx.inc_list[u]);
    mv_free(&closed);
    mv_free(&maximal);
}

int main(void) {
    FILE *fp = fopen("research/verify/pf6a-boolean-learning-table-2/data/pi-e-blocks.tsv", "r");
    if (!fp) {
        perror("open pi-e-blocks.tsv");
        return 1;
    }
    char line[256];
    if (!fgets(line, sizeof(line), fp)) return 1;
    while (N_LOADED < MAX_R) {
        int row;
        char us[32], vs[32];
        unsigned ui, vi;
        if (fscanf(fp, "%d %31s %31s %u %u", &row, us, vs, &ui, &vi) != 5) break;
        U_ALL[N_LOADED] = ui;
        V_ALL[N_LOADED] = vi;
        N_LOADED++;
    }
    fclose(fp);
    printf("Loaded %d rows of (u_k, v_k) from pi-e-blocks.tsv\n", N_LOADED);

    /* Exercise 54(a): M = 3, R = 16 (SAT) and R = 17 (UNSAT) */
    verify_instance(3, 16, 1);
    verify_instance(3, 17, 1);

    /* Exercise 54(b): M = 4, R = 20 (SAT) and R = 21 (UNSAT) */
    verify_instance(4, 20, 1);
    verify_instance(4, 21, 0);

    /* Exercise 54(c): M = 5, R = 28 (SAT) and R = 29 (UNSAT) */
    verify_instance(5, 28, 0);
    verify_instance(5, 29, 0);

    return 0;
}

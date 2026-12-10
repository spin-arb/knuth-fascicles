/*
 * Independent, non-SAT exact combinatorial verifier for McGregor graphs G_n.
 *
 * Uses NO SAT solver and NO CNF encoding:
 *   1. Re-implements the edge generation of Knuth's mcgregor-graph.w directly in C
 *      and verifies E15 (N, E=3N-6, simple, connected) and E16 (all 4-cliques).
 *   2. Exact non-SAT branch-and-bound for h(n) (Exercise 19, including err4b.textxt:205
 *      h(6)=7 vs printed 8) using the proved triangulation lemmas:
 *      - Every edge lies in a triangle (verified at runtime).
 *      - Therefore no vertex can get >=3 colors, and double-colored vertices form
 *        an independent set inside B_n = {v : G_n[N(v)] is bipartite}.
 *      - Assigning 2 colors {c1,c2} to v forces N(v) into a proper 2-coloring
 *        using the complementary 2 colors {c3,c4}.
 *   3. Exact non-SAT branch-and-bound for alpha(G_n) (maximum independent set size
 *      and exact count of maximum independent sets).
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define MAXN 32
#define MAXV (MAXN * (MAXN + 1))

typedef struct {
    int n;
    int V;
    int E;
    int deg[MAXV];
    int adj[MAXV][MAXV];
    unsigned char mat[MAXV][MAXV];
} Graph;

static inline int vid(int n, int j, int k) { return j * n + k; }

static void add_edge(Graph *g, int j1, int k1, int j2, int k2) {
    int u = vid(g->n, j1, k1);
    int v = vid(g->n, j2, k2);
    if (u == v || g->mat[u][v]) return;
    g->mat[u][v] = g->mat[v][u] = 1;
    g->adj[u][g->deg[u]++] = v;
    g->adj[v][g->deg[v]++] = u;
    g->E++;
}

/* Direct C implementation of Knuth's mcgregor-graph.w edge generation */
static void build_mcgregor(Graph *g, int n) {
    memset(g, 0, sizeof(*g));
    g->n = n;
    g->V = n * (n + 1);
    for (int j = 0; j <= n; j++) {
        for (int k = 0; k < n; k++) {
            if (j == 0 && k == 0) {
                add_edge(g, j, k, 1, 0);
                for (int i = 1; i <= (n >> 1); i++) add_edge(g, j, k, n, i);
            }
            if (j == 1 && k == 0) {
                for (int i = (n >> 1); i < n; i++) add_edge(g, j, k, n, i);
                continue;
            }
            if (j < n && k < n - 1) add_edge(g, j, k, j + 1, k + 1);
            if (j == 0) add_edge(g, j, k, n, n - 1);
            if (j != k && j < n) add_edge(g, j, k, j + 1, k);
            if (j != k + 1 && k < n - 1) add_edge(g, j, k, j, k + 1);
            if (j == k && k < n - 1) add_edge(g, j, k, n - j, 0);
            if (j == k && j > 0) add_edge(g, j, k, n + 1 - j, 0);
            if (k == n - 1 && j > 0 && j < k) add_edge(g, j, k, n - j, n - j - 1);
            if (k == n - 1 && j > 0 && j < n) add_edge(g, j, k, n + 1 - j, n - j);
        }
    }
}

static int check_connected(const Graph *g) {
    unsigned char vis[MAXV] = {0};
    int q[MAXV], qh = 0, qt = 0;
    vis[0] = 1;
    q[qt++] = 0;
    while (qh < qt) {
        int u = q[qh++];
        for (int i = 0; i < g->deg[u]; i++) {
            int w = g->adj[u][i];
            if (!vis[w]) { vis[w] = 1; q[qt++] = w; }
        }
    }
    return qt == g->V;
}

static int check_all_edges_in_triangle(const Graph *g) {
    for (int u = 0; u < g->V; u++) {
        for (int i = 0; i < g->deg[u]; i++) {
            int v = g->adj[u][i];
            if (v <= u) continue;
            int found = 0;
            for (int j = 0; j < g->deg[u]; j++) {
                int w = g->adj[u][j];
                if (g->mat[v][w]) { found = 1; break; }
            }
            if (!found) return 0;
        }
    }
    return 1;
}

static void mode_graph(void) {
    int e15_ok = 1;
    for (int n = 3; n <= 30; n++) {
        Graph g;
        build_mcgregor(&g, n);
        int conn = check_connected(&g);
        int tri = check_all_edges_in_triangle(&g);
        int expE = 3 * g.V - 6;
        if (g.E != expE || !conn || !tri) {
            e15_ok = 0;
            printf("FAIL n=%d V=%d E=%d expE=%d conn=%d tri=%d\n", n, g.V, g.E, expE, conn, tri);
        }
        /* Enumerate all 4-cliques */
        int c4_count = 0;
        if (n <= 10 || n == 30) {
            printf("n=%2d V=%4d E=%4d 4-cliques:", n, g.V, g.E);
        }
        for (int a = 0; a < g.V; a++) {
            for (int ib = 0; ib < g.deg[a]; ib++) {
                int b = g.adj[a][ib];
                if (b <= a) continue;
                for (int ic = 0; ic < g.deg[a]; ic++) {
                    int c = g.adj[a][ic];
                    if (c <= b || !g.mat[b][c]) continue;
                    for (int id = 0; id < g.deg[a]; id++) {
                        int d = g.adj[a][id];
                        if (d <= c || !g.mat[b][d] || !g.mat[c][d]) continue;
                        c4_count++;
                        if (n <= 10 || n == 30) {
                            printf(" {(%d,%d),(%d,%d),(%d,%d),(%d,%d)}",
                                   a / n, a % n, b / n, b % n, c / n, c % n, d / n, d % n);
                        }
                    }
                }
            }
        }
        if (n <= 10 || n == 30) printf(" [count=%d]\n", c4_count);
        else if (c4_count != 1) {
            printf("UNEXPECTED 4-clique count at n=%d: %d\n", n, c4_count);
        }
    }
    printf("E15+triangulation summary (n=3..30): %s\n", e15_ok ? "ALL OK" : "FAIL");
}

/* ==================== Exact non-SAT solver for h(n) ==================== */

static Graph HG;
static int in_B[MAXV];
static int nbr_side[MAXV][MAXV]; /* for v in B, 2-coloring side 0 or 1 for each neighbor */
static int nbr_conn_bip[MAXV];   /* 1 iff N(v) is connected bipartite */
static long long h_nodes = 0;
static double h_deadline = 0.0;
static int h_timed_out = 0;
static int best_h_masks[MAXV];
static int found_solution = 0;

static double now_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

static void init_B(void) {
    for (int v = 0; v < HG.V; v++) {
        int col[MAXV];
        for (int i = 0; i < HG.V; i++) col[i] = -1;
        int ok = 1, comps = 0;
        for (int i = 0; i < HG.deg[v]; i++) {
            int s = HG.adj[v][i];
            if (col[s] != -1) continue;
            comps++;
            col[s] = 0;
            int q[MAXV], qh = 0, qt = 0;
            q[qt++] = s;
            while (qh < qt && ok) {
                int u = q[qh++];
                for (int j = 0; j < HG.deg[v]; j++) {
                    int w = HG.adj[v][j];
                    if (!HG.mat[u][w]) continue;
                    if (col[w] == -1) {
                        col[w] = 1 - col[u];
                        q[qt++] = w;
                    } else if (col[w] == col[u]) {
                        ok = 0;
                        break;
                    }
                }
            }
        }
        in_B[v] = ok;
        nbr_conn_bip[v] = (ok && comps == 1);
        if (ok) {
            for (int i = 0; i < HG.deg[v]; i++) {
                nbr_side[v][i] = col[HG.adj[v][i]];
            }
        }
    }
}

static inline int popc4(int m) {
    static const int t[16] = {0,1,1,2,1,2,2,3,1,2,2,3,2,3,3,4};
    return t[m & 15];
}

typedef struct {
    unsigned char assigned[MAXV]; /* 0 = unassigned, else bitmask 1..15 */
    unsigned char avail[MAXV];    /* available colors bitmask 0..15 */
    unsigned char forbid_dbl[MAXV];
    int cur_dbl;
} HState;

static int assign_singleton(HState *st, int v, int cmask) {
    if (st->assigned[v]) return st->assigned[v] == cmask;
    if (!(st->avail[v] & cmask)) return 0;
    int q[MAXV], qh = 0, qt = 0;
    st->assigned[v] = (unsigned char)cmask;
    st->avail[v] = (unsigned char)cmask;
    st->forbid_dbl[v] = 1;
    q[qt++] = v;
    while (qh < qt) {
        int u = q[qh++];
        unsigned char um = st->assigned[u];
        for (int i = 0; i < HG.deg[u]; i++) {
            int w = HG.adj[u][i];
            if (st->assigned[w]) {
                if (st->assigned[w] & um) return 0;
                continue;
            }
            unsigned char na = st->avail[w] & (unsigned char)(~um & 15);
            if (na == 0) return 0;
            if (na != st->avail[w]) {
                st->avail[w] = na;
                if (popc4(na) == 1) {
                    st->assigned[w] = na;
                    st->forbid_dbl[w] = 1;
                    q[qt++] = w;
                }
            }
        }
    }
    return 1;
}

/* Complete remaining unassigned vertices with singletons (proper 4-coloring check) */
static int complete_4col(HState *st) {
    h_nodes++;
    if ((h_nodes & 4095) == 0 && now_sec() > h_deadline) { h_timed_out = 1; return 0; }
    int best_v = -1, best_c = 10;
    for (int v = 0; v < HG.V; v++) {
        if (!st->assigned[v]) {
            int pc = popc4(st->avail[v]);
            if (pc == 0) return 0;
            if (pc < best_c) { best_c = pc; best_v = v; if (pc == 2) break; }
        }
    }
    if (best_v == -1) {
        for (int v = 0; v < HG.V; v++) best_h_masks[v] = st->assigned[v];
        found_solution = 1;
        return 1;
    }
    unsigned char av = st->avail[best_v];
    for (int c = 0; c < 4; c++) {
        int cm = 1 << c;
        if (!(av & cm)) continue;
        HState nxt = *st;
        if (assign_singleton(&nxt, best_v, cm)) {
            if (complete_4col(&nxt)) return 1;
            if (h_timed_out) return 0;
        }
    }
    return 0;
}

/* Check if v in B can currently receive 2 colors {c1,c2} (for some pair in avail[v]) */
static int valid_dbl_pairs(const HState *st, int v, int pairs_out[6]) {
    if (st->assigned[v] || st->forbid_dbl[v] || !in_B[v]) return 0;
    unsigned char av = st->avail[v];
    if (popc4(av) < 2) return 0;
    /* Check what colors are already used in N(v) on each bipartition side */
    int cnt = 0;
    static const int six_pairs[6] = {3, 5, 6, 9, 10, 12};
    for (int p = 0; p < 6; p++) {
        int m = six_pairs[p];
        if ((av & m) != m) continue;
        int comp = (~m) & 15; /* the 2 colors available to N(v) */
        int c1 = comp & -comp;
        int c2 = comp ^ c1;
        /* Either side 0 gets c1 and side 1 gets c2, or vice versa */
        int ok01 = 1, ok10 = 1;
        for (int i = 0; i < HG.deg[v]; i++) {
            int w = HG.adj[v][i];
            int s = nbr_side[v][i];
            if (s == 0) {
                if (!(st->avail[w] & c1)) ok01 = 0;
                if (!(st->avail[w] & c2)) ok10 = 0;
            } else {
                if (!(st->avail[w] & c2)) ok01 = 0;
                if (!(st->avail[w] & c1)) ok10 = 0;
            }
            if (!ok01 && !ok10) break;
        }
        if (ok01 || ok10) pairs_out[cnt++] = m;
    }
    return cnt;
}

/* Sound clique-cover upper bound on independent set size inside cand[0..ncand-1] */
static int clique_cover_ub(const int *cand, int ncand) {
    unsigned char used[MAXV] = {0};
    int cliques = 0;
    for (int i = 0; i < ncand; i++) {
        if (used[i]) continue;
        int u = cand[i];
        used[i] = 1;
        /* Greedily extend to a clique (triangle or edge) among remaining candidates */
        int members[8];
        int mlen = 0;
        members[mlen++] = u;
        for (int j = i + 1; j < ncand && mlen < 8; j++) {
            if (used[j]) continue;
            int w = cand[j];
            int all_adj = 1;
            for (int k = 0; k < mlen; k++) {
                if (!HG.mat[w][members[k]]) { all_adj = 0; break; }
            }
            if (all_adj) {
                members[mlen++] = w;
                used[j] = 1;
            }
        }
        cliques++;
    }
    return cliques;
}

static int search_h(HState *st, int target) {
    h_nodes++;
    if ((h_nodes & 1023) == 0 && now_sec() > h_deadline) { h_timed_out = 1; return 0; }

    if (st->cur_dbl >= target) {
        return complete_4col(st);
    }

    int cand[MAXV], ncand = 0;
    int cand_pairs[MAXV][6], cand_np[MAXV];
    for (int v = 0; v < HG.V; v++) {
        int np = valid_dbl_pairs(st, v, cand_pairs[ncand]);
        if (np > 0) {
            cand[ncand] = v;
            cand_np[ncand] = np;
            ncand++;
        }
    }

    if (st->cur_dbl + ncand < target) return 0;
    int ub = clique_cover_ub(cand, ncand);
    if (st->cur_dbl + ub < target) return 0;

    /* Pick branching candidate: highest degree inside cand (breaks cliques fast), tie-break fewest pairs */
    int pick = 0, best_score = -1;
    for (int i = 0; i < ncand; i++) {
        int v = cand[i];
        int cdeg = 0;
        for (int j = 0; j < ncand; j++) {
            if (HG.mat[v][cand[j]]) cdeg++;
        }
        int score = cdeg * 10 - cand_np[i];
        if (score > best_score) { best_score = score; pick = i; }
    }
    int v = cand[pick];

    /* Branch 1: v is double-colored with each feasible pair m and each feasible 2-coloring of N(v) */
    for (int p = 0; p < cand_np[pick]; p++) {
        int m = cand_pairs[pick][p];
        int comp = (~m) & 15;
        int c1 = comp & -comp;
        int c2 = comp ^ c1;
        for (int orient = 0; orient < 2; orient++) {
            int col0 = orient == 0 ? c1 : c2;
            int col1 = orient == 0 ? c2 : c1;
            HState nxt = *st;
            nxt.assigned[v] = (unsigned char)m;
            nxt.avail[v] = (unsigned char)m;
            nxt.forbid_dbl[v] = 1;
            nxt.cur_dbl++;
            int ok = 1;
            for (int i = 0; i < HG.deg[v]; i++) {
                int w = HG.adj[v][i];
                int cm = (nbr_side[v][i] == 0) ? col0 : col1;
                if (!assign_singleton(&nxt, w, cm)) { ok = 0; break; }
            }
            if (ok) {
                if (search_h(&nxt, target)) return 1;
                if (h_timed_out) return 0;
            }
        }
    }

    /* Branch 2: v is NOT double-colored */
    HState nxt = *st;
    nxt.forbid_dbl[v] = 1;
    return search_h(&nxt, target);
}

static int run_h_target(int n, int target, double timeout_s) {
    build_mcgregor(&HG, n);
    if (!check_all_edges_in_triangle(&HG)) {
        fprintf(stderr, "ERROR: edge not in triangle\n");
        exit(2);
    }
    init_B();
    for (int v = 0; v < HG.V; v++) {
        if (in_B[v] && !nbr_conn_bip[v]) {
            fprintf(stderr, "ERROR: B vertex %d has disconnected N(v)\n", v);
            exit(2);
        }
    }
    HState st;
    memset(&st, 0, sizeof(st));
    for (int v = 0; v < HG.V; v++) st.avail[v] = 15;
    /* Fix the 4-clique {(0,n-2),(0,n-1),(1,n-1),(n,n-1)} to {1},{2},{3},{4} */
    int qv[4] = {vid(n, 0, n - 2), vid(n, 0, n - 1), vid(n, 1, n - 1), vid(n, n, n - 1)};
    for (int i = 0; i < 4; i++) {
        if (!assign_singleton(&st, qv[i], 1 << i)) {
            fprintf(stderr, "ERROR: 4-clique init failed\n");
            exit(2);
        }
    }
    h_nodes = 0;
    h_timed_out = 0;
    found_solution = 0;
    double t0 = now_sec();
    h_deadline = t0 + timeout_s;
    int res = search_h(&st, target);
    double dt = now_sec() - t0;
    if (h_timed_out) {
        printf("NOSAT h(%d) >= %d : TIMEOUT (%.3fs, nodes=%lld)\n", n, target, dt, h_nodes);
        return -1;
    }
    printf("NOSAT h(%d) >= %d : %s (%.3fs, nodes=%lld)\n",
           n, target, res ? "SAT" : "UNSAT", dt, h_nodes);
    return res;
}

/* ==================== Exact non-SAT solver for alpha(G_n) ==================== */

static int alpha_best = 0;
static long long alpha_count = 0;
static long long alpha_nodes = 0;
static double alpha_deadline = 0.0;
static int alpha_timed_out = 0;
static int alpha_target_mode = 0; /* 0 = find max, 1 = count all of size alpha_best */

static void alpha_dfs(const int *cand, int ncand, int cur_size) {
    alpha_nodes++;
    if ((alpha_nodes & 4095) == 0 && now_sec() > alpha_deadline) { alpha_timed_out = 1; return; }
    if (ncand == 0) {
        if (cur_size > alpha_best) { alpha_best = cur_size; alpha_count = 1; }
        else if (cur_size == alpha_best) alpha_count++;
        return;
    }
    if (cur_size + ncand < alpha_best) return;
    /* Clique-cover bound: partition cand into cliques of G (each clique has size <= 4 in planar G_n) */
    int order[MAXV], color[MAXV];
    int ncolors = 0;
    int col_verts[MAXV][4], col_len[MAXV];
    for (int i = 0; i < ncand; i++) {
        int u = cand[i];
        int placed = 0;
        for (int c = 0; c < ncolors; c++) {
            if (col_len[c] >= 4) continue;
            int all_adj = 1;
            for (int k = 0; k < col_len[c]; k++) {
                if (!HG.mat[u][col_verts[c][k]]) { all_adj = 0; break; }
            }
            if (all_adj) {
                col_verts[c][col_len[c]++] = u;
                placed = 1;
                break;
            }
        }
        if (!placed) {
            col_verts[ncolors][0] = u;
            col_len[ncolors] = 1;
            ncolors++;
        }
    }
    int pos = 0;
    for (int c = 0; c < ncolors; c++) {
        for (int k = 0; k < col_len[c]; k++) {
            order[pos] = col_verts[c][k];
            color[pos] = c + 1;
            pos++;
        }
    }
    for (int i = ncand - 1; i >= 0; i--) {
        if (cur_size + color[i] < alpha_best) return;
        int u = order[i];
        int next_cand[MAXV], nnext = 0;
        for (int j = 0; j < i; j++) {
            int w = order[j];
            if (!HG.mat[u][w]) next_cand[nnext++] = w;
        }
        alpha_dfs(next_cand, nnext, cur_size + 1);
        if (alpha_timed_out) return;
    }
}

static void mode_alpha(int n, int known_lb, double timeout_s) {
    build_mcgregor(&HG, n);
    int cand[MAXV];
    for (int i = 0; i < HG.V; i++) cand[i] = i;
    /* Sort by degree descending for tighter initial clique cover */
    for (int i = 0; i < HG.V; i++) {
        for (int j = i + 1; j < HG.V; j++) {
            if (HG.deg[cand[j]] > HG.deg[cand[i]]) {
                int t = cand[i]; cand[i] = cand[j]; cand[j] = t;
            }
        }
    }
    alpha_best = known_lb;
    alpha_count = 0;
    alpha_nodes = 0;
    alpha_timed_out = 0;
    alpha_target_mode = (known_lb > 0);
    double t0 = now_sec();
    alpha_deadline = t0 + timeout_s;
    alpha_dfs(cand, HG.V, 0);
    double dt = now_sec() - t0;
    if (alpha_timed_out) {
        printf("NOSAT alpha(%d) : TIMEOUT (%.3fs, nodes=%lld)\n", n, dt, alpha_nodes);
    } else {
        printf("NOSAT alpha(%d) = %d (count_of_max=%lld, %.3fs, nodes=%lld)\n",
               n, alpha_best, alpha_count, dt, alpha_nodes);
    }
}

int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "Usage:\n  %s graph\n  %s h <n> <target> [timeout_s]\n  %s alpha <n> [known_lb] [timeout_s]\n",
                argv[0], argv[0], argv[0]);
        return 2;
    }
    if (strcmp(argv[1], "graph") == 0) {
        mode_graph();
        return 0;
    }
    if (strcmp(argv[1], "h") == 0 && argc >= 4) {
        int n = atoi(argv[2]);
        int target = atoi(argv[3]);
        double to = (argc >= 5) ? atof(argv[4]) : 60.0;
        int r = run_h_target(n, target, to);
        return (r == -1) ? 3 : 0;
    }
    if (strcmp(argv[1], "alpha") == 0 && argc >= 3) {
        int n = atoi(argv[2]);
        int lb = (argc >= 4) ? atoi(argv[3]) : 0;
        double to = (argc >= 5) ? atof(argv[4]) : 60.0;
        mode_alpha(n, lb, to);
        return 0;
    }
    fprintf(stderr, "Bad args\n");
    return 2;
}

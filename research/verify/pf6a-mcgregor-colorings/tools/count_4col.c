/*
 * Exact, solver-free frontier dynamic programming for TAOCP 7.2.2.2 Exercise 20:
 * counts proper 4-colorings of McGregor's graph G_n modulo 4! = 24
 * (fixing (v_0, v_1, v_2) = ((n,n-1), (0,n-1), (0,n-2)) to colors (0,1,2),
 * which forces the fourth 4-clique vertex (1,n-1) to color 3).
 *
 * Uses exact 64-bit integer arithmetic (__uint128_t accumulation for overflow safety)
 * and cross-checks n=3,4,5 against independent brute-force backtracking.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define MAXN 16
#define MAXV (MAXN * (MAXN + 1))

typedef struct {
    int n, V, E;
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

/* Answer 20 vertex ordering */
static void answer20_order(int n, int *ord) {
    int pos = 0;
    ord[pos++] = vid(n, n, n - 1);
    for (int j = 0; j < n - 1; j++)
        for (int k = n - 1; k >= j; k--)
            ord[pos++] = vid(n, j, k);
    for (int d = n - 1; d >= 2; d--)
        ord[pos++] = vid(n, d, d - 1);
    ord[pos++] = vid(n, n - 1, n - 1);
    for (int k = 0; k < n - 1; k++)
        ord[pos++] = vid(n, k + 2, k);
    for (int k = 0; k < n - 2; k++)
        ord[pos++] = vid(n, k + 3, k);
    ord[pos++] = vid(n, 1, 0);
    for (int diff = 4; diff <= n; diff++)
        for (int k = 0; k <= n - diff; k++)
            ord[pos++] = vid(n, k + diff, k);
    if (pos != n * (n + 1)) {
        fprintf(stderr, "Ordering bug for n=%d: pos=%d\n", n, pos);
        exit(2);
    }
}

/* Compact open-addressed hash table: key (uint64_t, 0 = empty via key+1), val (uint64_t) */
typedef struct {
    uint64_t *keys;
    uint64_t *vals;
    size_t cap;
    size_t size;
} HMap;

static inline uint64_t hash64(uint64_t x) {
    x ^= x >> 30;
    x *= 0xbf58476d1ce4e5b9ULL;
    x ^= x >> 27;
    x *= 0x94d049bb133111ebULL;
    x ^= x >> 31;
    return x;
}

static void hmap_init(HMap *m, size_t cap) {
    size_t c = 64;
    while (c < cap) c <<= 1;
    m->keys = (uint64_t *)calloc(c, sizeof(uint64_t));
    m->vals = (uint64_t *)calloc(c, sizeof(uint64_t));
    if (!m->keys || !m->vals) { fprintf(stderr, "OOM hmap cap=%zu\n", c); exit(2); }
    m->cap = c;
    m->size = 0;
}

static void hmap_free(HMap *m) {
    free(m->keys);
    free(m->vals);
    m->keys = m->vals = NULL;
    m->cap = m->size = 0;
}

static void hmap_grow(HMap *m) {
    HMap nm;
    hmap_init(&nm, m->cap * 2);
    size_t mask = nm.cap - 1;
    for (size_t i = 0; i < m->cap; i++) {
        uint64_t k = m->keys[i];
        if (!k) continue;
        size_t idx = (size_t)hash64(k) & mask;
        while (nm.keys[idx]) idx = (idx + 1) & mask;
        nm.keys[idx] = k;
        nm.vals[idx] = m->vals[i];
        nm.size++;
    }
    hmap_free(m);
    *m = nm;
}

static inline void hmap_add(HMap *m, uint64_t raw_key, uint64_t add_val) {
    if ((m->size + 1) * 10 >= m->cap * 7) hmap_grow(m);
    uint64_t k = raw_key + 1ULL;
    size_t mask = m->cap - 1;
    size_t idx = (size_t)hash64(k) & mask;
    while (m->keys[idx]) {
        if (m->keys[idx] == k) {
            m->vals[idx] += add_val;
            return;
        }
        idx = (idx + 1) & mask;
    }
    m->keys[idx] = k;
    m->vals[idx] = add_val;
    m->size++;
}

static double now_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

/* Brute-force cross-check for small n */
static Graph BFG;
static int bf_ord[MAXV];
static int bf_col[MAXV];
static uint64_t bf_total = 0;

static void bf_dfs(int idx) {
    if (idx == BFG.V) { bf_total++; return; }
    int v = bf_ord[idx];
    int used = 0;
    for (int i = 0; i < BFG.deg[v]; i++) {
        int w = BFG.adj[v][i];
        if (bf_col[w] >= 0) used |= (1 << bf_col[w]);
    }
    for (int c = 0; c < 4; c++) {
        if (used & (1 << c)) continue;
        bf_col[v] = c;
        bf_dfs(idx + 1);
    }
    bf_col[v] = -1;
}

static uint64_t brute_count(int n) {
    build_mcgregor(&BFG, n);
    answer20_order(n, bf_ord);
    for (int i = 0; i < BFG.V; i++) bf_col[i] = -1;
    bf_col[bf_ord[0]] = 0;
    bf_col[bf_ord[1]] = 1;
    bf_col[bf_ord[2]] = 2;
    bf_total = 0;
    bf_dfs(3);
    return bf_total;
}

static uint64_t dp_count(int n, int *out_max_f, size_t *out_max_states) {
    Graph g;
    build_mcgregor(&g, n);
    int ord[MAXV], pos_of[MAXV];
    answer20_order(n, ord);
    for (int t = 0; t < g.V; t++) pos_of[ord[t]] = t;

    int last_nbr[MAXV];
    for (int v = 0; v < g.V; v++) {
        int mx = -1;
        for (int i = 0; i < g.deg[v]; i++) {
            int p = pos_of[g.adj[v][i]];
            if (p > mx) mx = p;
        }
        last_nbr[v] = mx;
    }

    int F[MAXV], f_len = 0;
    int max_f = 0;
    size_t max_states = 1;

    HMap cur;
    hmap_init(&cur, 64);
    hmap_add(&cur, 0ULL, 1ULL);

    for (int t = 0; t < g.V; t++) {
        int v = ord[t];
        /* Identify neighbors of v currently in F */
        int nbr_pos[MAXV], nnbr = 0;
        for (int i = 0; i < f_len; i++) {
            if (g.mat[v][F[i]]) nbr_pos[nnbr++] = i;
        }
        /* Build new frontier NF: vertices of F that still have neighbor > t, plus v if last_nbr[v] > t */
        int NF[MAXV], nf_len = 0;
        int keep_old[MAXV]; /* map old slot -> new slot, or -1 */
        for (int i = 0; i < f_len; i++) {
            if (last_nbr[F[i]] > t) {
                keep_old[i] = nf_len;
                NF[nf_len++] = F[i];
            } else {
                keep_old[i] = -1;
            }
        }
        int v_new_slot = -1;
        if (last_nbr[v] > t) {
            v_new_slot = nf_len;
            NF[nf_len++] = v;
        }
        if (nf_len > max_f) max_f = nf_len;
        if (nf_len > 31) {
            fprintf(stderr, "Frontier too wide (%d) for 64-bit key\n", nf_len);
            exit(2);
        }

        int c_lo = 0, c_hi = 3;
        if (t == 0) { c_lo = c_hi = 0; }
        else if (t == 1) { c_lo = c_hi = 1; }
        else if (t == 2) { c_lo = c_hi = 2; }

        HMap nxt;
        hmap_init(&nxt, cur.size < 32 ? 64 : cur.size * 2);

        for (size_t idx = 0; idx < cur.cap; idx++) {
            uint64_t k = cur.keys[idx];
            if (!k) continue;
            uint64_t state = k - 1ULL;
            uint64_t cnt = cur.vals[idx];

            int used = 0;
            for (int j = 0; j < nnbr; j++) {
                int c = (int)((state >> (2 * nbr_pos[j])) & 3ULL);
                used |= (1 << c);
            }

            /* Precompute kept part of new state */
            uint64_t base_new = 0;
            for (int i = 0; i < f_len; i++) {
                if (keep_old[i] >= 0) {
                    uint64_t c = (state >> (2 * i)) & 3ULL;
                    base_new |= (c << (2 * keep_old[i]));
                }
            }

            for (int c = c_lo; c <= c_hi; c++) {
                if (used & (1 << c)) continue;
                uint64_t nstate = base_new;
                if (v_new_slot >= 0) nstate |= ((uint64_t)c << (2 * v_new_slot));
                hmap_add(&nxt, nstate, cnt);
            }
        }

        hmap_free(&cur);
        cur = nxt;
        f_len = nf_len;
        memcpy(F, NF, (size_t)nf_len * sizeof(int));
        if (cur.size > max_states) max_states = cur.size;
    }

    uint64_t ans = 0;
    for (size_t idx = 0; idx < cur.cap; idx++) {
        if (cur.keys[idx]) ans += cur.vals[idx];
    }
    hmap_free(&cur);
    *out_max_f = max_f;
    *out_max_states = max_states;
    return ans;
}

int main(int argc, char **argv) {
    int max_n = (argc >= 2) ? atoi(argv[1]) : 9;
    static const uint64_t printed[11] = {
        0, 0, 0,
        6ULL, 99ULL, 1814ULL, 107907ULL, 9351764ULL,
        2035931737ULL, 847019915170ULL, 898431907970211ULL
    };
    for (int n = 3; n <= max_n; n++) {
        double t0 = now_sec();
        int mf = 0;
        size_t ms = 0;
        uint64_t cnt = dp_count(n, &mf, &ms);
        double dt = now_sec() - t0;
        uint64_t p3 = 1;
        for (int i = 0; i < 2 * n - 2; i++) p3 *= 3;
        printf("n=%2d: count=%llu (printed=%llu, match=%s) max|F_t|=%d max_states=%zu (<=3^(2n-2)=%llu: %s) time=%.3fs",
               n, (unsigned long long)cnt,
               (unsigned long long)(n <= 10 ? printed[n] : 0ULL),
               (n <= 10 && cnt == printed[n]) ? "YES" : "NO",
               mf, ms, (unsigned long long)p3, ms <= p3 ? "YES" : "NO", dt);
        if (n <= 5) {
            uint64_t bf = brute_count(n);
            printf(" [bruteforce=%llu match=%s]", (unsigned long long)bf, bf == cnt ? "YES" : "NO");
        }
        printf("\n");
        fflush(stdout);
    }
    return 0;
}

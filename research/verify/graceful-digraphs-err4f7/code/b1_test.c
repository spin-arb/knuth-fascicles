/* B1: read digraphs in directg -T text format ("n e v w v w ..."), count those with a graceful
   labeling (pf7a p.24 definition). Primary: every vertex labeled distinctly in 0..m.
   Secondary (information only): isolated vertices exempt from labeling. */
#include <stdio.h>
#include <string.h>
#define MAXN 8
#define MAXE 64
static int n, m, q, A[MAXE], B[MAXE], lab[MAXN], useL[MAXE + 1], useD[MAXE + 1];
static int ord[MAXN], k; /* vertices to label, in order */
static int bt(int i) {
    if (i == k) return 1;
    int v = ord[i];
    for (int x = 0; x < q; x++) {
        if (useL[x]) continue;
        int d[MAXE], nd = 0, ok = 1;
        lab[v] = x;
        for (int e = 0; e < m && ok; e++) {
            int a = A[e], b = B[e];
            if ((a == v && lab[b] >= 0) || (b == v && lab[a] >= 0)) {
                int dd = ((lab[b] - lab[a]) % q + q) % q;
                if (dd == 0 || useD[dd]) { ok = 0; break; }
                for (int j = 0; j < nd; j++) if (d[j] == dd) { ok = 0; break; }
                d[nd++] = dd;
            }
        }
        if (ok) {
            useL[x] = 1; for (int j = 0; j < nd; j++) useD[d[j]] = 1;
            int r = bt(i + 1);
            useL[x] = 0; for (int j = 0; j < nd; j++) useD[d[j]] = 0;
            if (r) { lab[v] = -1; return 1; }
        }
        lab[v] = -1;
        if (i == 0) break;           /* translation: first vertex may be fixed at label 0 */
    }
    return 0;
}
static int graceful(int skip_isolated) {
    int deg[MAXN] = {0};
    for (int e = 0; e < m; e++) { deg[A[e]]++; deg[B[e]]++; }
    k = 0;
    for (int v = 0; v < n; v++) if (!skip_isolated || deg[v]) ord[k++] = v;
    /* label higher-degree vertices first for pruning */
    for (int i = 0; i < k; i++) for (int j = i + 1; j < k; j++)
        if (deg[ord[j]] > deg[ord[i]]) { int t = ord[i]; ord[i] = ord[j]; ord[j] = t; }
    if (k > q) return 0;
    for (int v = 0; v < n; v++) lab[v] = -1;
    memset(useL, 0, sizeof useL); memset(useD, 0, sizeof useD);
    return bt(0);
}
int main(void) {
    long total = 0, g1 = 0, g2 = 0, bym_tot[MAXE] = {0}, bym_g[MAXE] = {0};
    while (scanf("%d %d", &n, &m) == 2) {
        for (int e = 0; e < m; e++) if (scanf("%d %d", &A[e], &B[e]) != 2) return 2;
        q = m + 1; total++; bym_tot[m]++;
        int p = graceful(0); g1 += p; bym_g[m] += p;
        int iso = 0, deg[MAXN] = {0};
        for (int e = 0; e < m; e++) { deg[A[e]]++; deg[B[e]]++; }
        for (int v = 0; v < n; v++) iso += !deg[v];
        g2 += iso ? graceful(1) : p;      /* identical problem when no vertex is isolated */
    }
    printf("total %ld\ngraceful_all_vertices_labeled %ld\ngraceful_isolated_exempt %ld\n", total, g1, g2);
    for (int i = 0; i < MAXE; i++) if (bym_tot[i]) printf("m %d digraphs %ld graceful %ld\n", i, bym_tot[i], bym_g[i]);
    return 0;
}

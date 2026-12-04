/* B2 (no nauty): generate every graceful digraph on 6 vertices from the label side and count
   isomorphism classes. Labeled digraph = 30-bit mask over ordered pairs (i,j), i != j, of
   positions 0..5. For m arcs, q = m+1, vertex label set S = {0 = s0 < s1 < ... < s5} in 0..m
   (translation makes 0 in S without loss), position i carries label s_i, and each difference
   l = 1..m is realised by exactly one ordered pair (i,j) with (s_j - s_i) mod q = l.
   Every graceful digraph is isomorphic to at least one mask generated here.
   Then classes are counted by marking all 720 relabelings of each unmarked generated mask.
   As a control, the same class counting over all 2^30 masks must give A000273(6) = 1540944.
   With argument "exempt": isolated vertices need no label; only K = 1..6 positions are labeled
   (labels distinct in 0..m), the remaining positions are isolated. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define N 6
#define NB 30
static uint64_t *gen, *cov;
static int bitof[N][N], perms[720][N], np = 0;
static uint32_t pmap[720][NB];
static int K = N, S[N], q, m, cnt[NB + 1][N * N], pi[NB + 1][N * N], pj[NB + 1][N * N];
static long labeled = 0;
static inline void setb(uint64_t *b, uint32_t x) { b[x >> 6] |= 1ULL << (x & 63); }
static inline int getb(const uint64_t *b, uint32_t x) { return (b[x >> 6] >> (x & 63)) & 1; }
static void permgen(int *a, int k) {
    if (k == N) { memcpy(perms[np++], a, sizeof(int) * N); return; }
    for (int i = k; i < N; i++) { int t = a[k]; a[k] = a[i]; a[i] = t; permgen(a, k + 1); t = a[k]; a[k] = a[i]; a[i] = t; }
}
static uint32_t apply(int p, uint32_t x) {
    uint32_t y = 0;
    while (x) { int b = __builtin_ctz(x); x &= x - 1; y |= pmap[p][b]; }
    return y;
}
static void choose(int l, uint32_t mask) {
    if (l > m) { setb(gen, mask); labeled++; return; }
    for (int c = 0; c < cnt[l][0]; c++) choose(l + 1, mask | (1u << bitof[pi[l][c]][pj[l][c]]));
}
static void subsets(int k, int from) {
    if (k == K) {
        for (int l = 1; l <= m; l++) cnt[l][0] = 0;
        for (int i = 0; i < K; i++) for (int j = 0; j < K; j++) if (i != j) {
            int l = ((S[j] - S[i]) % q + q) % q;
            int c = cnt[l][0]++; pi[l][c] = i; pj[l][c] = j;
        }
        for (int l = 1; l <= m; l++) if (cnt[l][0] == 0) return;
        choose(1, 0);
        return;
    }
    for (int s = from; s <= m; s++) { S[k] = s; subsets(k + 1, s + 1); }
}
static long classes(const uint64_t *src, long *bym) {
    memset(cov, 0, (1UL << NB) / 8);
    long c = 0;
    for (uint64_t w = 0; w < (1UL << NB) / 64; w++) {
        uint64_t bits = src ? src[w] : ~0ULL;
        while (bits) {
            int b = __builtin_ctzll(bits); bits &= bits - 1;
            uint32_t x = (uint32_t)(w * 64 + b);
            if (getb(cov, x)) continue;
            c++; if (bym) bym[__builtin_popcount(x)]++;
            for (int p = 0; p < np; p++) setb(cov, apply(p, x));
        }
    }
    return c;
}
int main(int argc, char **argv) {
    int exempt = argc > 1 && strcmp(argv[1], "exempt") == 0;
    int a[N] = {0, 1, 2, 3, 4, 5}, k = 0;
    for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) bitof[i][j] = (i == j) ? -1 : k++;
    permgen(a, 0);
    for (int p = 0; p < np; p++) for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) if (i != j)
        pmap[p][bitof[i][j]] = 1u << bitof[perms[p][i]][perms[p][j]];
    gen = calloc((1UL << NB) / 64, 8); cov = calloc((1UL << NB) / 64, 8);
    if (!gen || !cov) return 1;
    S[0] = 0;
    if (!exempt) { for (m = N - 1; m <= NB; m++) { q = m + 1; subsets(1, 1); } }
    else for (K = 1; K <= N; K++) for (m = 0; m <= NB; m++) {
        q = m + 1; if (K > q) continue;
        if (m == 0) { setb(gen, 0); labeled++; continue; }
        subsets(1, 1);
    }
    printf("mode %s\n", exempt ? "isolated_exempt" : "all_vertices_labeled");
    long bym[NB + 1] = {0}, all[NB + 1] = {0};
    long g = classes(gen, bym);
    long t = classes(NULL, all);
    printf("labeled_masks_generated %ld\ngraceful_classes %ld\nall_classes %ld\n", labeled, g, t);
    for (int i = 0; i <= NB; i++) printf("m %d digraphs %ld graceful %ld\n", i, all[i], bym[i]);
    return 0;
}

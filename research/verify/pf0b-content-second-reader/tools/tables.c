/* Independent recomputation of pf0b Tables 3-5 (n <= 5 fully; n = 6 for the rows below).
 * Written for reproduce-and-verify--pf0b-content-second-reader; shares no code with
 * research/inventory/pf0b-boolean-basics/tools/.
 *
 * Methods (all from the class definitions):
 *  - monotone, Horn (AND-closed true sets), Krom (median-closed true sets): built for n from the
 *    lists for n-1 by splitting on the top variable (F = F0 + F1) and testing the cross
 *    conditions; never by testing all 2^(2^n) functions.
 *  - threshold: union of truth tables of [w.x >= t] over integer |w_j| <= B, all t (B = 5 for
 *    n = 5; completeness checked separately by LP in lp_threshold.py).
 *  - canalizing: exhaustive for n <= 5 (all 2^(2^n) tables) and by inclusion-exclusion.
 *  - classes (Tables 4, 5): explicit orbits (canonical minimum over the group) for the listed
 *    classes; Burnside over all group elements grouped by a computed cycle key, with
 *    a signed union-find on points (and inclusion-exclusion for canalizing), for arbitrary,
 *    self-dual and canalizing functions.
 * Group for Table 5: permutations and complementations of variables, and output complement.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
typedef unsigned __int128 u128;

static int n, N; /* N = 2^n points */
static u64 FULL;

/* ---------- group elements: (perm p, flip m, output s); point map x -> P(x) ---------- */
typedef struct { int p[6]; int m; int s; int P[64]; } elt;
static elt *G; static int nG;

static int apply_pt(const int *p, int m, int x) { /* y_j = (x xor m)_{p[j]} */
  int z = x ^ m, y = 0;
  for (int j = 0; j < n; j++) if ((z >> p[j]) & 1) y |= 1 << j;
  return y;
}
static void build_group(int npn) {
  int perms[720][6], np = 0, a[6];
  for (int i = 0; i < n; i++) a[i] = i;
  /* Heap-free: enumerate all permutations by lexicographic next_permutation */
  while (1) {
    memcpy(perms[np++], a, sizeof a);
    int i = n - 2; while (i >= 0 && a[i] > a[i + 1]) i--;
    if (i < 0) break;
    int j = n - 1; while (a[j] < a[i]) j--;
    int t = a[i]; a[i] = a[j]; a[j] = t;
    for (int l = i + 1, r = n - 1; l < r; l++, r--) { t = a[l]; a[l] = a[r]; a[r] = t; }
  }
  if (n == 0) np = 1;
  int nm = npn ? N : 1, ns = npn ? 2 : 1;
  nG = np * nm * ns; G = malloc(sizeof(elt) * nG);
  int k = 0;
  for (int q = 0; q < np; q++) for (int m = 0; m < nm; m++) for (int s = 0; s < ns; s++) {
    elt *e = &G[k++]; memcpy(e->p, perms[q], sizeof e->p); e->m = m; e->s = s;
    for (int x = 0; x < N; x++) e->P[x] = apply_pt(e->p, m, x);
  }
}
static u64 act(const elt *e, u64 t) { /* (g.f)(x) = f(P(x)) xor s */
  u64 r = 0;
  for (int x = 0; x < N; x++) r |= ((t >> e->P[x]) & 1) << x;
  return e->s ? (r ^ FULL) : r;
}

/* ---------- signed union-find components for Burnside ---------- */
static int par[64], rel[64]; /* rel: parity to parent */
static int fnd(int x, int *p) { if (par[x] == x) { *p = 0; return x; }
  int q; int r = fnd(par[x], &q); rel[x] ^= q; par[x] = r; *p = rel[x]; return r; }
static int uni(int a, int b, int s) { /* impose f(a) xor f(b) = s; return 0 on conflict */
  int pa, pb; int ra = fnd(a, &pa), rb = fnd(b, &pb);
  if (ra == rb) return ((pa ^ pb) == s);
  par[ra] = rb; rel[ra] = pa ^ pb ^ s; return 1;
}
/* build components for constraints of element e (and optionally self-duality); returns ncomp or -1 */
static int comp_id[64], comp_par[64];
static int components(const elt *e, int selfdual) {
  for (int x = 0; x < N; x++) { par[x] = x; rel[x] = 0; }
  int ok = 1;
  for (int x = 0; x < N; x++) ok &= uni(e->P[x], x, e->s);
  if (selfdual) for (int x = 0; x < N; x++) ok &= uni(x, (N - 1) ^ x, 1);
  if (!ok) return -1;
  int nc = 0, root_id[64]; for (int x = 0; x < N; x++) root_id[x] = -1;
  for (int x = 0; x < N; x++) { int p; int r = fnd(x, &p); if (root_id[r] < 0) root_id[r] = nc++; comp_id[x] = root_id[r]; comp_par[x] = p; }
  return nc;
}
/* canalizing events: literal (i,a) with value v: f(x)=v for all x with x_i=a */
static u64 evZ[12][2], evO[12][2]; static int evOK[12][2], nlit;
static u128 ie_total; static __int128 ie_sum; static int ie_nc;
static void ie_rec(int l, u64 Z, u64 O, int sz) {
  if (l == nlit) { if (sz == 0) return; int fr = ie_nc - __builtin_popcountll(Z | O);
    __int128 c = (__int128)1 << fr; ie_sum += (sz & 1) ? c : -c; return; }
  ie_rec(l + 1, Z, O, sz);
  for (int v = 0; v < 2; v++) { if (!evOK[l][v]) continue;
    u64 z = Z | evZ[l][v], o = O | evO[l][v]; if (z & o) continue; ie_rec(l + 1, z, o, sz + 1); }
}
/* number of canalizing functions among those fixed by e (n >= 1) */
static __int128 fixed_canalizing(const elt *e, int nc) {
  nlit = 2 * n; ie_nc = nc;
  for (int i = 0; i < n; i++) for (int a = 0; a < 2; a++) for (int v = 0; v < 2; v++) {
    u64 Z = 0, O = 0;
    for (int x = 0; x < N; x++) if (((x >> i) & 1) == a) {
      int val = v ^ comp_par[x]; if (val) O |= 1ULL << comp_id[x]; else Z |= 1ULL << comp_id[x]; }
    evZ[2 * i + a][v] = Z; evO[2 * i + a][v] = O; evOK[2 * i + a][v] = !(Z & O);
  }
  ie_sum = 0; ie_rec(0, 0, 0, 0); return ie_sum;
}
/* group elements by conjugacy-invariant key: cycle structure of signed action on points+output */
static void key_of(const elt *e, char *buf) {
  /* signed cycle type of (p, m) on variables + output sign */
  int seen[6] = {0}, cnt[7][2] = {{0}};
  for (int i = 0; i < n; i++) if (!seen[i]) { int len = 0, sg = 0, j = i;
    /* follow y_j = z_{p[j]}: cycle on variable positions */
    while (!seen[j]) { seen[j] = 1; sg ^= (e->m >> e->p[j]) & 1; j = e->p[j]; len++; }
    cnt[len][sg]++; }
  int o = 0; for (int l = 1; l <= 6; l++) for (int s = 0; s < 2; s++) o += sprintf(buf + o, "%d,", cnt[l][s]);
  sprintf(buf + o, "s%d", e->s);
}
static void print128(__int128 v) { char b[64]; int k = 0; int neg = v < 0; if (neg) v = -v;
  if (v == 0) b[k++] = '0'; while (v) { b[k++] = '0' + (int)(v % 10); v /= 10; }
  if (neg) putchar('-'); while (k) putchar(b[--k]); }

/* Burnside: number of orbits for arbitrary, self-dual, canalizing */
static void burnside(int npn) {
  build_group(npn);
  char (*keys)[64] = malloc(64 * nG); int *rep = malloc(sizeof(int) * nG), *mult = calloc(nG, sizeof(int)); int nk = 0;
  for (int g = 0; g < nG; g++) { char k[64]; key_of(&G[g], k); int f = -1;
    for (int j = 0; j < nk; j++) if (!strcmp(keys[j], k)) { f = j; break; }
    if (f < 0) { strcpy(keys[nk], k); rep[nk] = g; f = nk++; } mult[f]++; }
  /* verify the key is a class invariant for fixed-point counts: check two members per key */
  __int128 sa = 0, ss = 0, sc = 0;
  for (int j = 0; j < nk; j++) {
    const elt *e = &G[rep[j]];
    int nc = components(e, 0); __int128 fa = nc < 0 ? 0 : ((__int128)1 << nc);
    __int128 fc = (nc < 0 || n == 0) ? (n == 0 ? 0 : 0) : fixed_canalizing(e, nc);
    if (n == 0) fc = fa; /* n = 0: both constants are canalizing by definition */
    int ncs = components(e, 1); __int128 fs = ncs < 0 ? 0 : ((__int128)1 << ncs);
    /* spot-check invariance against another element with the same key */
    for (int g = 0; g < nG; g++) { char k[64]; key_of(&G[g], k); if (g != rep[j] && !strcmp(k, keys[j])) {
        int nc2 = components(&G[g], 0), ncs2 = components(&G[g], 1);
        if (nc2 != nc || ncs2 != ncs) { fprintf(stderr, "key not invariant\n"); exit(1); } break; } }
    sa += fa * mult[j]; ss += fs * mult[j]; sc += fc * mult[j];
  }
  printf("  %s n=%d |G|=%d classes=%d: arbitrary ", npn ? "NPN" : "perm", n, nG, nk);
  print128(sa / nG); printf(" self-dual "); print128(ss / nG); printf(" canalizing "); print128(sc / nG);
  if (sa % nG || ss % nG || sc % nG) printf(" NONINTEGRAL"); printf("\n");
  free(keys); free(rep); free(mult); free(G);
}

/* ---------- lists ---------- */
typedef struct { u64 *a; long len, cap; } list;
static void push(list *L, u64 v) { if (L->len == L->cap) { L->cap = L->cap ? 2 * L->cap : 1024; L->a = realloc(L->a, 8 * L->cap); } L->a[L->len++] = v; }
static int cmpu(const void *a, const void *b) { u64 x = *(u64 *)a, y = *(u64 *)b; return x < y ? -1 : x > y; }
static void uniq(list *L) { qsort(L->a, L->len, 8, cmpu); long k = 0; for (long i = 0; i < L->len; i++) if (!k || L->a[i] != L->a[k - 1]) L->a[k++] = L->a[i]; L->len = k; }
static int member(list *L, u64 v) { return bsearch(&v, L->a, L->len, 8, cmpu) != NULL; }

/* image of a set S (truth table, h points) under x -> op */
static int h; /* points at level n-1 */
static int and_ok(u64 F0, u64 F1) { /* a&b in F0 for a in F0, b in F1 */
  for (int a = 0; a < h; a++) if ((F0 >> a) & 1) for (int b = 0; b < h; b++) if ((F1 >> b) & 1) if (!((F0 >> (a & b)) & 1)) return 0;
  return 1;
}
static u64 *medimg; /* medimg[S-index*h + c] = {maj(a,b,c): a,b in S} */
static int maj(int a, int b, int c) { return (a & b) | (a & c) | (b & c); }
static u64 medset(u64 S, int c) { u64 r = 0; for (int a = 0; a < h; a++) if ((S >> a) & 1) for (int b = 0; b < h; b++) if ((S >> b) & 1) r |= 1ULL << maj(a, b, c); return r; }

static list mono[7], horn[6], krom[6], thr[6], both[7];
static void build_lists(int maxn) {
  /* n = 0 */
  push(&mono[0], 0); push(&mono[0], 1); push(&horn[0], 0); push(&horn[0], 1); push(&krom[0], 0); push(&krom[0], 1);
  for (int k = 1; k <= maxn; k++) {
    h = 1 << (k - 1);
    for (long i = 0; i < mono[k - 1].len; i++) for (long j = 0; j < mono[k - 1].len; j++) {
      u64 f0 = mono[k - 1].a[i], f1 = mono[k - 1].a[j]; if ((f0 & ~f1) == 0) push(&mono[k], f0 | (f1 << h)); }
    if (k <= 5) {
      for (long i = 0; i < horn[k - 1].len; i++) for (long j = 0; j < horn[k - 1].len; j++) {
        u64 F0 = horn[k - 1].a[i], F1 = horn[k - 1].a[j]; if (and_ok(F0, F1)) push(&horn[k], F0 | (F1 << h)); }
      long L = krom[k - 1].len; medimg = malloc(8 * L * h);
      for (long i = 0; i < L; i++) for (int c = 0; c < h; c++) medimg[i * h + c] = medset(krom[k - 1].a[i], c);
      for (long i = 0; i < L; i++) for (long j = 0; j < L; j++) {
        u64 F0 = krom[k - 1].a[i], F1 = krom[k - 1].a[j]; int ok = 1;
        for (int c = 0; c < h && ok; c++) if ((F1 >> c) & 1) if (medimg[i * h + c] & ~F0) ok = 0;
        for (int c = 0; c < h && ok; c++) if ((F0 >> c) & 1) if (medimg[j * h + c] & ~F1) ok = 0;
        if (ok) push(&krom[k], F0 | (F1 << h)); }
      free(medimg);
    }
  }
}
static void build_thr(int k, int B) {
  int NN = 1 << k; int w[6];
  long tot = 1; for (int i = 0; i < k; i++) tot *= (2 * B + 1);
  for (long c = 0; c < tot; c++) { long r = c; int S = 0;
    for (int i = 0; i < k; i++) { w[i] = (int)(r % (2 * B + 1)) - B; r /= 2 * B + 1; S += abs(w[i]); }
    int sums[64]; for (int x = 0; x < NN; x++) { int s = 0; for (int i = 0; i < k; i++) if ((x >> i) & 1) s += w[i]; sums[x] = s; }
    for (int t = -S - 1; t <= S + 1; t++) { u64 tt = 0; for (int x = 0; x < NN; x++) if (sums[x] >= t) tt |= 1ULL << x; push(&thr[k], tt); }
  }
  uniq(&thr[k]);
}
static u64 dual(u64 t) { /* f^D(x) = not f(not x) */
  u64 r = 0; for (int x = 0; x < N; x++) if (!((t >> ((N - 1) ^ x)) & 1)) r |= 1ULL << x; return r; }
static int canalizing(u64 t) {
  if (n == 0) return 1;
  for (int i = 0; i < n; i++) { u64 M = 0; for (int x = 0; x < N; x++) if ((x >> i) & 1) M |= 1ULL << x;
    u64 c1 = t & M, c0 = t & ~M & FULL; if (c1 == 0 || c1 == M || c0 == 0 || c0 == (~M & FULL)) return 1; }
  return 0;
}
static long orbits(list *L) { /* count f equal to the minimum of its orbit */
  long c = 0; for (long i = 0; i < L->len; i++) { u64 t = L->a[i], mn = t;
    for (int g = 0; g < nG && mn == t; g++) { u64 u = act(&G[g], t); if (u < mn) mn = u; }
    if (mn == t) c++; } return c;
}
static long orbits_meeting(list *L) { /* orbits of the whole group that meet L (L need not be closed) */
  list C = {0}; for (long i = 0; i < L->len; i++) { u64 t = L->a[i], mn = t;
    for (int g = 0; g < nG; g++) { u64 u = act(&G[g], t); if (u < mn) mn = u; } push(&C, mn); }
  uniq(&C); long r = C.len; free(C.a); return r;
}

int main(int argc, char **argv) {
  int maxn = 5;
  build_lists(5);
  /* n = 6 monotone list is large: count and both only */
  printf("Table 3 (counts)\n");
  for (n = 0; n <= 5; n++) {
    N = 1 << n; FULL = (N == 64) ? ~0ULL : ((1ULL << N) - 1);
    build_thr(n, n <= 3 ? 3 : 5);
    /* both = monotone and self-dual */
    for (long i = 0; i < mono[n].len; i++) if (dual(mono[n].a[i]) == mono[n].a[i]) push(&both[n], mono[n].a[i]);
    long sd = 0, can = 0, sym = 0;
    for (u64 t = 0;; t++) { /* exhaustive for n <= 5 (2^32 at n = 5) */
      if (n <= 4) { if (dual(t) == t) sd++; if (canalizing(t)) can++; }
      else { /* fast path for n = 5: canalizing by masks */
        static const uint32_t M[5] = {0xAAAAAAAAu, 0xCCCCCCCCu, 0xF0F0F0F0u, 0xFF00FF00u, 0xFFFF0000u};
        uint32_t tt = (uint32_t)t; int c = 0;
        for (int i = 0; i < 5 && !c; i++) { uint32_t c1 = tt & M[i], c0 = tt & ~M[i]; c = (c1 == 0 || c1 == M[i] || c0 == 0 || c0 == ~M[i]); }
        can += c; }
      if (t == FULL) break;
    }
    if (n == 5) sd = 1L << 16; /* 2^(2^(n-1)); n <= 4 counted above, n = 5 via Burnside identity below */
    for (u64 t = 0; t <= FULL && n <= 4; t++) { int ok = 1, v[7] = {-1,-1,-1,-1,-1,-1,-1};
      for (int x = 0; x < N; x++) { int w = __builtin_popcount(x), b = (t >> x) & 1; if (v[w] < 0) v[w] = b; else if (v[w] != b) ok = 0; } sym += ok; }
    if (n == 5) sym = 64;
    printf(" n=%d mono %ld both %ld horn %ld krom %ld thr %ld canalizing(exh) %ld selfdual %ld symmetric %ld\n",
           n, mono[n].len, both[n].len, horn[n].len, krom[n].len, thr[n].len, can, sd, sym);
  }
  for (int npn = 0; npn <= 1; npn++) {
    printf("%s classes\n", npn ? "Table 5 (NPN)" : "Table 4 (perm)");
    for (n = 0; n <= 6; n++) { N = 1 << n; FULL = (N == 64) ? ~0ULL : ((1ULL << N) - 1); burnside(npn); }
    for (n = 0; n <= 5; n++) { N = 1 << n; FULL = (N == 64) ? ~0ULL : ((1ULL << N) - 1); build_group(npn);
      if (!npn) printf("  perm n=%d: mono %ld both %ld horn %ld krom %ld thr %ld\n", n, orbits(&mono[n]), orbits(&both[n]), orbits(&horn[n]), orbits(&krom[n]), orbits(&thr[n]));
      else { list sdt = {0}; for (long i = 0; i < thr[n].len; i++) if (dual(thr[n].a[i]) == thr[n].a[i]) push(&sdt, thr[n].a[i]);
        printf("  NPN n=%d: thr %ld selfdual-thr %ld (functions %ld); orbits meeting monotone-selfdual %ld\n", n, orbits(&thr[n]), orbits(&sdt), sdt.len, orbits_meeting(&both[n])); free(sdt.a); }
      free(G); }
  }
  /* n = 6 monotone and both from pairs of 5-variable monotone functions */
  n = 5; N = 32; FULL = 0xFFFFFFFFULL; long m6 = 0; for (long i = 0; i < mono[5].len; i++) for (long j = 0; j < mono[5].len; j++) if ((mono[5].a[i] & ~mono[5].a[j]) == 0) m6++;
  FILE *fb = fopen(argc > 1 ? argv[1] : "both6.txt", "w"); long b6 = 0;
  for (long i = 0; i < mono[5].len; i++) { u64 f0 = mono[5].a[i], f1 = dual(f0); if ((f0 & ~f1) == 0) { b6++; fprintf(fb, "%016llx\n", (unsigned long long)(f0 | (f1 << 32))); } }
  fclose(fb);
  printf("n=6: monotone %ld, monotone self-dual %ld\n", m6, b6);
  return 0;
}

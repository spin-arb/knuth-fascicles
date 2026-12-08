/* Second reader's reduced ordered BDD package (pf1b p.38, pp.46-47 claims).
 *
 * Builds BDDs by apply (unique table + computed table), never by counting subfunctions, so it
 * shares no method with the first reading's master-profile-chart programme.
 *
 * Input lines on stdin (variables numbered 1..N; LEVEL[v] = 0 is the root):
 *   mult M N all|mid L1 ... L(M+N)  -- product (x_M..x_1)2 * (y_N..y_1)2, variables x1..xM then
 *                                       y1..yN; 'all' = base {z1..z_(M+N)}, 'mid' = z_N (M = N)
 *   hwb N L1 ... LN                 -- hidden weighted bit h_N(x) = x_(nu x), 0 if nu x = 0
 * Output per line: the size B = internal nodes reachable from the outputs + 2 sinks.
 * No garbage collection: each job starts from an empty table.
 *
 * Build: cc -O2 -o robdd robdd.c
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef uint32_t u32;
typedef struct { u32 lvl, lo, hi; } Node;

static Node *nd;
static u32 nn, ncap, nvars;
static u32 *ut;
static u32 utmask;
typedef struct { u32 op, a, b, r; } Cache;
static Cache *cc;
static u32 CMASK;  /* computed-table size - 1, chosen per job; size never affects results */

static inline u32 hash3(u32 a, u32 b, u32 c) {
  uint64_t h = (uint64_t)a * 0x9E3779B97F4A7C15ull ^ (uint64_t)b * 0xC2B2AE3D27D4EB4Full ^
               (uint64_t)c * 0x165667B19E3779F9ull;
  h ^= h >> 29;
  return (u32)h;
}

static void ut_insert_raw(u32 i) {
  u32 h = hash3(nd[i].lvl, nd[i].lo, nd[i].hi) & utmask;
  while (ut[h]) h = (h + 1) & utmask;
  ut[h] = i;
}

static void grow(void) {
  ncap *= 2;
  nd = realloc(nd, sizeof(Node) * ncap);
  free(ut);
  utmask = ncap * 2 - 1;
  ut = calloc(ncap * 2, sizeof(u32));
  if (!nd || !ut) { fprintf(stderr, "out of memory at %u nodes\n", nn); exit(2); }
  for (u32 i = 2; i < nn; i++) ut_insert_raw(i);
}

static u32 mk(u32 lvl, u32 lo, u32 hi) {
  if (lo == hi) return lo;
  u32 h = hash3(lvl, lo, hi) & utmask;
  while (ut[h]) {
    Node *p = &nd[ut[h]];
    if (p->lvl == lvl && p->lo == lo && p->hi == hi) return ut[h];
    h = (h + 1) & utmask;
  }
  if (nn + 1 >= ncap) { grow(); return mk(lvl, lo, hi); }
  nd[nn].lvl = lvl; nd[nn].lo = lo; nd[nn].hi = hi;
  ut[h] = nn;
  return nn++;
}

enum { AND = 1, OR = 2, XOR = 3 };

static u32 apply(u32 op, u32 a, u32 b) {
  switch (op) {
  case AND:
    if (a == 0 || b == 0) return 0;
    if (a == 1) return b;
    if (b == 1 || a == b) return a;
    break;
  case OR:
    if (a == 1 || b == 1) return 1;
    if (a == 0) return b;
    if (b == 0 || a == b) return a;
    break;
  case XOR:
    if (a == 0) return b;
    if (b == 0) return a;
    if (a == b) return 0;
    break;
  }
  if (a > b) { u32 t = a; a = b; b = t; }
  u32 h = hash3(op, a, b) & CMASK;
  if (cc[h].op == op && cc[h].a == a && cc[h].b == b) return cc[h].r;
  u32 la = nd[a].lvl, lb = nd[b].lvl, l = la < lb ? la : lb;
  u32 a0 = la == l ? nd[a].lo : a, a1 = la == l ? nd[a].hi : a;
  u32 b0 = lb == l ? nd[b].lo : b, b1 = lb == l ? nd[b].hi : b;
  u32 r0 = apply(op, a0, b0);
  u32 r1 = apply(op, a1, b1);
  u32 r = mk(l, r0, r1);
  cc[h].op = op; cc[h].a = a; cc[h].b = b; cc[h].r = r;
  return r;
}

static void reset(u32 n) {
  nvars = n;
  nn = 2;
  nd[0].lvl = nd[1].lvl = n;  /* sinks below every level */
  nd[0].lo = nd[0].hi = 0; nd[1].lo = nd[1].hi = 1;
  memset(ut, 0, sizeof(u32) * (utmask + 1));
  CMASK = n >= 18 ? (1u << 24) - 1 : (1u << (n + 6)) - 1;
  memset(cc, 0, sizeof(Cache) * (CMASK + 1));
}

static u32 var(u32 lvl) { return mk(lvl, 0, 1); }

static uint64_t count(u32 *roots, int k) {
  uint8_t *seen = calloc(nn, 1);
  u32 *stack = malloc(sizeof(u32) * nn);
  uint64_t c = 0;
  int sp = 0;
  for (int i = 0; i < k; i++) stack[sp++] = roots[i];
  while (sp) {
    u32 v = stack[--sp];
    if (v < 2 || seen[v]) continue;
    seen[v] = 1; c++;
    stack[sp++] = nd[v].lo; stack[sp++] = nd[v].hi;
  }
  free(seen); free(stack);
  return c + 2;
}

int main(void) {
  ncap = 1u << 20;
  nd = malloc(sizeof(Node) * ncap);
  utmask = ncap * 2 - 1;
  ut = calloc(ncap * 2, sizeof(u32));
  cc = calloc(1u << 24, sizeof(Cache));
  char kind[16];
  while (scanf("%15s", kind) == 1) {
    if (!strcmp(kind, "mult")) {
      int M, N; char mode[8];
      if (scanf("%d %d %7s", &M, &N, mode) != 3) return 1;
      int L[64];
      for (int i = 0; i < M + N; i++) if (scanf("%d", &L[i]) != 1) return 1;
      reset(M + N);
      u32 x[32], y[32], acc[64];
      for (int i = 0; i < M; i++) x[i] = var(L[i]);
      for (int j = 0; j < N; j++) y[j] = var(L[M + j]);
      for (int k = 0; k < M + N; k++) acc[k] = 0;
      for (int j = 0; j < N; j++) {
        u32 carry = 0;
        for (int k = j; k < M + N; k++) {
          u32 p = (k - j < M) ? apply(AND, x[k - j], y[j]) : 0;
          u32 a = acc[k];
          u32 ab = apply(XOR, a, p);
          u32 s = apply(XOR, ab, carry);
          carry = apply(OR, apply(AND, a, p), apply(AND, carry, ab));
          acc[k] = s;
        }
      }
      if (!strcmp(mode, "mid")) printf("%llu\n", (unsigned long long)count(&acc[N - 1], 1));
      else printf("%llu\n", (unsigned long long)count(acc, M + N));
    } else if (!strcmp(kind, "hwb")) {
      int N; int L[64];
      if (scanf("%d", &N) != 1) return 1;
      for (int i = 0; i < N; i++) if (scanf("%d", &L[i]) != 1) return 1;
      reset(N);
      /* S[k] = [x_1 + ... + x_i = k], extended one variable at a time */
      u32 S[66];
      S[0] = 1;
      for (int k = 1; k <= N; k++) S[k] = 0;
      for (int i = 0; i < N; i++) {
        u32 v = var(L[i]);
        for (int k = i + 1; k >= 1; k--)
          S[k] = apply(OR, apply(AND, v, S[k - 1]), apply(AND, apply(XOR, v, 1), S[k]));
        S[0] = apply(AND, apply(XOR, v, 1), S[0]);
      }
      u32 h = 0;
      for (int k = 1; k <= N; k++) h = apply(OR, h, apply(AND, var(L[k - 1]), S[k]));
      printf("%llu\n", (unsigned long long)count(&h, 1));
    } else return 1;
    fflush(stdout);
  }
  return 0;
}

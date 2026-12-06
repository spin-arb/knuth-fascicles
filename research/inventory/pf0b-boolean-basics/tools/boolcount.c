/* Exhaustive recomputation of pf0b Tables 3-5 (Section 7.1.1, p.33) at n = 5.

   Walks all 2^32 truth tables t of f(x1..x5) (point i has bit j = x_{j+1}) and tests each
   class from its definition in pf0b:
     self-dual   t(~i) = ~t(i)                            (46) p.17
     monotone    t(i) <= t(i | 2^j)                         p.9
     Horn        true set closed under bitwise AND        Theorem H (33) p.11
     Krom        true set closed under bitwise median     Theorem S (68) p.26
     symmetric   constant on each weight class              p.31
     canalizing  some cofactor x_j = c constant              p.32
   Threshold functions are supplied as a list (tools/threshold5.py, LP-decided) because they are
   not decidable by a cheap bit test; this program counts their orbits only.

   Orbits (Tables 4 and 5) are counted by canonical representatives: f is counted when its
   truth table is the minimum over its orbit under the group (S5 for Table 4; S5 with variable
   complementation and output complementation for Table 5). Point maps are applied through
   byte lookup tables.

   Usage: boolcount THRESHOLD_LIST_FILE   (one decimal truth table per line)
   Build: gcc -O2 -pthread -o boolcount boolcount.c
*/
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define NT 4
enum { SD, MONO, BOTH, HORN, KROM, SYM, CANAL, NCLS };
static const char *NAME[NCLS] = {"self-dual", "monotone", "both", "Horn", "Krom", "symmetric", "canalizing"};

static uint32_t LUT[3840][4][256]; /* (perm, flip) -> byte-chunk image */
static int NPERM = 120;

static uint32_t M0[5]; /* points with x_j = 0 */
static uint32_t W[6];  /* points of weight k */

static uint32_t image(int g, uint32_t t) {
  return LUT[g][0][t & 255] | LUT[g][1][(t >> 8) & 255] | LUT[g][2][(t >> 16) & 255] | LUT[g][3][t >> 24];
}

/* canonical under S5 (gmax = 120, no output complement) or under the full group (3840, with ~) */
static int canonical(uint32_t t, int gmax, int neg) {
  if (neg && ~t < t) return 0;
  for (int g = 1; g < gmax; g++) {
    uint32_t u = image(g, t);
    if (u < t) return 0;
    if (neg && ~u < t) return 0;
  }
  return 1;
}

static uint32_t rev32(uint32_t x) {
  x = ((x >> 1) & 0x55555555u) | ((x & 0x55555555u) << 1);
  x = ((x >> 2) & 0x33333333u) | ((x & 0x33333333u) << 2);
  x = ((x >> 4) & 0x0F0F0F0Fu) | ((x & 0x0F0F0F0Fu) << 4);
  x = ((x >> 8) & 0x00FF00FFu) | ((x & 0x00FF00FFu) << 8);
  return (x >> 16) | (x << 16);
}

static int is_mono(uint32_t t) {
  for (int j = 0; j < 5; j++)
    if (((t & M0[j]) << (1 << j)) & ~t) return 0;
  return 1;
}

static int is_canal(uint32_t t) {
  for (int j = 0; j < 5; j++) {
    uint32_t a = t & M0[j], b = t & ~M0[j];
    if (a == 0 || a == M0[j] || b == 0 || b == ~M0[j]) return 1;
  }
  return 0;
}

static int is_sym(uint32_t t) {
  for (int k = 0; k <= 5; k++) {
    uint32_t a = t & W[k];
    if (a != 0 && a != W[k]) return 0;
  }
  return 1;
}

static int is_horn(uint32_t t) {
  for (uint32_t A = t; A; A &= A - 1) {
    int a = __builtin_ctz(A);
    for (uint32_t B = A & (A - 1); B; B &= B - 1)
      if (!(t >> (a & __builtin_ctz(B)) & 1)) return 0;
  }
  return 1;
}

static int is_krom(uint32_t t) {
  for (uint32_t A = t; A; A &= A - 1) {
    int a = __builtin_ctz(A);
    for (uint32_t B = A & (A - 1); B; B &= B - 1) {
      int b = __builtin_ctz(B);
      for (uint32_t C = B & (B - 1); C; C &= C - 1) {
        int c = __builtin_ctz(C), m = (a & b) | (b & c) | (a & c);
        if (!(t >> m & 1)) return 0;
      }
    }
  }
  return 1;
}

typedef struct { uint64_t lo, hi; uint64_t cnt[NCLS], orb4[NCLS], orb5[NCLS]; } Job;

static void *run(void *arg) {
  Job *J = arg;
  for (uint64_t x = J->lo; x < J->hi; x++) {
    uint32_t t = (uint32_t)x;
    int c[NCLS];
    c[SD] = (t ^ rev32(t)) == 0xFFFFFFFFu;
    c[MONO] = is_mono(t);
    c[BOTH] = c[SD] && c[MONO];
    c[SYM] = is_sym(t);
    c[CANAL] = is_canal(t);
    c[HORN] = is_horn(t);
    c[KROM] = is_krom(t);
    int c4 = -1, c5 = -1;
    for (int k = 0; k < NCLS; k++) {
      if (!c[k]) continue;
      J->cnt[k]++;
      if (k == SYM) continue;
      if (c4 < 0) c4 = canonical(t, NPERM, 0);
      J->orb4[k] += c4;
      if (k == SD || k == BOTH || k == CANAL) {
        if (c5 < 0) c5 = canonical(t, 3840, 1);
        J->orb5[k] += c5;
      }
    }
  }
  return NULL;
}

int main(int argc, char **argv) {
  /* group elements: g = perm * 32 + flip, perm in lexicographic order with identity first */
  int perms[120][5], np = 0, a[5] = {0, 1, 2, 3, 4};
  for (int i0 = 0; i0 < 5; i0++)
    for (int i1 = 0; i1 < 5; i1++)
      for (int i2 = 0; i2 < 5; i2++)
        for (int i3 = 0; i3 < 5; i3++)
          for (int i4 = 0; i4 < 5; i4++) {
            int q[5] = {i0, i1, i2, i3, i4}, seen = 0, ok = 1;
            for (int j = 0; j < 5; j++) { if (seen >> q[j] & 1) ok = 0; seen |= 1 << q[j]; }
            if (ok) memcpy(perms[np++], q, sizeof q);
          }
  (void)a;
  int G = 0;
  for (int p = 0; p < 120; p++)
    for (int flip = 0; flip < 32; flip++) {
      int g = flip == 0 ? p : 120 + p * 31 + (flip - 1); /* first 120 entries: pure permutations */
      for (int ch = 0; ch < 4; ch++)
        for (int byte = 0; byte < 256; byte++) {
          uint32_t u = 0;
          for (int bit = 0; bit < 8; bit++)
            if (byte >> bit & 1) {
              int i = ch * 8 + bit, j = 0;
              for (int v = 0; v < 5; v++)
                if (i >> v & 1) j |= 1 << perms[p][v];
              u |= 1u << (j ^ flip);
            }
          LUT[g][ch][byte] = u;
        }
      G++;
    }
  for (int j = 0; j < 5; j++) {
    M0[j] = 0;
    for (int i = 0; i < 32; i++) if (!(i >> j & 1)) M0[j] |= 1u << i;
  }
  for (int i = 0; i < 32; i++) W[__builtin_popcount(i)] |= 1u << i;

  /* threshold list: orbit counts only */
  if (argc > 1) {
    FILE *f = fopen(argv[1], "r");
    unsigned long v; uint64_t n = 0, o4 = 0, o5 = 0;
    while (fscanf(f, "%lu", &v) == 1) {
      n++; o4 += canonical((uint32_t)v, NPERM, 0); o5 += canonical((uint32_t)v, 3840, 1);
    }
    printf("threshold list: %llu functions, %llu S5-orbits, %llu NPN-orbits\n",
           (unsigned long long)n, (unsigned long long)o4, (unsigned long long)o5);
    fflush(stdout);
  }

  Job J[NT];
  pthread_t th[NT];
  uint64_t total = 1ull << 32;
  for (int k = 0; k < NT; k++) {
    memset(&J[k], 0, sizeof J[k]);
    J[k].lo = total / NT * k; J[k].hi = total / NT * (k + 1);
    pthread_create(&th[k], NULL, run, &J[k]);
  }
  uint64_t cnt[NCLS] = {0}, o4[NCLS] = {0}, o5[NCLS] = {0};
  for (int k = 0; k < NT; k++) {
    pthread_join(th[k], NULL);
    for (int c = 0; c < NCLS; c++) { cnt[c] += J[k].cnt[c]; o4[c] += J[k].orb4[c]; o5[c] += J[k].orb5[c]; }
  }
  for (int c = 0; c < NCLS; c++)
    printf("n=5 %-10s functions %llu  S5-orbits %llu  NPN-orbits %llu\n", NAME[c],
           (unsigned long long)cnt[c], (unsigned long long)o4[c], (unsigned long long)o5[c]);
  return 0;
}

/* Classes of 6-variable truth tables listed in a file (hex, one per line) under S6 and under
 * the NPN group (permutation, variable complementation, output complement), by canonical minimum;
 * and the number of n-variable functions [w.x >= t] reached with integer |w_j| <= B.
 * Usage: orb6 classes FILE | orb6 reach */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
static int cmpu(const void *a, const void *b) { u64 x = *(u64 *)a, y = *(u64 *)b; return x < y ? -1 : x > y; }
static long uniqcount(u64 *a, long n) { qsort(a, n, 8, cmpu); long k = 0; for (long i = 0; i < n; i++) if (!k || a[i] != a[k - 1]) a[k++] = a[i]; return k; }
int main(int argc, char **argv) {
  if (argc > 2 && !strcmp(argv[1], "classes")) {
    FILE *f = fopen(argv[2], "r"); u64 *L = malloc(8 * 100000); long n = 0; unsigned long long v;
    while (fscanf(f, "%llx", &v) == 1) L[n++] = v;
    int p[6] = {0, 1, 2, 3, 4, 5}; static int P[720][64]; int np = 0;
    do { for (int x = 0; x < 64; x++) { int y = 0; for (int j = 0; j < 6; j++) if ((x >> p[j]) & 1) y |= 1 << j; P[np][x] = y; } np++;
      int i = 4; while (i >= 0 && p[i] > p[i + 1]) i--; if (i < 0) break; int j = 5; while (p[j] < p[i]) j--;
      int t = p[i]; p[i] = p[j]; p[j] = t; for (int l = i + 1, r = 5; l < r; l++, r--) { t = p[l]; p[l] = p[r]; p[r] = t; } } while (1);
    for (int npn = 0; npn <= 1; npn++) {
      u64 *C = malloc(8 * n);
      for (long k = 0; k < n; k++) { u64 best = ~0ULL;
        for (int q = 0; q < np; q++) for (int m = 0; m < (npn ? 64 : 1); m++) {
          u64 r = 0; for (int x = 0; x < 64; x++) r |= ((L[k] >> P[q][x ^ m]) & 1) << x;
          if (r < best) best = r; if (npn && ~r < best) best = ~r; }
        C[k] = best; }
      printf("%s classes of the %ld listed functions: %ld\n", npn ? "NPN" : "S6", n, uniqcount(C, n)); free(C); }
    return 0;
  }
  for (int n = 1; n <= 5; n++) { int N = 1 << n; printf("n=%d reach |w|<=B, B=1..5:", n);
    for (int B = 1; B <= 5; B++) { long tot = 1; for (int i = 0; i < n; i++) tot *= 2 * B + 1;
      u64 *S = malloc(8 * tot * (2 * n * B + 3)); long cnt = 0; int w[5];
      for (long c = 0; c < tot; c++) { long r = c; int A = 0; for (int i = 0; i < n; i++) { w[i] = (int)(r % (2 * B + 1)) - B; r /= 2 * B + 1; A += abs(w[i]); }
        int s[32]; for (int x = 0; x < N; x++) { s[x] = 0; for (int i = 0; i < n; i++) if ((x >> i) & 1) s[x] += w[i]; }
        for (int t = -A; t <= A + 1; t++) { u64 tt = 0; for (int x = 0; x < N; x++) if (s[x] >= t) tt |= 1ULL << x; S[cnt++] = tt; } }
      printf(" %ld", uniqcount(S, cnt)); free(S); }
    printf("\n"); }
  return 0;
}

/* Algorithm 7.2.1.1A, steps A1-A6 as printed on pf2a p.23, executed literally.
 * Written for reproduce-and-verify--pf2a-debruijn-computed; shares no code with
 * research/inventory/debruijn-operative-readback.
 *
 * usage: alg_a n s [t]
 * Prints: n s t visits distinct full
 *   visits   = number of n-tuples visited (A2 visits plus the A6 visit)
 *   distinct = 1 if every visited n-tuple was new (bitmap over 2^n states)
 *   full     = 1 if visits == 2^n and distinct
 * The visited tuple (x_{k-1},...,x_0,x_{n-1},...,x_{k+1},x_k) is packed with x_{k-1} as the
 * most significant bit. A run that has not ended after 2^n + 1 visits is reported as visits = -1.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

int main(int argc, char **argv) {
  if (argc < 3) { fprintf(stderr, "usage: alg_a n s [t]\n"); return 2; }
  int n = atoi(argv[1]), s = atoi(argv[2]), t = argc > 3 ? atoi(argv[3]) : 0;
  int case2 = argc > 3;
  uint64_t N = 1ULL << n;
  uint8_t *seen = calloc((N + 7) / 8, 1);
  uint8_t x[64];
  if (!seen) { fprintf(stderr, "no memory\n"); return 3; }
  /* A1 */
  memset(x, 0, sizeof x); x[0] = 1;
  int k = 0, j = s, i = t, h = s + t, r = 0;
  int64_t visits = 0; int distinct = 1; uint64_t v = 0;
  for (;;) {
    /* A2: visit (x_{k-1}, ..., x_0, x_{n-1}, ..., x_{k+1}, x_k) */
    /* packed incrementally: after A4-A5 the new tuple is the old one shifted left by one
       with the new bit x_k entering at the bottom (checked against the direct packing
       when n <= 20) */
    if (visits == 0) { v = 0; for (int q = 1; q <= n; q++) v = (v << 1) | x[((k - q) % n + n) % n]; }
    else {
      v = ((v << 1) & (N - 1)) | x[k];
      if (n <= 20) { uint64_t w = 0; for (int q = 1; q <= n; q++) w = (w << 1) | x[((k - q) % n + n) % n];
        if (w != v) { fprintf(stderr, "packing mismatch\n"); return 4; } }
    }
    if (seen[v >> 3] & (1 << (v & 7))) distinct = 0;
    seen[v >> 3] |= 1 << (v & 7);
    visits++;
    if ((uint64_t)visits > N) { visits = -1; break; }
    /* A3 */
    if (x[k] != 0) r = 0;
    else { r++; if (r == n - 1) goto A6; }
    /* A4 */
    k = (k - 1 + n) % n; j = (j - 1 + n) % n;
    if (case2) { i = (i - 1 + n) % n; h = ((h - 1) % n + n) % n; }
    /* A5 */
    if (!case2) x[k] ^= x[j];
    else x[k] ^= x[j] ^ x[i] ^ x[h % n];
    continue;
  A6:
    if (seen[0] & 1) distinct = 0;
    seen[0] |= 1;
    visits++;
    break;
  }
  int full = visits == (int64_t)N && distinct;
  printf("%d\t%d\t%d\t%lld\t%d\t%d\n", n, s, case2 ? t : 0, (long long)visits, distinct, full);
  free(seen);
  return 0;
}

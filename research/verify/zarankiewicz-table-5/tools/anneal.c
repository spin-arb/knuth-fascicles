/* Local search for a quad-free m x n 0-1 matrix with at least r ones (M3, constructions only).
 *
 * Usage: ./anneal M N R SEED MAXITERS
 * Prints the matrix rows joined by '/' when found, else "none".
 * Cost = (r - ones)^+ + W * (number of quads, counted as pairs of rows sharing
 * k >= 2 columns contribute C(k,2)). Single-bit flips, simulated annealing.
 * The witness is re-checked independently by final.py; this program proves nothing
 * by itself.
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

#define MAXM 32
#define MAXN 32
static int m, n, r, x[MAXM][MAXN], sh[MAXM][MAXM], ones;

static unsigned long long s;
static double rnd(void) { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return (s >> 11) * (1.0 / 9007199254740992.0); }

static long quads(void) {
  long q = 0;
  for (int a = 0; a < m; a++) for (int b = a + 1; b < m; b++) q += (long)sh[a][b] * (sh[a][b] - 1) / 2;
  return q;
}

/* change in quad count if x[i][j] flips */
static long dq(int i, int j) {
  long d = 0;
  int add = x[i][j] ? -1 : 1;
  for (int k = 0; k < m; k++) if (k != i && x[k][j]) {
    int c = sh[i][k];
    /* C(c+add,2) - C(c,2) */
    d += add > 0 ? c : -(c - 1);
  }
  return d;
}

static void flip(int i, int j) {
  int add = x[i][j] ? -1 : 1;
  for (int k = 0; k < m; k++) if (k != i && x[k][j]) { sh[i][k] += add; sh[k][i] += add; }
  x[i][j] ^= 1; ones += add;
}

int main(int argc, char **argv) {
  m = atoi(argv[1]); n = atoi(argv[2]); r = atoi(argv[3]); s = strtoull(argv[4], 0, 10) * 2654435761ULL + 1;
  long maxit = atol(argv[5]);
  const double W = 1.0;
  long q = quads();
  double T = 1.0;
  for (long it = 0; it < maxit; it++) {
    if (q == 0 && ones >= r) {
      for (int i = 0; i < m; i++) { for (int j = 0; j < n; j++) putchar('0' + x[i][j]); putchar(i + 1 < m ? '/' : '\n'); }
      return 0;
    }
    int i = (int)(rnd() * m), j = (int)(rnd() * n);
    long d = dq(i, j);
    double before = (ones < r ? r - ones : 0) + W * q;
    int no = ones + (x[i][j] ? -1 : 1);
    double after = (no < r ? r - no : 0) + W * (q + d);
    double delta = after - before;
    if (delta <= 0 || rnd() < exp(-delta / T)) { flip(i, j); q += d; }
    T = 0.6 * (1.0 - (double)(it % 2000000) / 2000000.0) + 0.05;
  }
  puts("none");
  return 1;
}

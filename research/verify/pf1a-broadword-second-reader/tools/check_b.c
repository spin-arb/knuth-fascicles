/* Second reading of the pf1a SWAR / zero-byte / bytewise-comparison items.
   Independent code written from fasc1a.ps.gz pp.19-21 and answers 88-96 (pp.85-87).
   Fields of b bits, n fields, word width W = b*n <= 64; arithmetic mod 2^W.
   Build: cc -O2 -o check_b check_b.c ; run with no arguments. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
typedef uint64_t u;
static int B, N, W; static u MW, H, L1;
static int fails = 0, checks = 0;
static void setup(int b, int n) {
  B = b; N = n; W = b * n; MW = (W == 64) ? ~0ULL : ((1ULL << W) - 1);
  H = 0; L1 = 0;
  for (int j = 0; j < n; j++) { H |= 1ULL << (b * j + b - 1); L1 |= 1ULL << (b * j); }
}
static inline u fld(u x, int j) { return (x >> (B * j)) & ((1ULL << B) - 1); }
static inline u med(u a, u b, u c) { return (a & b) | (a & c) | (b & c); }
static void rep(const char *name, int ok, const char *detail) {
  checks++; if (!ok) fails++;
  printf("%s  %s  %s\n", ok ? "PASS" : "FAIL", name, detail ? detail : "");
}
/* xorshift */
static u s0 = 0x9e3779b97f4a7c15ULL;
static inline u rnd(void) { s0 ^= s0 << 13; s0 ^= s0 >> 7; s0 ^= s0 << 17; return s0; }

/* the formulas, as printed */
static inline u add87(u x, u y) { u z = (x ^ y) & H; return (((x & ~H) + (y & ~H)) ^ z) & MW; }
static inline u sub88(u x, u y) { u z = (x ^ ~y) & H; return ((((x | H) - (y & ~H)) & MW) ^ z) & MW; }
static inline u avg88(u x, u y) { u z = ((x ^ y) & ~L1 & MW) >> 1; return ((x & y) + z) & MW; }
static inline u avg90(u x, u y) { u z = ((x ^ y) & ~L1 & MW) >> 1; z = (x & y) + z; return (z | ((x ^ y) & L1)) & MW; }
static inline u avg92(u x, u y) { u z = ((x ^ y) & ~L1 & MW) >> 1; return ((x | y) - z) & MW; }
static inline u t90(u x, u l) { return H & ((x - l) & MW) & ~x; }
static inline u t91(u x, u l) { return H & ~(x | (((x | H) - l) & MW)); }
static inline u t93(u x, u y) { u z = ((x | H) - (y & ~H)) & MW; return H & ~med(x, ~y & MW, z); }
static inline u t96le(u x, u y) { u z = ((x & ~H) + (~y & ~H & MW)) & MW; return H & ~med(x, ~y & MW, z); }

/* per-field expectations */
static int check_pair(u x, u y) {
  u hb = 1ULL << (B - 1), fm = (1ULL << B) - 1;
  u a = add87(x, y), s = sub88(x, y), v = avg88(x, y), o = avg90(x, y), c = avg92(x, y);
  u lt = t93(x, y), le = t96le(x, y), z91 = t91(x, L1);
  for (int j = 0; j < N; j++) {
    u xj = fld(x, j), yj = fld(y, j);
    if (fld(a, j) != ((xj + yj) & fm)) return 1;
    if (fld(s, j) != ((xj - yj) & fm)) return 2;
    if (fld(v, j) != ((xj + yj) >> 1)) return 3;
    u ro = (xj + yj) >> 1; if ((xj + yj) & 1) ro |= 1;  /* nearest odd when the sum is odd */
    if (fld(o, j) != ro) return 4;
    if (fld(c, j) != ((xj + yj + 1) >> 1)) return 5;
    if (fld(lt, j) != (xj < yj ? hb : 0)) return 6;
    if (fld(le, j) != (xj <= yj ? hb : 0)) return 7;
    if (fld(z91, j) != (xj == 0 ? hb : 0)) return 8;
  }
  /* (89) and answer 93 on whole words */
  if (((x ^ y) + ((x & y) << 1) & MW) != ((x + y) & MW)) return 9;
  if ((((x ^ y) - ((~x & y) << 1)) & MW) != ((x - y) & MW)) return 10;
  /* (93) reduces to (91) at y = l */
  return 0;
}

int main(void) {
  char buf[200];
  /* 1. radix-16 three-field model, all 2^24 pairs */
  setup(4, 3);
  { long bad = 0; int why = 0;
    for (u x = 0; x <= MW; x++) for (u y = 0; y <= MW; y++) { int r = check_pair(x, y); if (r) { bad++; why = r; } }
    sprintf(buf, "%ld failing pairs (last reason %d)", bad, why);
    rep("swar#6/bytewise#11 (87),(88),(89), ans 88, 90, 92, 93, (91), (93), ans 96 <=: all 2^24 pairs, b=4 n=3", bad == 0, buf); }
  /* 2. every byte pair at every byte position with random context, 64 bits */
  setup(8, 8);
  { long bad = 0;
    for (int pos = 0; pos < 8; pos++) for (u xb = 0; xb < 256; xb++) for (u yb = 0; yb < 256; yb++) {
      u x = (rnd() & ~(0xffULL << (8 * pos))) | (xb << (8 * pos));
      u y = (rnd() & ~(0xffULL << (8 * pos))) | (yb << (8 * pos));
      if (check_pair(x, y)) bad++; }
    for (int i = 0; i < 200000; i++) if (check_pair(rnd(), rnd())) bad++;
    sprintf(buf, "%ld failing", bad);
    rep("swar#6/bytewise#11 same formulas, 65536 byte pairs x 8 positions + 2e5 random, 64-bit", bad == 0, buf); }
  /* 3. (90): t = 0 iff no zero byte, else rho t = 8j+7 at the rightmost zero byte; (91) with c*l */
  { long bad = 0;
    for (int i = 0; i < 400000; i++) {
      u x = 0; for (int j = 0; j < 8; j++) { u r = rnd() % 6, bv = r == 0 ? 0 : r == 1 ? 1 : r == 2 ? 0x80 : r == 3 ? 0xff : rnd() & 0xff; x |= bv << (8 * j); }
      u t = t90(x, L1); int rz = -1; for (int j = 0; j < 8; j++) if (fld(x, j) == 0) { rz = j; break; }
      if (rz < 0) { if (t) bad++; } else { if (!t || __builtin_ctzll(t) != 8 * rz + 7) bad++; }
      for (u c = 1; c <= 128; c++) { u tt = t91(x, c * L1); for (int j = 0; j < 8; j++) if (fld(tt, j) != (fld(x, j) < c ? 0x80 : 0)) { bad++; break; } }
    }
    sprintf(buf, "%ld failing", bad);
    rep("zero-byte-test#2 (90) rightmost zero byte and (91) with c*l, c = 1..128, adversarial words", bad == 0, buf);
    u t = t91(0, 129 * L1);
    rep("bytewise#10 (91) with c = 129 fails at x = 0 (t = 0)", t == 0, NULL);
  }
  /* (92) beaching / belching */
  { const char *xs = "beaching", *ys = "belching"; u x = 0, y = 0, st = 0;
    for (int i = 0; i < 8; i++) { x = (x << 8) | (unsigned char)xs[i]; y = (y << 8) | (unsigned char)ys[i]; st = (st << 8) | '*'; }
    u xy = x ^ y, t = H & (xy | ((xy | H) - L1)), m = (t << 1) - (t >> 7), z = x ^ ((x ^ st) & m);
    char out[9]; for (int i = 0; i < 8; i++) out[i] = (char)(z >> (8 * (7 - i))); out[8] = 0;
    rep("zero-byte-test#2 (92) beaching/belching", out[0]=='b'&&out[1]=='e'&&out[2]=='*'&&out[3]=='c'&&out[7]=='g', out); }
  /* (94): a = (2^56-1)/(2^7-1) = (1+2^7)(1+2^14)(1+2^28); top byte of a*t is the flag pattern */
  { u a = ((1ULL << 56) - 1) / 127; int ok = a == (1 + (1ULL << 7)) * (1 + (1ULL << 14)) * (1 + (1ULL << 28)) && a == 0x2040810204081ULL;
    int seen[256] = {0}; for (int f = 0; f < 256; f++) { u t = 0; for (int j = 0; j < 8; j++) if (f >> j & 1) t |= 1ULL << (8 * j + 7);
      u s3 = t; s3 += s3 << 7; s3 += s3 << 14; s3 += s3 << 28;
      if ((u)(a * t) >> 56 != (u)f || s3 != a * t) ok = 0; seen[(a * t) >> 56]++; }
    for (int f = 0; f < 256; f++) if (seen[f] != 1) ok = 0;
    rep("zero-byte-test#3/swar#6 (94) a = #2040810204081, three shift-adds equal it, top byte = flag pattern for all 256", ok, NULL); }
  /* answer 94 first paragraph: t_j nonzero iff (x_j..x_0) < (1..1)_256 */
  { long bad = 0; for (int i = 0; i < 400000; i++) { u x = 0; for (int j = 0; j < 8; j++) { u r = rnd() % 4; x |= (r == 0 ? 0 : r == 1 ? 1 : rnd() & 0xff) << (8 * j); }
      u t = t90(x, L1); for (int j = 0; j < 8; j++) { u lo = (j == 7) ? x : (x & ((1ULL << (8 * (j + 1))) - 1)); u ones = (j == 7) ? L1 : (L1 & ((1ULL << (8 * (j + 1))) - 1));
        if ((fld(t, j) != 0) != (lo < ones)) { bad++; break; } } }
    sprintf(buf, "%ld failing", bad); rep("zero-byte-test#2 answer 94 first paragraph", bad == 0, buf); }
  /* 4. answer 94 general clause: counts and theorem, exhaustive */
  int models[3][2] = {{3, 3}, {4, 3}, {8, 2}};
  for (int mi = 0; mi < 3; mi++) {
    setup(models[mi][0], models[mi][1]);
    u hb = 1ULL << (B - 1);
    long mism = 0, thm_bad = 0, exactL = 0, exist_bad = 0;
    for (u Lc = 0; Lc <= MW; Lc++) {
      int exact = 1, exist_exact = 1, allsmall = 1;
      for (int j = 0; j < N; j++) if (fld(Lc, j) > hb) allsmall = 0;
      for (u x = 0; x <= MW; x++) {
        u t = t90(x, Lc); int any = 0;
        for (int j = 0; j < N; j++) {
          u mask = (B * (j + 1) >= 64) ? ~0ULL : ((1ULL << (B * (j + 1))) - 1);
          u Xj = x & mask, Lj = Lc & mask;
          int got = fld(t, j) != 0;
          int knuth = (Xj < Lj) && fld(x, j) < hb;
          int thm = fld(x, j) < hb && Lj > Xj && (Lj - Xj) <= (hb << (B * j));
          if (got != knuth) { mism++; exact = 0; }
          if (got != thm) thm_bad++;
          if (fld(x, j) < fld(Lc, j)) any = 1;
        }
        if ((t != 0) != any) exist_exact = 0;
      }
      exactL += exact;
      if (exist_exact != allsmall) exist_bad++;
    }
    sprintf(buf, "b=%d n=%d: clause mismatches=%ld, theorem failures=%ld, constants with clause exact for all x=%ld, existence-test characterisation failures=%ld", B, N, mism, thm_bad, exactL, exist_bad);
    int ok = thm_bad == 0 && exist_bad == 0;
    if (B == 4) ok = ok && mism == 6011904;
    if (B == 8) ok = ok && mism == 1069531136L && exactL == 16513;
    rep("bytewise#8/#9 answer 94 general clause vs execution", ok, buf);
    /* exactness characterisation of the clause: each l_j < hb, or l_j = hb with all lower fields 0 */
    if (B == 8) { long cnt = 0; for (u Lc = 0; Lc <= MW; Lc++) { int c = 1; for (int j = 0; j < N; j++) { u lj = fld(Lc, j); u lower = (j == 0) ? 0 : (Lc & ((1ULL << (B * j)) - 1));
          if (!(lj < hb || (lj == hb && lower == 0))) c = 0; } cnt += c; }
      sprintf(buf, "%ld", cnt); rep("bytewise#9 characterisation counts 16513 constants", cnt == 16513, buf); }
  }
  /* 5. byte model (x_j, l_j, b_j) */
  { long dis = 0, bad = 0, hi = 0, at128 = 0, at128bad = 0;
    for (int xj = 0; xj < 256; xj++) for (int lj = 0; lj < 256; lj++) for (int bj = 0; bj < 2; bj++) {
      int v = (xj - lj - bj) & 255; int got = (v & 128) && !(xj & 128);
      int pr = xj < 128 && xj < lj + bj; int mine = xj < 128 && xj < lj + bj && lj + bj <= xj + 128;
      if (got != mine) bad++; if (got != pr) { dis++; if (lj >= 128) hi++; if (lj == 128) { at128++; if (!(xj == 0 && bj == 1)) at128bad++; } } }
    sprintf(buf, "disagreements=%ld of 131072, with l_j>=128: %ld, at l_j=128: %ld (outside x_j=0,b_j=1: %ld); my condition failures=%ld", dis, hi, at128, at128bad, bad);
    rep("zero-byte-test#4 byte model", dis == 16384 && hi == dis && at128bad == 0 && bad == 0, buf); }
  /* 6. named counterexamples at 64 bits */
  setup(8, 8);
  { u t1 = t90(0, 128 * L1), t2 = t90(0, 129), t3 = t90(0xffffffffffff0001ULL, 0x8101), t4 = t90(0, 0xc80a);
    sprintf(buf, "L=128*l,x=0: t=#%016llx; L=129,x=0: t=%llu; L=#8101,x=#ffffffffffff0001: t=%llu; x=0,l=#c80a: byte1=%llu",
            (unsigned long long)t1, (unsigned long long)t2, (unsigned long long)t3, (unsigned long long)fld(t4, 1));
    rep("bytewise#8/#9, zero-byte-test#4 named counterexamples (L=129: byte t_0 = 0, the whole word is not 0)", t1 == 0x80 && fld(t2, 0) == 0 && t2 == 0x8080808080808000ULL && t3 == 0 && fld(t4, 1) == 0, buf); }
  printf("\n%d of %d checks pass\n", checks - fails, checks);
  return fails != 0;
}

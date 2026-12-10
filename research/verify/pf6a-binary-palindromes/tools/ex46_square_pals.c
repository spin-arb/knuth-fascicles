/*
 * ex46_square_pals.c — Exact exhaustive enumeration of ALL positive integers x
 * whose square x^2 is an L-bit binary palindrome, for L_min <= L <= L_max
 * (supports up to L = 126 using exact 128-bit integer arithmetic).
 *
 * Method (Coriand's O(2^{L/4}) outside-in principle):
 *   Write x = a * 2^s + b with 0 <= b < 2^s, b odd, s = floor((L+2)/4) >= 1.
 *   Then x^2 = a^2 * 2^{2s} + a*b * 2^{s+1} + b^2 == b^2 (mod 2^{s+1}),
 *   so the bottom (s+1) bits of x^2 are r = b^2 mod 2^{s+1}.
 *   Since x^2 is an L-bit binary palindrome, its top (s+1) bits must be
 *   H = rev_{s+1}(r), forcing:
 *       H * 2^{L - s - 1} <= x^2 < (H + 1) * 2^{L - s - 1}.
 *   Exact integer square roots give [x_min, x_max], and we test every
 *   x in [x_min, x_max] with x == b (mod 2^s) (at most 1-2 candidates per b).
 *
 * Zero SAT solver dependence; zero floating-point rounding risk (exact u128 isqrt
 * with post-adjustment verification).
 */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef unsigned __int128 u128;

static uint16_t rev16[65536];

static void init_rev16(void) {
    for (uint32_t i = 0; i < 65536; i++) {
        uint16_t v = (uint16_t)i, r = 0;
        for (int b = 0; b < 16; b++) {
            r = (uint16_t)((r << 1) | (v & 1));
            v >>= 1;
        }
        rev16[i] = r;
    }
}

static inline uint64_t rev64(uint64_t v) {
    return ((uint64_t)rev16[v & 0xFFFFu] << 48) |
           ((uint64_t)rev16[(v >> 16) & 0xFFFFu] << 32) |
           ((uint64_t)rev16[(v >> 32) & 0xFFFFu] << 16) |
           ((uint64_t)rev16[(v >> 48) & 0xFFFFu]);
}

static inline uint64_t rev_bits(uint64_t v, int bits) {
    return rev64(v) >> (64 - bits);
}

static inline int is_pal_u128(u128 v, int bits) {
    if (bits <= 64) {
        uint64_t x = (uint64_t)v;
        return x == (rev64(x) >> (64 - bits));
    }
    int half = bits / 2; /* <= 63 for bits <= 126 */
    uint64_t lo = (uint64_t)(v & (((u128)1 << half) - 1));
    uint64_t hi = (uint64_t)(v >> (bits - half));
    return hi == (rev64(lo) >> (64 - half));
}

/* Exact floor(sqrt(n)) for u128, n < 2^126 (so sqrt(n) < 2^63). */
static inline uint64_t isqrt_u128(u128 n) {
    if (n == 0) return 0;
    /* Start from long double sqrt (64-bit mantissa on x86_64 -> exact or off by <=1). */
    uint64_t x = (uint64_t)sqrtl((long double)n);
    /* Newton refinement + exact boundary adjustment. */
    if (x == 0) x = 1;
    for (int iter = 0; iter < 3; iter++) {
        u128 q = n / x;
        uint64_t nx = (uint64_t)((x + q) >> 1);
        if (nx == x) break;
        x = nx;
    }
    while ((u128)(x + 1) * (u128)(x + 1) <= n) x++;
    while ((u128)x * (u128)x > n) x--;
    return x;
}

static void print_u128_dec(u128 v) {
    if (v == 0) {
        putchar('0');
        return;
    }
    char buf[48];
    int len = 0;
    while (v > 0) {
        buf[len++] = (char)('0' + (int)(v % 10));
        v /= 10;
    }
    while (len > 0) putchar(buf[--len]);
}

static void print_u128_bin(u128 v, int bits) {
    for (int i = bits - 1; i >= 0; i--) {
        putchar(((v >> i) & 1) ? '1' : '0');
    }
}

int main(int argc, char **argv) {
    int l_min = 1, l_max = 101;
    if (argc >= 3) {
        l_min = atoi(argv[1]);
        l_max = atoi(argv[2]);
    }
    if (l_max > 124) {
        fprintf(stderr, "l_max must be <= 124\n");
        return 1;
    }
    init_rev16();

    printf("index\tbits\tx\tx2\tx2_bin\n");
    int idx = 0;

    /* Handle small L <= 10 by direct brute force. */
    for (int L = l_min; L <= l_max && L <= 10; L++) {
        u128 lo = (u128)1 << (L - 1);
        u128 hi = ((u128)1 << L) - 1;
        uint64_t x0 = isqrt_u128(lo);
        if ((u128)x0 * x0 < lo) x0++;
        uint64_t x1 = isqrt_u128(hi);
        for (uint64_t x = x0; x <= x1; x++) {
            u128 z = (u128)x * x;
            if (is_pal_u128(z, L)) {
                idx++;
                printf("%d\t%d\t%llu\t", idx, L, (unsigned long long)x);
                print_u128_dec(z);
                putchar('\t');
                print_u128_bin(z, L);
                putchar('\n');
            }
        }
    }

    int start_L = l_min > 11 ? l_min : 11;
    for (int L = start_L; L <= l_max; L++) {
        int s = (L + 2) / 4; /* >= 3 */
        int top_bits = s + 1;
        int shift = L - top_bits;
        uint64_t step = 1ULL << s;
        uint64_t mask_sp1 = (1ULL << top_bits) - 1;
        uint64_t mask_s = step - 1;

        /* Collect solutions for this L (usually 0..3) and sort by x. */
        uint64_t sols[64];
        int nsol = 0;

        for (uint64_t b = 1; b < step; b += 2) {
            uint64_t r = ((uint64_t)((u128)b * b)) & mask_sp1;
            uint64_t H = rev_bits(r, top_bits);
            u128 z_lo = (u128)H << shift;
            u128 z_hi = ((u128)(H + 1) << shift) - 1;

            uint64_t x_min = isqrt_u128(z_lo);
            if ((u128)x_min * x_min < z_lo) x_min++;
            uint64_t x_max = isqrt_u128(z_hi);

            /* First x >= x_min with (x & mask_s) == b */
            uint64_t x = (x_min & ~mask_s) | b;
            if (x < x_min) x += step;

            for (; x <= x_max; x += step) {
                u128 z = (u128)x * x;
                if (is_pal_u128(z, L)) {
                    if (nsol < 64) sols[nsol++] = x;
                }
            }
        }

        /* Sort sols ascending */
        for (int i = 0; i < nsol; i++) {
            for (int j = i + 1; j < nsol; j++) {
                if (sols[j] < sols[i]) {
                    uint64_t tmp = sols[i];
                    sols[i] = sols[j];
                    sols[j] = tmp;
                }
            }
        }
        for (int i = 0; i < nsol; i++) {
            idx++;
            uint64_t x = sols[i];
            u128 z = (u128)x * x;
            printf("%d\t%d\t%llu\t", idx, L, (unsigned long long)x);
            print_u128_dec(z);
            putchar('\t');
            print_u128_bin(z, L);
            putchar('\n');
            fflush(stdout);
        }
    }
    return 0;
}

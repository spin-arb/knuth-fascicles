/*
 * ex43_enum.c — Exact exhaustive enumeration of odd n-bit binary palindrome
 * pairs (x <= y) whose product x*y is a 2n-bit binary palindrome (and separately
 * tracking (2n-1)-bit binary palindromes).
 *
 * Zero SAT solver dependence; uses 128-bit exact integer arithmetic.
 */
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

static inline uint64_t reverse_bits_u64(uint64_t v, int bits) {
    return rev64(v) >> (64 - bits);
}

static inline int is_pal_u128(u128 v, int bits) {
    /* Compare bit-by-bit in 16/64-bit chunks without branches for speed. */
    if (bits <= 64) {
        uint64_t x = (uint64_t)v;
        return x == (rev64(x) >> (64 - bits));
    }
    int half = bits / 2; /* <= 64 */
    uint64_t lo = (uint64_t)(v & (((u128)1 << half) - 1));
    uint64_t hi = (uint64_t)(v >> (bits - half));
    return hi == (rev64(lo) >> (64 - half));
}

int main(int argc, char **argv) {
    int n_min = 2, n_max = 34;
    const char *dump_n_str = NULL;
    int dump_n = 32;
    const char *dump_path = NULL;
    if (argc >= 3) {
        n_min = atoi(argv[1]);
        n_max = atoi(argv[2]);
    }
    if (argc >= 5) {
        dump_n = atoi(argv[3]);
        dump_path = argv[4];
    }
    (void)dump_n_str;
    init_rev16();

    FILE *df = NULL;
    if (dump_path) {
        df = fopen(dump_path, "w");
        if (!df) {
            perror("fopen dump_path");
            return 1;
        }
        fprintf(df, "n\tprod_bits\tx_dec\ty_dec\tx_hex\ty_hex\tz_hex\n");
    }

    printf("n\todd_pals\tunordered_2n\tordered_2n\tself_2n\tunordered_2n_minus_1\tordered_2n_minus_1\n");
    for (int n = n_min; n <= n_max; n++) {
        int half = (n + 1) / 2;
        uint64_t count = (uint64_t)1 << (half - 1);
        uint64_t *pals = (uint64_t *)malloc(count * sizeof(uint64_t));
        if (!pals) {
            fprintf(stderr, "OOM for n=%d\n", n);
            return 1;
        }
        for (uint64_t h = 0; h < count; h++) {
            uint64_t lo = (h << 1) | 1ULL; /* half bits, LSB = 1 */
            /* top half bits: reverse of lo, shifted */
            uint64_t hi = reverse_bits_u64(lo, half);
            uint64_t x;
            if (n % 2 == 0) {
                x = (hi << half) | lo;
            } else {
                x = (hi << (half - 1)) | lo;
            }
            pals[h] = x;
        }

        uint64_t unord_2n = 0, ord_2n = 0, self_2n = 0;
        uint64_t unord_2nm1 = 0, ord_2nm1 = 0;
        u128 thresh_2n = (u128)1 << (2 * n - 1);
        int top_shift_2n = 2 * n - 8;

        for (uint64_t i = 0; i < count; i++) {
            uint64_t x = pals[i];
            for (uint64_t j = i; j < count; j++) {
                uint64_t y = pals[j];
                u128 z = (u128)x * (u128)y;
                if (z >= thresh_2n) {
                    /* Quick 8-bit filter before full check */
                    if (n >= 4) {
                        uint8_t lo8 = (uint8_t)(z & 0xFFu);
                        uint8_t hi8 = (uint8_t)(z >> top_shift_2n);
                        if (hi8 != (uint8_t)(rev16[lo8] >> 8)) continue;
                    }
                    if (is_pal_u128(z, 2 * n)) {
                        unord_2n++;
                        if (i == j) {
                            ord_2n++;
                            self_2n++;
                        } else {
                            ord_2n += 2;
                        }
                        if (df && n == dump_n) {
                            uint64_t xo = (x <= y) ? x : y;
                            uint64_t yo = (x <= y) ? y : x;
                            uint64_t z_hi = (uint64_t)(z >> 64);
                            uint64_t z_lo = (uint64_t)z;
                            if (z_hi) {
                                fprintf(df, "%d\t%d\t%llu\t%llu\t%08llX\t%08llX\t%llX%016llX\n",
                                        n, 2 * n,
                                        (unsigned long long)xo, (unsigned long long)yo,
                                        (unsigned long long)xo, (unsigned long long)yo,
                                        (unsigned long long)z_hi, (unsigned long long)z_lo);
                            } else {
                                fprintf(df, "%d\t%d\t%llu\t%llu\t%08llX\t%08llX\t%016llX\n",
                                        n, 2 * n,
                                        (unsigned long long)xo, (unsigned long long)yo,
                                        (unsigned long long)xo, (unsigned long long)yo,
                                        (unsigned long long)z_lo);
                            }
                        }
                    }
                } else {
                    if (n >= 4) {
                        uint8_t lo8 = (uint8_t)(z & 0xFFu);
                        uint8_t hi8 = (uint8_t)(z >> (top_shift_2n - 1));
                        if (hi8 != (uint8_t)(rev16[lo8] >> 8)) continue;
                    }
                    if (is_pal_u128(z, 2 * n - 1)) {
                        unord_2nm1++;
                        ord_2nm1 += (i == j) ? 1 : 2;
                        if (df && n == dump_n) {
                            uint64_t z_hi = (uint64_t)(z >> 64);
                            uint64_t z_lo = (uint64_t)z;
                            if (z_hi) {
                                fprintf(df, "%d\t%d\t%llu\t%llu\t%08llX\t%08llX\t%llX%016llX\n",
                                        n, 2 * n - 1,
                                        (unsigned long long)x, (unsigned long long)y,
                                        (unsigned long long)x, (unsigned long long)y,
                                        (unsigned long long)z_hi, (unsigned long long)z_lo);
                            } else {
                                fprintf(df, "%d\t%d\t%llu\t%llu\t%08llX\t%08llX\t%016llX\n",
                                        n, 2 * n - 1,
                                        (unsigned long long)x, (unsigned long long)y,
                                        (unsigned long long)x, (unsigned long long)y,
                                        (unsigned long long)z_lo);
                            }
                        }
                    }
                }
            }
        }
        printf("%d\t%llu\t%llu\t%llu\t%llu\t%llu\t%llu\n",
               n,
               (unsigned long long)count,
               (unsigned long long)unord_2n,
               (unsigned long long)ord_2n,
               (unsigned long long)self_2n,
               (unsigned long long)unord_2nm1,
               (unsigned long long)ord_2nm1);
        fflush(stdout);
        free(pals);
    }
    if (df) fclose(df);
    return 0;
}

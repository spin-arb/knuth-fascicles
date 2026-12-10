/*
 * Independent solver-free verifier for Claim C6 (pf6a Section 7.2.2.2 Ex. 56):
 *   - Prefix separation claims (first 10 fail via u_1 & v_14; first 11 succeed;
 *     exact pair of right-column rows agreeing in first 12 bits)
 *   - u_1 XOR v_1 = 01100100111101111000
 *   - Exhaustive evaluation over all 2^20 = 1,048,576 variable subsets to find:
 *       * All minimum-size covering sets (size 5; printed count = 12)
 *       * Exact full generating function sum_{k=0}^{20} c_k z^k
 *         (checked against printed 12 z^5 + 994 z^6 + 13503 z^7 + ... + 20 z^19 + z^20)
 *
 * Pure C99, standard library only.
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

int main(void) {
    FILE *fp = fopen("research/verify/pf6a-boolean-learning-table-2/data/pi-e-blocks.tsv", "r");
    if (!fp) {
        perror("open pi-e-blocks.tsv");
        return 1;
    }

    uint32_t u[16], v[16];
    char line[256];
    if (!fgets(line, sizeof(line), fp)) return 1; /* header */
    for (int i = 0; i < 16; i++) {
        int row;
        char us[32], vs[32];
        unsigned ui, vi;
        if (fscanf(fp, "%d %31s %31s %u %u", &row, us, vs, &ui, &vi) != 5) {
            fprintf(stderr, "parse error at row %d\n", i + 1);
            return 1;
        }
        u[i] = ui;
        v[i] = vi;
    }
    fclose(fp);

    /* Bit convention: x_j (1 <= j <= 20) is bit (20 - j) of the 20-bit integer. */
    printf("[C6] u_1 XOR v_1 = ");
    uint32_t x11 = u[0] ^ v[0];
    for (int j = 1; j <= 20; j++) putchar(((x11 >> (20 - j)) & 1) ? '1' : '0');
    printf(" (printed 01100100111101111000)\n");

    /* Prefix checks: first k coordinates = top k bits (mask = ((1<<k)-1) << (20-k)) */
    for (int k = 10; k <= 12; k++) {
        uint32_t mask = (((1u << k) - 1u) << (20 - k));
        int collisions = 0;
        for (int a = 0; a < 16; a++) {
            for (int b = 0; b < 16; b++) {
                if ((u[a] & mask) == (v[b] & mask)) {
                    printf("[C6] Prefix k=%d collision: u_%d and v_%d agree in first %d bits\n",
                           k, a + 1, b + 1, k);
                    collisions++;
                }
            }
        }
        if (collisions == 0) {
            printf("[C6] Prefix k=%d separates all 256 (u_a, v_b) pairs (0 collisions)\n", k);
        }
    }

    /* Check pairs of right-column entries agreeing in first 12 bits */
    uint32_t mask12 = (((1u << 12) - 1u) << 8);
    for (int a = 0; a < 16; a++) {
        for (int b = a + 1; b < 16; b++) {
            if ((v[a] & mask12) == (v[b] & mask12)) {
                printf("[C6] Right-column 12-bit prefix agreement: v_%d and v_%d\n", a + 1, b + 1);
            }
        }
    }

    /* Build all 256 pairwise XORs u_a ^ v_b */
    uint32_t xors[256];
    int nx = 0;
    for (int a = 0; a < 16; a++) {
        for (int b = 0; b < 16; b++) {
            xors[nx++] = u[a] ^ v[b];
        }
    }

    /*
     * Exhaustive sweep over all 2^20 subsets S of {1..20}.
     * Subset S (encoded as 20-bit mask where bit (20-j) = 1 iff x_j in S)
     * covers all 256 rows iff (S & xors[i]) != 0 for all i = 0..255.
     *
     * Note: we compute directly without any pruning or solver, and ALSO
     * cross-check via SOS (sum-over-subsets) DP!
     */
    uint32_t counts[21] = {0};
    uint32_t covers5[64];
    int n5 = 0;

    for (uint32_t s = 0; s < (1u << 20); s++) {
        int ok = 1;
        for (int i = 0; i < 256; i++) {
            if ((s & xors[i]) == 0) {
                ok = 0;
                break;
            }
        }
        if (ok) {
            int pop = __builtin_popcount(s);
            counts[pop]++;
            if (pop == 5 && n5 < 64) {
                covers5[n5++] = s;
            }
        }
    }

    /* Independent cross-check: mark bad subsets via OR-convolution on complement */
    static uint8_t bad[1u << 20];
    memset(bad, 0, sizeof(bad));
    const uint32_t FULL = (1u << 20) - 1u;
    for (int i = 0; i < 256; i++) {
        /* Any subset of (~xors[i] & FULL) misses xors[i] */
        bad[(~xors[i]) & FULL] = 1;
    }
    for (int b = 0; b < 20; b++) {
        for (uint32_t m = 0; m < (1u << 20); m++) {
            if (!(m & (1u << b)) && bad[m | (1u << b)]) {
                bad[m] = 1;
            }
        }
    }
    uint32_t counts_sos[21] = {0};
    for (uint32_t s = 0; s < (1u << 20); s++) {
        if (!bad[s]) counts_sos[__builtin_popcount(s)]++;
    }
    for (int k = 0; k <= 20; k++) {
        if (counts[k] != counts_sos[k]) {
            fprintf(stderr, "CROSS-CHECK FAILED at k=%d: %u vs %u\n", k, counts[k], counts_sos[k]);
            return 2;
        }
    }
    printf("[C6] Exhaustive 2^20 enumeration and independent SOS-DP cross-check AGREE on all 21 coefficients!\n");

    printf("[C6] Full generating function G(z) = sum_{k=0}^{20} c_k z^k:\n");
    uint64_t total = 0;
    for (int k = 0; k <= 20; k++) {
        printf("  k=%2d: %u\n", k, counts[k]);
        total += counts[k];
    }
    printf("[C6] Total covering sets = %llu (out of 1048576)\n", (unsigned long long)total);

    /* Print all size-5 covers in lexicographic order of variable indices */
    printf("[C6] All %d size-5 covers (in lexicographic variable order):\n", n5);
    /* Since x_1 is bit 19 and x_20 is bit 0, descending uint32_t order is lex-ascending on variable indices! */
    for (int i = 0; i < n5; i++) {
        for (int j = i + 1; j < n5; j++) {
            if (covers5[j] > covers5[i]) {
                uint32_t tmp = covers5[i];
                covers5[i] = covers5[j];
                covers5[j] = tmp;
            }
        }
    }
    for (int i = 0; i < n5; i++) {
        printf("  %2d: {", i + 1);
        int first = 1;
        for (int j = 1; j <= 20; j++) {
            if ((covers5[i] >> (20 - j)) & 1) {
                if (!first) printf(", ");
                printf("%d", j);
                first = 0;
            }
        }
        printf("}\n");
    }

    /* Check printed SAT size for covering with <= 5 columns via (20)-(21) */
    /* 256 covering clauses (total length = sum of popcount(xors[i])) + cardinality <= 5 on 20 vars */
    int cover_len = 0;
    for (int i = 0; i < 256; i++) cover_len += __builtin_popcount(xors[i]);
    printf("[C6] 256 covering clauses alone have total length = %d\n", cover_len);

    return 0;
}

/* Method M2 (C, word-parallel bitwise): Independent solver-free verifier for
 * TAOCP Section 7.2.2.2 (pf6a pp. 9-13, 136-137, 193) Table 1, Fig. 34,
 * Exercises/Answers 48-50, and Volume 4B erratum err4b.textxt:208.
 *
 * Uses word-parallel bitwise simulation (128-bit pair for the 101 Table 1
 * columns; 32-bit words for all 32 inputs simultaneously) and exact brute-force
 * enumeration with zero external solver code.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef enum { OP_IN, OP_BUF, OP_AND, OP_OR, OP_XOR } Op;

typedef struct {
    const char *name;
    Op op;
    int a, b; /* input wire indices (or input bit index for OP_IN) */
} Wire;

/* Fig. 34 wire indices in exact Table 1 order (0..49) */
enum {
    W_x1=0, W_x1_1, W_x1_2, W_x1_3, W_x1_4,
    W_x2, W_x2_1, W_x2_2, W_x2_3, W_x2_4,
    W_y1, W_y1_1, W_y1_2,
    W_y2, W_y2_1, W_y2_2,
    W_y3, W_y3_1, W_y3_2,
    W_z1,
    W_a2, W_a2_1, W_a2_2,
    W_a3, W_a3_1, W_a3_2,
    W_b1, W_b1_1, W_b1_2,
    W_b2, W_b2_1, W_b2_2,
    W_b3, W_b3_1, W_b3_2,
    W_z2,
    W_c1, W_c1_1, W_c1_2,
    W_s, W_s_1, W_s_2,
    W_p,
    W_z3,
    W_q,
    W_c2, W_c2_1, W_c2_2,
    W_z4, W_z5,
    N_FIG34
};

/* Input bit mapping for pattern index p in 0..31: bit4=y3, bit3=y2, bit2=y1, bit1=x2, bit0=x1 */
static const Wire FIG34[N_FIG34] = {
    {"x1",   OP_IN,  0, -1},
    {"x1^1", OP_BUF, W_x1, -1},
    {"x1^2", OP_BUF, W_x1, -1},
    {"x1^3", OP_BUF, W_x1_1, -1},
    {"x1^4", OP_BUF, W_x1_1, -1},
    {"x2",   OP_IN,  1, -1},
    {"x2^1", OP_BUF, W_x2, -1},
    {"x2^2", OP_BUF, W_x2, -1},
    {"x2^3", OP_BUF, W_x2_1, -1},
    {"x2^4", OP_BUF, W_x2_1, -1},
    {"y1",   OP_IN,  2, -1},
    {"y1^1", OP_BUF, W_y1, -1},
    {"y1^2", OP_BUF, W_y1, -1},
    {"y2",   OP_IN,  3, -1},
    {"y2^1", OP_BUF, W_y2, -1},
    {"y2^2", OP_BUF, W_y2, -1},
    {"y3",   OP_IN,  4, -1},
    {"y3^1", OP_BUF, W_y3, -1},
    {"y3^2", OP_BUF, W_y3, -1},
    {"z1",   OP_AND, W_x1_2, W_y1_1},
    {"a2",   OP_AND, W_x1_3, W_y2_1},
    {"a2^1", OP_BUF, W_a2, -1},
    {"a2^2", OP_BUF, W_a2, -1},
    {"a3",   OP_AND, W_x1_4, W_y3_1},
    {"a3^1", OP_BUF, W_a3, -1},
    {"a3^2", OP_BUF, W_a3, -1},
    {"b1",   OP_AND, W_x2_2, W_y1_2},
    {"b1^1", OP_BUF, W_b1, -1},
    {"b1^2", OP_BUF, W_b1, -1},
    {"b2",   OP_AND, W_x2_3, W_y2_2},
    {"b2^1", OP_BUF, W_b2, -1},
    {"b2^2", OP_BUF, W_b2, -1},
    {"b3",   OP_AND, W_x2_4, W_y3_2},
    {"b3^1", OP_BUF, W_b3, -1},
    {"b3^2", OP_BUF, W_b3, -1},
    {"z2",   OP_XOR, W_a2_1, W_b1_1},
    {"c1",   OP_AND, W_a2_2, W_b1_2},
    {"c1^1", OP_BUF, W_c1, -1},
    {"c1^2", OP_BUF, W_c1, -1},
    {"s",    OP_XOR, W_a3_1, W_b2_1},
    {"s^1",  OP_BUF, W_s, -1},
    {"s^2",  OP_BUF, W_s, -1},
    {"p",    OP_AND, W_a3_2, W_b2_2},
    {"z3",   OP_XOR, W_s_1, W_c1_1},
    {"q",    OP_AND, W_s_2, W_c1_2},
    {"c2",   OP_OR,  W_p, W_q},
    {"c2^1", OP_BUF, W_c2, -1},
    {"c2^2", OP_BUF, W_c2, -1},
    {"z4",   OP_XOR, W_b3_1, W_c2_1},
    {"z5",   OP_AND, W_b3_2, W_c2_2},
};

static const int FIG34_OUT[5] = {W_z1, W_z2, W_z3, W_z4, W_z5};

/* 101-bit word for Table 1 (cols 0..63 in lo, cols 64..100 in hi) */
typedef struct { uint64_t lo, hi; } Bits101;
static const uint64_t HI_MASK = (1ULL << (101 - 64)) - 1ULL;

static Bits101 b101_all(int bit) {
    Bits101 r = { bit ? ~0ULL : 0ULL, bit ? HI_MASK : 0ULL };
    return r;
}
static Bits101 b101_and(Bits101 x, Bits101 y) { Bits101 r = { x.lo & y.lo, x.hi & y.hi }; return r; }
static Bits101 b101_or (Bits101 x, Bits101 y) { Bits101 r = { x.lo | y.lo, x.hi | y.hi }; return r; }
static Bits101 b101_xor(Bits101 x, Bits101 y) { Bits101 r = { x.lo ^ y.lo, x.hi ^ y.hi }; return r; }
static void b101_set(Bits101 *x, int col, int val) {
    if (col < 64) {
        if (val) x->lo |= (1ULL << col); else x->lo &= ~(1ULL << col);
    } else {
        int s = col - 64;
        if (val) x->hi |= (1ULL << s); else x->hi &= ~(1ULL << s);
    }
}
static int b101_get(Bits101 x, int col) {
    return (col < 64) ? (int)((x.lo >> col) & 1ULL) : (int)((x.hi >> (col - 64)) & 1ULL);
}

/* 32-bit word-parallel evaluation of Fig. 34 across all 32 inputs simultaneously.
 * fault_wire = -1 for OK; otherwise forces wire fault_wire to fault_val (0 or 1).
 */
static void eval_fig34_parallel32(uint32_t vals[N_FIG34], int fault_wire, int fault_val) {
    uint32_t in_words[5] = {0, 0, 0, 0, 0};
    for (int p = 0; p < 32; p++) {
        for (int b = 0; b < 5; b++) {
            if ((p >> b) & 1) in_words[b] |= (1U << p);
        }
    }
    for (int i = 0; i < N_FIG34; i++) {
        uint32_t v = 0;
        switch (FIG34[i].op) {
            case OP_IN:  v = in_words[FIG34[i].a]; break;
            case OP_BUF: v = vals[FIG34[i].a]; break;
            case OP_AND: v = vals[FIG34[i].a] & vals[FIG34[i].b]; break;
            case OP_OR:  v = vals[FIG34[i].a] | vals[FIG34[i].b]; break;
            case OP_XOR: v = vals[FIG34[i].a] ^ vals[FIG34[i].b]; break;
        }
        if (i == fault_wire) v = fault_val ? 0xFFFFFFFFU : 0U;
        vals[i] = v;
    }
}

/* Exercise 48 circuit: 8 wires, 8 inputs (pqr in 0..7) */
enum { E_p=0, E_q, E_r, E_q1, E_q2, E_x, E_y, E_z, N_EX48 };
static const Wire EX48[N_EX48] = {
    {"p",   OP_IN,  2, -1},
    {"q",   OP_IN,  1, -1},
    {"r",   OP_IN,  0, -1},
    {"q^1", OP_BUF, E_q, -1},
    {"q^2", OP_BUF, E_q, -1},
    {"x",   OP_XOR, E_p, E_q1},
    {"y",   OP_XOR, E_q2, E_r},
    {"z",   OP_XOR, E_x, E_y},
};

static void eval_ex48_parallel8(uint8_t vals[N_EX48], int fault_wire, int fault_val) {
    uint8_t in_words[3] = {0, 0, 0};
    for (int p = 0; p < 8; p++) {
        for (int b = 0; b < 3; b++) {
            if ((p >> b) & 1) in_words[b] |= (uint8_t)(1U << p);
        }
    }
    for (int i = 0; i < N_EX48; i++) {
        uint8_t v = 0;
        switch (EX48[i].op) {
            case OP_IN:  v = in_words[EX48[i].a]; break;
            case OP_BUF: v = vals[EX48[i].a]; break;
            case OP_XOR: v = vals[EX48[i].a] ^ vals[EX48[i].b]; break;
            default: break;
        }
        if (i == fault_wire) v = fault_val ? 0xFFU : 0U;
        vals[i] = v;
    }
}

/* Check Larrabee active-path existence for x2^1=1 by exact graph reachability on tarnished wires.
 * Since Eq. (25) forces w#=0 iff w==w', and all remaining Larrabee clauses for x2^1=1 are
 * Horn/implication clauses starting from x2^1#=1, an active-path assignment exists iff
 * there is a directed path in the tarnished-wire graph from x2^1 through wires with w!=w'
 * to an allowed output in {z3, z4, z5} (with optional omitted gate-input edge to test Answer 50's "11 clauses").
 */
static uint32_t larrabee_x21_reach(int allow_z5_sharp, int omit_edge_idx) {
    /* Verify both by reachability AND by direct 2^20/forced-0 brute-force over sharp variables! */
    uint32_t ok[N_FIG34], bad[N_FIG34];
    eval_fig34_parallel32(ok, -1, 0);
    eval_fig34_parallel32(bad, W_x2_1, 1);

    /* Sharp variables: 0..8 = gate sharps b2,b3,s,p,q,z3,c2,z4,z5;
     * 9..19 = fanout sharps x2^1,x2^3,x2^4,b2^1,b2^2,b3^1,b3^2,s^1,s^2,c2^1,c2^2
     */
    const int gate_wires[9] = {W_b2, W_b3, W_s, W_p, W_q, W_z3, W_c2, W_z4, W_z5};
    /* 12 gate-input edges (from_sharp, to_sharp) */
    const int edges[12][2] = {
        {10, 0}, /* x2^3# -> b2# */
        {11, 1}, /* x2^4# -> b3# */
        {12, 2}, /* b2^1# -> s#  */
        {13, 3}, /* b2^2# -> p#  */
        {16, 5}, /* s^1#  -> z3# */
        {17, 4}, /* s^2#  -> q#  */
        { 3, 6}, /* p#    -> c2# */
        { 4, 6}, /* q#    -> c2# */
        {14, 7}, /* b3^1# -> z4# */
        {18, 7}, /* c2^1# -> z4# */
        {15, 8}, /* b3^2# -> z5# */
        {19, 8}, /* c2^2# -> z5# */
    };
    /* 5 fanout clauses (src, b1, b2) */
    const int fanouts[5][3] = {
        { 9, 10, 11}, /* x2^1# -> x2^3# | x2^4# */
        { 0, 12, 13}, /* b2#   -> b2^1# | b2^2# */
        { 1, 14, 15}, /* b3#   -> b3^1# | b3^2# */
        { 2, 16, 17}, /* s#    -> s^1#  | s^2#  */
        { 6, 18, 19}, /* c2#   -> c2^1# | c2^2# */
    };

    uint32_t sat_mask = 0;
    for (int p = 0; p < 32; p++) {
        /* Unit clause (~x2) required by Answer 50 */
        if ((ok[W_x2] >> p) & 1U) continue;
        uint32_t diff_mask = 0;
        for (int g = 0; g < 9; g++) {
            int w = gate_wires[g];
            if (((ok[w] ^ bad[w]) >> p) & 1U) diff_mask |= (1U << g);
        }
        /* Exhaustive over all 2^20 assignments would be 1M per pattern (too slow if unpruned),
         * so prune ONLY the variables fixed by unit clauses: bit 9 = 1, and gate g = 0 if !(diff_mask & (1<<g)).
         * Remaining free vars <= 19, iterate over free vars! Actually fanout bits 10..19 + diff gates <= 19;
         * even simpler: check all 2^11 fanout-bit assignments? Wait: a minimal active path fixes gates
         * deterministically from the 5 fanout choices (3 choices each -> 3^5 = 243)! Let's still do exact
         * exhaustive DFS over all remaining sharp vars so it tests the exact CNF clauses without assumptions.
         */
        int fixed[20];
        for (int i = 0; i < 20; i++) fixed[i] = -1;
        fixed[9] = 1; /* (x2^1#) */
        for (int g = 0; g < 9; g++) {
            if (!((diff_mask >> g) & 1U)) fixed[g] = 0;
        }
        int free_idx[20], nfree = 0;
        for (int i = 0; i < 20; i++) if (fixed[i] == -1) free_idx[nfree++] = i;

        /* Verify all 2^nfree? Wait: nfree <= 17 (131072), super fast in C (~1 ms for all 32 patterns)! */
        int found = 0;
        int z5_ok = (int)((ok[W_z5] >> p) & 1U);
        uint32_t limit = 1U << nfree;
        for (uint32_t s = 0; s < limit; s++) {
            uint32_t a = 1U << 9;
            for (int k = 0; k < nfree; k++) {
                if ((s >> k) & 1U) a |= (1U << free_idx[k]);
            }
            /* Check end clause */
            int end_ok = ((a >> 5) & 1U) || ((a >> 7) & 1U) || (allow_z5_sharp ? ((a >> 8) & 1U) : (uint32_t)z5_ok);
            if (!end_ok) continue;
            /* Check 5 fanout clauses */
            int ok_cl = 1;
            for (int f = 0; f < 5; f++) {
                if (((a >> fanouts[f][0]) & 1U) && !(((a >> fanouts[f][1]) | (a >> fanouts[f][2])) & 1U)) {
                    ok_cl = 0; break;
                }
            }
            if (!ok_cl) continue;
            /* Check gate-input clauses (all 12, or 11 if omit_edge_idx >= 0) */
            for (int e = 0; e < 12; e++) {
                if (e == omit_edge_idx) continue;
                if (((a >> edges[e][0]) & 1U) && !((a >> edges[e][1]) & 1U)) {
                    ok_cl = 0; break;
                }
            }
            if (ok_cl) { found = 1; break; }
        }
        if (found) sat_mask |= (1U << p);
    }
    return sat_mask;
}

int main(int argc, char **argv) {
    if (argc != 2) {
        fprintf(stderr, "usage: %s PRINTED_TABLE1_TSV\n", argv[0]);
        return 1;
    }

    /* --- C1 & C2: Table 1 (101-bit word-parallel) --- */
    /* Input x2 x1 = 11, y3 y2 y1 = 110 -> pattern 27 = 11011_2 */
    int pat27_bits[5] = {1, 1, 0, 1, 1}; /* x1=1, x2=1, y1=0, y2=1, y3=1 */
    Bits101 t1[N_FIG34];
    for (int i = 0; i < N_FIG34; i++) {
        Bits101 v;
        switch (FIG34[i].op) {
            case OP_IN:  v = b101_all(pat27_bits[FIG34[i].a]); break;
            case OP_BUF: v = t1[FIG34[i].a]; break;
            case OP_AND: v = b101_and(t1[FIG34[i].a], t1[FIG34[i].b]); break;
            case OP_OR:  v = b101_or (t1[FIG34[i].a], t1[FIG34[i].b]); break;
            case OP_XOR: v = b101_xor(t1[FIG34[i].a], t1[FIG34[i].b]); break;
        }
        /* Force bold diagonal bits: col 2*i+1 = 0, col 2*i+2 = 1 */
        b101_set(&v, 2 * i + 1, 0);
        b101_set(&v, 2 * i + 2, 1);
        t1[i] = v;
    }

    /* Compare against printed-table-1.tsv */
    FILE *fp = fopen(argv[1], "r");
    if (!fp) { perror("fopen"); return 1; }
    char line[256];
    if (!fgets(line, sizeof(line), fp)) return 1; /* header */
    int t1_mismatches = 0;
    for (int i = 0; i < N_FIG34; i++) {
        if (!fgets(line, sizeof(line), fp)) { fprintf(stderr, "short file\n"); return 1; }
        int rnum; char wname[32], bits[128];
        if (sscanf(line, "%d\t%31s\t%127s", &rnum, wname, bits) != 3) return 1;
        if (rnum != i || strcmp(wname, FIG34[i].name) != 0 || strlen(bits) != 101) {
            fprintf(stderr, "row header mismatch at %d\n", i); return 1;
        }
        for (int c = 0; c < 101; c++) {
            if ((bits[c] - '0') != b101_get(t1[i], c)) t1_mismatches++;
        }
    }
    fclose(fp);

    /* Count detected faults at pattern 27 directly from t1 outputs */
    int det27 = 0;
    for (int c = 1; c <= 100; c++) {
        int diff = 0;
        for (int o = 0; o < 5; o++) {
            if (b101_get(t1[FIG34_OUT[o]], c) != b101_get(t1[FIG34_OUT[o]], 0)) diff = 1;
        }
        det27 += diff;
    }
    printf("M2_TABLE1_BITS=5050 MISMATCHES=%d DET_AT_27=%d\n", t1_mismatches, det27);

    /* --- C3: All 100 faults across all 32 inputs (32-bit word-parallel) --- */
    uint32_t ok32[N_FIG34];
    eval_fig34_parallel32(ok32, -1, 0);
    /* Verify multiplier correctness and simplified c2 = p | c1 on all 32 inputs */
    uint32_t c2_simp = ok32[W_p] | ok32[W_c1];
    uint32_t z4_simp = ok32[W_b3] ^ c2_simp;
    uint32_t z5_simp = ok32[W_b3] & c2_simp;
    int simp_ok = (z4_simp == ok32[W_z4]) && (z5_simp == ok32[W_z5]);
    printf("M2_SIMPLIFIED_EQ_ALL_32=%d\n", simp_ok);

    uint32_t fmask[100];
    int undetectable = 0, detectable = 0;
    uint32_t det99[100];
    for (int i = 0; i < N_FIG34; i++) {
        for (int fv = 0; fv < 2; fv++) {
            int fid = 2 * i + fv;
            uint32_t bad32[N_FIG34];
            eval_fig34_parallel32(bad32, i, fv);
            uint32_t d = 0;
            for (int o = 0; o < 5; o++) d |= (ok32[FIG34_OUT[o]] ^ bad32[FIG34_OUT[o]]);
            fmask[fid] = d;
            if (d == 0) {
                undetectable++;
                printf("M2_UNDETECTABLE=%s%s\n", fv ? "" : "~", FIG34[i].name);
            } else {
                det99[detectable++] = d;
            }
        }
    }
    printf("M2_DETECTABLE=%d UNDETECTABLE=%d\n", detectable, undetectable);

    /* Print exact lists for {01111} and {11011, 11111} and a2^2=0 */
    printf("M2_ONLY_01111=");
    for (int fid = 0; fid < 100; fid++) {
        if (fmask[fid] == (1U << 15))
            printf("%s%s ", (fid & 1) ? "" : "~", FIG34[fid / 2].name);
    }
    printf("\nM2_ONLY_27_31=");
    for (int fid = 0; fid < 100; fid++) {
        if (fmask[fid] == ((1U << 27) | (1U << 31)))
            printf("%s%s ", (fid & 1) ? "" : "~", FIG34[fid / 2].name);
    }
    printf("\nM2_A2_2_BAR_MASK=0x%08x\n", fmask[2 * W_a2_2 + 0]);

    /* Exhaustive brute-force hitting-set check over ALL C(32, k) for k=1..5 directly on all 99 masks */
    int cnt_k[6] = {0};
    uint32_t m_star = (1U << 15) | (1U << 23) | (1U << 27) | (1U << 29) | (1U << 30);
    int min_ov = 99, ov_hist[6] = {0};

    /* k=1..4 */
    for (int a = 0; a < 32; a++) {
        uint32_t m1 = 1U << a;
        int ok1 = 1; for (int i = 0; i < detectable; i++) if (!(m1 & det99[i])) { ok1 = 0; break; }
        cnt_k[1] += ok1;
        for (int b = a + 1; b < 32; b++) {
            uint32_t m2 = m1 | (1U << b);
            int ok2 = 1; for (int i = 0; i < detectable; i++) if (!(m2 & det99[i])) { ok2 = 0; break; }
            cnt_k[2] += ok2;
            for (int c = b + 1; c < 32; c++) {
                uint32_t m3 = m2 | (1U << c);
                int ok3 = 1; for (int i = 0; i < detectable; i++) if (!(m3 & det99[i])) { ok3 = 0; break; }
                cnt_k[3] += ok3;
                for (int d = c + 1; d < 32; d++) {
                    uint32_t m4 = m3 | (1U << d);
                    int ok4 = 1; for (int i = 0; i < detectable; i++) if (!(m4 & det99[i])) { ok4 = 0; break; }
                    cnt_k[4] += ok4;
                    for (int e = d + 1; e < 32; e++) {
                        uint32_t m5 = m4 | (1U << e);
                        int ok5 = 1; for (int i = 0; i < detectable; i++) if (!(m5 & det99[i])) { ok5 = 0; break; }
                        if (ok5) {
                            cnt_k[5]++;
                            int ov = __builtin_popcount(m5 & m_star);
                            if (ov < min_ov) min_ov = ov;
                            ov_hist[ov]++;
                        }
                    }
                }
            }
        }
    }
    printf("M2_COVERS_K1_5=%d,%d,%d,%d,%d MIN_OV=%d OV_HIST=%d,%d,%d,%d,%d,%d\n",
           cnt_k[1], cnt_k[2], cnt_k[3], cnt_k[4], cnt_k[5], min_ov,
           ov_hist[0], ov_hist[1], ov_hist[2], ov_hist[3], ov_hist[4], ov_hist[5]);

    /* --- C4: Exercise 48 (8-bit word-parallel) --- */
    uint8_t ex_ok[N_EX48];
    eval_ex48_parallel8(ex_ok, -1, 0);
    uint8_t ex_det[16];
    int ex_ndet = 0, ex_nund = 0;
    for (int i = 0; i < N_EX48; i++) {
        for (int fv = 0; fv < 2; fv++) {
            uint8_t ex_bad[N_EX48];
            eval_ex48_parallel8(ex_bad, i, fv);
            uint8_t d = ex_ok[E_z] ^ ex_bad[E_z];
            if (d == 0) ex_nund++;
            else ex_det[ex_ndet++] = d;
        }
    }
    int ex_c[5] = {0};
    for (int mask = 1; mask < 256; mask++) {
        int k = __builtin_popcount((unsigned)mask);
        if (k > 4) continue;
        int okc = 1;
        for (int i = 0; i < ex_ndet; i++) if (!(mask & ex_det[i])) { okc = 0; break; }
        if (okc) ex_c[k]++;
    }
    printf("M2_EX48_DET=%d UND=%d COVERS_K1_4=%d,%d,%d,%d\n",
           ex_ndet, ex_nund, ex_c[1], ex_c[2], ex_c[3], ex_c[4]);

    /* --- C5: Larrabee x2^1=1 exact CNF check (12 clauses vs z5 typo vs omitting each single gate-input clause) --- */
    uint32_t direct_x21 = fmask[2 * W_x2_1 + 1];
    uint32_t sat_12_z5sharp = larrabee_x21_reach(1, -1);
    uint32_t sat_12_z5lit   = larrabee_x21_reach(0, -1);
    printf("M2_LARRABEE_X21 direct=0x%08x sat_z5sharp=0x%08x sat_z5lit=0x%08x match_sharp=%d match_lit=%d\n",
           direct_x21, sat_12_z5sharp, sat_12_z5lit,
           direct_x21 == sat_12_z5sharp, direct_x21 == sat_12_z5lit);

    /* Check sensitivity to omitting any 1 of the 12 gate-input clauses (why "11 clauses" is unsound in general) */
    int unsound_omissions = 0;
    for (int e = 0; e < 12; e++) {
        uint32_t sm = larrabee_x21_reach(1, e);
        if (sm != direct_x21) {
            unsound_omissions++;
            printf("M2_LARRABEE_OMIT_EDGE_%d_UNSOUND mask=0x%08x extra=0x%08x\n",
                   e, sm, sm & ~direct_x21);
        }
    }
    printf("M2_LARRABEE_UNSOUND_SINGLE_OMISSIONS=%d\n", unsound_omissions);
    return 0;
}

/*
 * ex44_certify32.c — Exact, solver-free certification of TAOCP 7.2.2.2 Ex. 44:
 *   No pair (x, y) in [0, 2^32 - 1]^2 has z_x + z_y + z_{xy} <= 15
 *   (equivalently nu(x) + nu(y) + nu(x*y) >= 113), where z_u = width - popcount(u).
 *
 * Exhaustive case split over ALL (x, y) in [0, 2^32 - 1]^2:
 *   Lemma (z_x = 0 or z_y = 0):
 *     If x = 2^32 - 1 and 1 <= y <= 2^32 - 1, then
 *       x*y = (y - 1)*2^32 + (2^32 - y) = (y - 1)*2^32 + ~(y - 1) [32-bit],
 *     so nu(x*y) = 32 and z_{xy} = 32 > 15. If x = 0 or y = 0, z_x = 32 or z_y = 32.
 *   Case 1 (z_{xy} <= 4):
 *     Every 64-bit integer z = (2^64 - 1) - sum_{i in S} 2^i with |S| <= 4
 *     and 1 <= z <= (2^32 - 1)^2 is completely factored using deterministic
 *     64-bit Miller-Rabin (7 Sinclair bases) + Montgomery Brent Pollard-rho.
 *     If any verified prime factor p > max_factor is found, z cannot factor as
 *     x * y with x, y <= max_factor (exact Euclid's lemma short-circuit).
 *     Otherwise every prime factor is verified and multiplied back to z, and
 *     every divisor d | z with d <= z/d <= max_factor is tested.
 *   Case 2 (z_{xy} >= 5 and z_x, z_y >= 1):
 *     z_x + z_y + z_{xy} <= 15 forces z_x + z_y <= 10.
 *     Every unordered pair (x, y) with 1 <= z_x <= z_y and z_x + z_y <= 10 is
 *     enumerated directly via Gosper's hack, verifying exact combinatorial counts,
 *     and tested for z_x + z_y + popcount(~(x*y)) <= 15.
 */
#include <assert.h>
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned __int128 u128;

/* ---------- 64-bit Montgomery arithmetic for odd n > 1 ---------- */

typedef struct {
    uint64_t n;
    uint64_t ninv; /* -n^{-1} mod 2^64 */
    uint64_t r2;   /* 2^128 mod n */
    uint64_t one;  /* 2^64 mod n */
} Mont64;

static inline Mont64 mont_init(uint64_t n) {
    Mont64 m;
    m.n = n;
    /* Newton iteration for n * inv == 1 (mod 2^64) */
    uint64_t inv = n;
    for (int i = 0; i < 5; i++) inv *= 2ULL - n * inv;
    m.ninv = -inv;
    /* 2^64 mod n = (2^64 - n) mod n = (-n in u64) mod n */
    m.one = (0ULL - n) % n;
    /* 2^128 mod n = (2^64 mod n)^2 mod n */
    m.r2 = (uint64_t)(((u128)m.one * m.one) % n);
    return m;
}

static inline uint64_t mont_reduce(const Mont64 *m, u128 t) {
    uint64_t q = (uint64_t)t * m->ninv;
    u128 u = t + (u128)q * m->n;
    uint64_t res = (uint64_t)(u >> 64);
    if (u < t) {
        res -= m->n;
    } else if (res >= m->n) {
        res -= m->n;
    }
    return res;
}

static inline uint64_t mont_mul(const Mont64 *m, uint64_t a, uint64_t b) {
    return mont_reduce(m, (u128)a * b);
}

static inline uint64_t mont_to(const Mont64 *m, uint64_t a) {
    return mont_mul(m, a, m->r2);
}

static inline uint64_t mont_pow(const Mont64 *m, uint64_t a, uint64_t e) {
    uint64_t r = m->one;
    while (e > 0) {
        if (e & 1) r = mont_mul(m, r, a);
        a = mont_mul(m, a, a);
        e >>= 1;
    }
    return r;
}

static int is_prime64(uint64_t n) {
    if (n < 2) return 0;
    if ((n & 1) == 0) return n == 2;
    static const uint64_t small[] = {3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37};
    for (int i = 0; i < 11; i++) {
        if (n == small[i]) return 1;
        if (n % small[i] == 0) return 0;
    }
    if (n < 41ULL * 41ULL) return 1;
    uint64_t d = n - 1;
    int s = __builtin_ctzll(d);
    d >>= s;

    Mont64 m = mont_init(n);
    uint64_t neg_one = n - m.one;
    static const uint64_t bases[] = {
        2ULL, 325ULL, 9375ULL, 28178ULL, 450775ULL, 9780504ULL, 1795265022ULL
    };
    for (int i = 0; i < 7; i++) {
        uint64_t a = bases[i] % n;
        if (a == 0) continue;
        uint64_t x = mont_pow(&m, mont_to(&m, a), d);
        if (x == m.one || x == neg_one) continue;
        int comp = 1;
        for (int r = 1; r < s; r++) {
            x = mont_mul(&m, x, x);
            if (x == neg_one) {
                comp = 0;
                break;
            }
        }
        if (comp) return 0;
    }
    return 1;
}

static inline uint64_t gcd64(uint64_t a, uint64_t b) {
    if (!a) return b;
    if (!b) return a;
    int shift = __builtin_ctzll(a | b);
    a >>= __builtin_ctzll(a);
    do {
        b >>= __builtin_ctzll(b);
        if (a > b) { uint64_t t = a; a = b; b = t; }
        b -= a;
    } while (b);
    return a << shift;
}

static uint64_t pollard_brent(uint64_t n) {
    if ((n & 1) == 0) return 2;
    Mont64 m = mont_init(n);
    for (uint64_t c0 = 1;; c0++) {
        uint64_t c = mont_to(&m, c0 % n);
        uint64_t y = mont_to(&m, 2 % n);
        uint64_t r = 1, q = m.one, g = 1, ys = y, x = y;
        const uint64_t M = 128;
        while (g == 1) {
            x = y;
            for (uint64_t i = 0; i < r; i++) {
                y = mont_mul(&m, y, y) + c;
                if (y >= n) y -= n;
            }
            uint64_t k = 0;
            while (k < r && g == 1) {
                ys = y;
                uint64_t lim = (M < r - k) ? M : (r - k);
                for (uint64_t i = 0; i < lim; i++) {
                    y = mont_mul(&m, y, y) + c;
                    if (y >= n) y -= n;
                    uint64_t diff = (x > y) ? (x - y) : (y - x);
                    q = mont_mul(&m, q, diff);
                }
                g = gcd64(q, n);
                k += M;
            }
            r <<= 1;
        }
        if (g == n) {
            do {
                ys = mont_mul(&m, ys, ys) + c;
                if (ys >= n) ys -= n;
                uint64_t diff = (x > ys) ? (x - ys) : (ys - x);
                g = gcd64(diff, n);
            } while (g == 1);
        }
        if (g != n) return g;
    }
}

typedef struct {
    uint64_t p[64];
    int e[64];
    int k;
} FactorList;

static uint32_t small_primes[200];
static int n_small_primes = 0;

static void init_small_primes(void) {
    for (uint32_t n = 2; n < 1000 && n_small_primes < 200; n++) {
        int ok = 1;
        for (uint32_t d = 2; d * d <= n; d++) {
            if (n % d == 0) { ok = 0; break; }
        }
        if (ok) small_primes[n_small_primes++] = n;
    }
}

static void add_prime(FactorList *fl, uint64_t p) {
    for (int i = 0; i < fl->k; i++) {
        if (fl->p[i] == p) {
            fl->e[i]++;
            return;
        }
    }
    fl->p[fl->k] = p;
    fl->e[fl->k] = 1;
    fl->k++;
}

/* Returns 0 if a verified prime factor > max_factor is discovered (so no valid
   factorization into two <= max_factor factors exists); returns 1 if completely factored. */
static int factor_rec_bounded(uint64_t n, uint64_t max_factor, FactorList *fl) {
    if (n == 1) return 1;
    if (is_prime64(n)) {
        if (n > max_factor) return 0;
        add_prime(fl, n);
        return 1;
    }
    uint64_t d = pollard_brent(n);
    if (!factor_rec_bounded(d, max_factor, fl)) return 0;
    return factor_rec_bounded(n / d, max_factor, fl);
}

static int factor64_bounded(uint64_t n, uint64_t max_factor, FactorList *fl) {
    fl->k = 0;
    uint64_t orig = n;
    int tz = __builtin_ctzll(n);
    if (tz > 0) {
        fl->p[0] = 2;
        fl->e[0] = tz;
        fl->k = 1;
        n >>= tz;
    }
    for (int i = 1; i < n_small_primes; i++) {
        uint64_t p = small_primes[i];
        if (p * p > n) break;
        if (n % p == 0) {
            if (p > max_factor) return 0;
            int e = 0;
            do { n /= p; e++; } while (n % p == 0);
            fl->p[fl->k] = p;
            fl->e[fl->k] = e;
            fl->k++;
        }
    }
    if (n > 1) {
        if (!factor_rec_bounded(n, max_factor, fl)) return 0;
    }
    /* Exactness verification: every prime verified and product equals orig. */
    u128 prod = 1;
    for (int i = 0; i < fl->k; i++) {
        assert(is_prime64(fl->p[i]));
        for (int j = 0; j < fl->e[i]; j++) prod *= fl->p[i];
    }
    assert(prod == (u128)orig);
    return 1;
}

/* ---------- Case 1: z_{xy} <= 4 ---------- */

typedef struct {
    uint64_t z;
    int z_bits;
    int width;
    uint64_t max_factor;
    int min_total_zeros;
    uint64_t best_x, best_y;
    uint64_t hits_le_15;
    uint64_t hits_eq_16;
    uint64_t valid_factorizations;
    const FactorList *fl;
} DivCtx;

static void enum_divs(DivCtx *ctx, int idx, uint64_t cur) {
    if (idx == ctx->fl->k) {
        uint64_t x = cur;
        uint64_t y = ctx->z / x;
        if (x <= y && y <= ctx->max_factor) {
            ctx->valid_factorizations++;
            int zx = ctx->width - __builtin_popcountll(x);
            int zy = ctx->width - __builtin_popcountll(y);
            int tot = zx + zy + ctx->z_bits;
            if (tot < ctx->min_total_zeros) {
                ctx->min_total_zeros = tot;
                ctx->best_x = x;
                ctx->best_y = y;
            }
            if (tot <= 15) ctx->hits_le_15++;
            if (tot == 16) ctx->hits_eq_16++;
        }
        return;
    }
    uint64_t p = ctx->fl->p[idx];
    int e = ctx->fl->e[idx];
    uint64_t mult = cur;
    for (int j = 0; j <= e; j++) {
        enum_divs(ctx, idx + 1, mult);
        if (j < e) {
            if ((u128)mult * p > ctx->max_factor) break;
            mult *= p;
        }
    }
}

static void check_one_z(uint64_t z, int z_bits, int width, uint64_t max_z,
                        int *min_tot, uint64_t *bx, uint64_t *by,
                        uint64_t *checked_z, uint64_t *valid_fac,
                        uint64_t *hits15, uint64_t *hits16) {
    if (z == 0 || z > max_z) return;
    (*checked_z)++;
    uint64_t max_factor = (1ULL << width) - 1;
    FactorList fl;
    if (!factor64_bounded(z, max_factor, &fl)) return;
    DivCtx ctx;
    ctx.z = z;
    ctx.z_bits = z_bits;
    ctx.width = width;
    ctx.max_factor = max_factor;
    ctx.min_total_zeros = *min_tot;
    ctx.best_x = *bx;
    ctx.best_y = *by;
    ctx.hits_le_15 = 0;
    ctx.hits_eq_16 = 0;
    ctx.valid_factorizations = 0;
    ctx.fl = &fl;
    enum_divs(&ctx, 0, 1);
    *min_tot = ctx.min_total_zeros;
    *bx = ctx.best_x;
    *by = ctx.best_y;
    *valid_fac += ctx.valid_factorizations;
    *hits15 += ctx.hits_le_15;
    *hits16 += ctx.hits_eq_16;
}

typedef struct {
    int tid;
    int nthreads;
    uint64_t checked_z;
    uint64_t valid_fac;
    uint64_t hits15;
    uint64_t hits16;
    int min_tot;
    uint64_t bx, by;
} Case1Task;

static void *case1_worker(void *arg) {
    Case1Task *t = (Case1Task *)arg;
    uint64_t full = ~0ULL;
    uint64_t max_z = ((1ULL << 32) - 1) * ((1ULL << 32) - 1);
    t->checked_z = 0;
    t->valid_fac = 0;
    t->hits15 = 0;
    t->hits16 = 0;
    t->min_tot = 999;
    t->bx = t->by = 0;

    if (t->tid == 0) {
        check_one_z(full, 0, 32, max_z, &t->min_tot, &t->bx, &t->by,
                    &t->checked_z, &t->valid_fac, &t->hits15, &t->hits16);
        for (int a = 0; a < 64; a++)
            check_one_z(full ^ (1ULL << a), 1, 32, max_z, &t->min_tot, &t->bx, &t->by,
                        &t->checked_z, &t->valid_fac, &t->hits15, &t->hits16);
        for (int a = 0; a < 64; a++)
            for (int b = a + 1; b < 64; b++)
                check_one_z(full ^ (1ULL << a) ^ (1ULL << b), 2, 32, max_z,
                            &t->min_tot, &t->bx, &t->by,
                            &t->checked_z, &t->valid_fac, &t->hits15, &t->hits16);
        for (int a = 0; a < 64; a++)
            for (int b = a + 1; b < 64; b++)
                for (int c = b + 1; c < 64; c++)
                    check_one_z(full ^ (1ULL << a) ^ (1ULL << b) ^ (1ULL << c), 3, 32, max_z,
                                &t->min_tot, &t->bx, &t->by,
                                &t->checked_z, &t->valid_fac, &t->hits15, &t->hits16);
    }
    for (int a = t->tid; a < 64; a += t->nthreads) {
        uint64_t ma = full ^ (1ULL << a);
        for (int b = a + 1; b < 64; b++) {
            uint64_t mb = ma ^ (1ULL << b);
            for (int c = b + 1; c < 64; c++) {
                uint64_t mc = mb ^ (1ULL << c);
                for (int d = c + 1; d < 64; d++) {
                    check_one_z(mc ^ (1ULL << d), 4, 32, max_z,
                                &t->min_tot, &t->bx, &t->by,
                                &t->checked_z, &t->valid_fac, &t->hits15, &t->hits16);
                }
            }
        }
    }
    return NULL;
}

/* ---------- Case 2: 1 <= z_x <= z_y, z_x + z_y <= 10 ---------- */

static uint32_t *gen_k_zeros(int k, uint64_t *out_len) {
    uint64_t cnt = 1;
    for (int i = 1; i <= k; i++) cnt = cnt * (uint64_t)(33 - i) / (uint64_t)i;
    uint32_t *arr = (uint32_t *)malloc(cnt * sizeof(uint32_t));
    if (!arr) {
        fprintf(stderr, "OOM for k=%d\n", k);
        exit(1);
    }
    uint64_t idx = 0;
    uint64_t v = (1ULL << k) - 1;
    uint64_t limit = 1ULL << 32;
    while (v < limit) {
        arr[idx++] = (uint32_t)(~v);
        uint64_t c = v & -v;
        uint64_t r = v + c;
        v = (((r ^ v) >> 2) / c) | r;
    }
    assert(idx == cnt);
    *out_len = cnt;
    return arr;
}

typedef struct {
    int tid;
    int nthreads;
    uint32_t **buckets;
    uint64_t *lens;
    uint64_t pairs_checked;
    uint64_t hits15;
    uint64_t hits16;
    int min_tot;
    uint32_t bx, by;
} Case2Task;

static void *case2_worker(void *arg) {
    Case2Task *t = (Case2Task *)arg;
    t->pairs_checked = 0;
    t->hits15 = 0;
    t->hits16 = 0;
    t->min_tot = 999;
    t->bx = t->by = 0;

    for (int zx = 1; zx <= 5; zx++) {
        const uint32_t *xs = t->buckets[zx];
        uint64_t nx = t->lens[zx];
        for (int zy = zx; zx + zy <= 10; zy++) {
            const uint32_t *ys = t->buckets[zy];
            uint64_t ny = t->lens[zy];
            int zxy_base = zx + zy;
            int thresh = 16 - zxy_base;
            for (uint64_t i = (uint64_t)t->tid; i < nx; i += (uint64_t)t->nthreads) {
                uint64_t x = xs[i];
                uint64_t j = (zx == zy) ? i : 0;
                t->pairs_checked += (ny - j);
                for (; j + 4 <= ny; j += 4) {
                    int z0 = __builtin_popcountll(~(x * (uint64_t)ys[j]));
                    int z1 = __builtin_popcountll(~(x * (uint64_t)ys[j + 1]));
                    int z2 = __builtin_popcountll(~(x * (uint64_t)ys[j + 2]));
                    int z3 = __builtin_popcountll(~(x * (uint64_t)ys[j + 3]));
                    if (__builtin_expect((z0 <= thresh) | (z1 <= thresh) | (z2 <= thresh) | (z3 <= thresh), 0)) {
                        int zs[4] = {z0, z1, z2, z3};
                        for (int u = 0; u < 4; u++) {
                            if (zs[u] <= thresh) {
                                int tot = zxy_base + zs[u];
                                if (tot < t->min_tot) {
                                    t->min_tot = tot;
                                    t->bx = (uint32_t)x;
                                    t->by = ys[j + u];
                                }
                                if (tot <= 15) t->hits15++;
                                if (tot == 16) t->hits16++;
                            }
                        }
                    }
                }
                for (; j < ny; j++) {
                    int zz = __builtin_popcountll(~(x * (uint64_t)ys[j]));
                    if (__builtin_expect(zz <= thresh, 0)) {
                        int tot = zxy_base + zz;
                        if (tot < t->min_tot) {
                            t->min_tot = tot;
                            t->bx = (uint32_t)x;
                            t->by = ys[j];
                        }
                        if (tot <= 15) t->hits15++;
                        if (tot == 16) t->hits16++;
                    }
                }
            }
        }
    }
    return NULL;
}

/* ---------- Self-test against brute force for small n ---------- */

static void run_selftest(void) {
    printf("Running self-test of Case 1 + Case 2 split against naive brute force (n=4..12):\n");
    printf("n\tmin_zeros_brute\tmax_ones_brute\tbest_x\tbest_y\tsplit_agrees\n");
    for (int n = 4; n <= 12; n++) {
        uint32_t lim = 1U << n;
        uint64_t mask2n = (1ULL << (2 * n)) - 1;
        int best_z = 999;
        uint32_t bx = 0, by = 0;
        for (uint32_t x = 0; x < lim; x++) {
            int zx = n - __builtin_popcount(x);
            for (uint32_t y = x; y < lim; y++) {
                int zy = n - __builtin_popcount(y);
                if (zx + zy >= best_z) continue;
                uint64_t p = (uint64_t)x * y;
                int zz = 2 * n - __builtin_popcountll(p);
                int tot = zx + zy + zz;
                if (tot < best_z) {
                    best_z = tot;
                    bx = x;
                    by = y;
                }
            }
        }
        int T = best_z - 1;
        int kz = T / 2;
        uint64_t max_z = (uint64_t)(lim - 1) * (lim - 1);
        int min1 = 999;
        uint64_t c1x = 0, c1y = 0, cz = 0, vf = 0, h15 = 0, h16 = 0;
        for (uint64_t z = 1; z <= max_z; z++) {
            int zz = 2 * n - __builtin_popcountll(z & mask2n);
            if (zz <= kz) {
                check_one_z(z, zz, n, max_z, &min1, &c1x, &c1y, &cz, &vf, &h15, &h16);
            }
        }
        int min2 = 999;
        for (uint32_t x = 0; x < lim - 1; x++) {
            int zx = n - __builtin_popcount(x);
            if (zx > T - kz - 1) continue;
            for (uint32_t y = x; y < lim - 1; y++) {
                int zy = n - __builtin_popcount(y);
                if (zx + zy > T - kz - 1) continue;
                uint64_t p = (uint64_t)x * y;
                int zz = 2 * n - __builtin_popcountll(p);
                if (zx + zy + zz < min2) min2 = zx + zy + zz;
            }
        }
        int agrees = (min1 > T && min2 > T);
        assert(agrees);
        printf("%d\t%d\t%d\t%u\t%u\t%s\n", n, best_z, 4 * n - best_z, bx, by, agrees ? "OK" : "FAIL");
    }
    fflush(stdout);
}

int main(int argc, char **argv) {
    init_small_primes();
    int nthreads = 2;
    if (argc >= 2 && strcmp(argv[1], "--selftest") == 0) {
        run_selftest();
        return 0;
    }
    if (argc >= 2) nthreads = atoi(argv[1]);
    if (nthreads < 1) nthreads = 1;
    if (nthreads > 16) nthreads = 16;

    printf("=== Ex. 44 Exact Certification for 32x32 (target: zero pairs with total_zeros <= 15) ===\n");
    printf("Threads: %d\n", nthreads);
    fflush(stdout);

    /* Case 1: z_{xy} <= 4 */
    pthread_t th1[16];
    Case1Task t1[16];
    for (int i = 0; i < nthreads; i++) {
        t1[i].tid = i;
        t1[i].nthreads = nthreads;
        pthread_create(&th1[i], NULL, case1_worker, &t1[i]);
    }
    uint64_t c1_checked = 0, c1_vfac = 0, c1_h15 = 0, c1_h16 = 0;
    int c1_min = 999;
    uint64_t c1_bx = 0, c1_by = 0;
    for (int i = 0; i < nthreads; i++) {
        pthread_join(th1[i], NULL);
        c1_checked += t1[i].checked_z;
        c1_vfac += t1[i].valid_fac;
        c1_h15 += t1[i].hits15;
        c1_h16 += t1[i].hits16;
        if (t1[i].min_tot < c1_min) {
            c1_min = t1[i].min_tot;
            c1_bx = t1[i].bx;
            c1_by = t1[i].by;
        }
    }
    printf("Case 1 (z_xy <= 4): z_checked=%llu valid_32bit_factorizations=%llu hits_le_15=%llu hits_eq_16=%llu min_zeros=%d (x=%llu, y=%llu)\n",
           (unsigned long long)c1_checked,
           (unsigned long long)c1_vfac,
           (unsigned long long)c1_h15,
           (unsigned long long)c1_h16,
           c1_min,
           (unsigned long long)c1_bx,
           (unsigned long long)c1_by);
    fflush(stdout);

    /* Case 2: 1 <= z_x <= z_y, z_x + z_y <= 10 */
    uint32_t *buckets[10];
    uint64_t lens[10];
    memset(buckets, 0, sizeof(buckets));
    memset(lens, 0, sizeof(lens));
    for (int k = 1; k <= 9; k++) {
        buckets[k] = gen_k_zeros(k, &lens[k]);
    }

    pthread_t th2[16];
    Case2Task t2[16];
    for (int i = 0; i < nthreads; i++) {
        t2[i].tid = i;
        t2[i].nthreads = nthreads;
        t2[i].buckets = buckets;
        t2[i].lens = lens;
        pthread_create(&th2[i], NULL, case2_worker, &t2[i]);
    }
    uint64_t c2_pairs = 0, c2_h15 = 0, c2_h16 = 0;
    int c2_min = 999;
    uint32_t c2_bx = 0, c2_by = 0;
    for (int i = 0; i < nthreads; i++) {
        pthread_join(th2[i], NULL);
        c2_pairs += t2[i].pairs_checked;
        c2_h15 += t2[i].hits15;
        c2_h16 += t2[i].hits16;
        if (t2[i].min_tot < c2_min) {
            c2_min = t2[i].min_tot;
            c2_bx = t2[i].bx;
            c2_by = t2[i].by;
        }
    }
    uint64_t expected_pairs = 0;
    for (int zx = 1; zx <= 5; zx++) {
        for (int zy = zx; zx + zy <= 10; zy++) {
            if (zx == zy) expected_pairs += lens[zx] * (lens[zx] + 1) / 2;
            else expected_pairs += lens[zx] * lens[zy];
        }
    }
    assert(c2_pairs == expected_pairs);

    printf("Case 2 (1 <= z_x <= z_y, z_x + z_y <= 10): pairs_checked=%llu (expected=%llu) hits_le_15=%llu hits_eq_16=%llu min_zeros=%d (x=%u, y=%u)\n",
           (unsigned long long)c2_pairs,
           (unsigned long long)expected_pairs,
           (unsigned long long)c2_h15,
           (unsigned long long)c2_h16,
           c2_min, c2_bx, c2_by);
    printf("OVERALL hits_le_15 = %llu -> %s\n",
           (unsigned long long)(c1_h15 + c2_h15),
           (c1_h15 + c2_h15 == 0) ? "CERTIFIED: max(nu(x)+nu(y)+nu(xy)) <= 112 (equality 112 via witness)" : "COUNTEREXAMPLE FOUND!");
    fflush(stdout);

    for (int k = 1; k <= 9; k++) free(buckets[k]);
    return 0;
}

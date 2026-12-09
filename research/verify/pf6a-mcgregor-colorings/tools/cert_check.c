/*
 * Standalone, zero-dependency LRAT UNSAT proof verifier.
 * Independently checks text LRAT proofs against a raw DIMACS CNF file
 * without using any SAT solver code.
 *
 * Supports:
 *   - Clause deletions:  <step_id> d <cid1> <cid2> ... 0
 *   - RUP clause additions: <cid> <lit1> ... 0 <hint1> ... 0
 *   - RAT clause additions (with full soundness check over all active clauses
 *     containing -pivot): <cid> <pivot> ... 0 <rup_hints> -<rid1> <hints> ... 0
 *
 * Exits 0 if and only if the empty clause is soundly derived from the input CNF.
 */
#include <ctype.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int *lits;
    int len;
    int active;
} Clause;

static Clause *clauses = NULL;
static size_t clauses_cap = 0;
static size_t max_cid = 0;

static void ensure_cid(size_t cid) {
    if (cid >= clauses_cap) {
        size_t ncap = clauses_cap ? clauses_cap : 4096;
        while (ncap <= cid) ncap *= 2;
        Clause *nc = (Clause *)calloc(ncap, sizeof(Clause));
        if (!nc) { fprintf(stderr, "OOM clauses\n"); exit(2); }
        if (clauses) {
            memcpy(nc, clauses, clauses_cap * sizeof(Clause));
            free(clauses);
        }
        clauses = nc;
        clauses_cap = ncap;
    }
    if (cid > max_cid) max_cid = cid;
}

static void add_clause_db(size_t cid, const int *lits, int len) {
    ensure_cid(cid);
    if (clauses[cid].active) {
        fprintf(stderr, "FAIL: duplicate active clause id %zu\n", cid);
        exit(1);
    }
    clauses[cid].lits = len ? (int *)malloc((size_t)len * sizeof(int)) : NULL;
    if (len && !clauses[cid].lits) { fprintf(stderr, "OOM lits\n"); exit(2); }
    if (len) memcpy(clauses[cid].lits, lits, (size_t)len * sizeof(int));
    clauses[cid].len = len;
    clauses[cid].active = 1;
}

static void del_clause_db(size_t cid) {
    if (cid < clauses_cap && clauses[cid].active) {
        free(clauses[cid].lits);
        clauses[cid].lits = NULL;
        clauses[cid].len = 0;
        clauses[cid].active = 0;
    }
}

/* Simple dynamic int buffer */
typedef struct {
    int *data;
    int len;
    int cap;
} IntVec;

static void iv_push(IntVec *v, int x) {
    if (v->len == v->cap) {
        v->cap = v->cap ? v->cap * 2 : 64;
        v->data = (int *)realloc(v->data, (size_t)v->cap * sizeof(int));
        if (!v->data) { fprintf(stderr, "OOM iv\n"); exit(2); }
    }
    v->data[v->len++] = x;
}

static int max_var = 0;
static signed char *assign_val = NULL; /* 0 = unassigned, 1 = true, -1 = false */
static int *trail = NULL;
static int trail_len = 0;
static int trail_cap = 0;

static void ensure_var(int v) {
    if (v > max_var) {
        int ncap = max_var ? max_var : 1024;
        while (ncap <= v) ncap *= 2;
        signed char *na = (signed char *)calloc((size_t)ncap + 1, sizeof(signed char));
        int *nt = (int *)malloc(((size_t)ncap + 1) * sizeof(int));
        if (!na || !nt) { fprintf(stderr, "OOM var\n"); exit(2); }
        if (assign_val) {
            memcpy(na, assign_val, ((size_t)max_var + 1) * sizeof(signed char));
            free(assign_val);
        }
        if (trail) {
            memcpy(nt, trail, (size_t)trail_len * sizeof(int));
            free(trail);
        }
        assign_val = na;
        trail = nt;
        trail_cap = ncap;
        max_var = ncap;
    }
}

static inline int lit_val(int lit) {
    int v = lit > 0 ? lit : -lit;
    if (v > max_var) return 0;
    return lit > 0 ? assign_val[v] : -assign_val[v];
}

static inline void set_lit_true(int lit) {
    int v = lit > 0 ? lit : -lit;
    ensure_var(v);
    signed char s = lit > 0 ? 1 : -1;
    if (assign_val[v] == 0) {
        assign_val[v] = s;
        trail[trail_len++] = v;
    }
}

static void backtrack(int level) {
    while (trail_len > level) {
        int v = trail[--trail_len];
        assign_val[v] = 0;
    }
}

static void parse_cnf(const char *path, size_t *out_nclauses) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); exit(2); }
    int c;
    size_t cid = 0;
    IntVec lits = {0};
    while ((c = fgetc(f)) != EOF) {
        if (isspace(c)) continue;
        if (c == 'c' || c == 'p') {
            while ((c = fgetc(f)) != EOF && c != '\n') {}
            continue;
        }
        ungetc(c, f);
        int lit;
        if (fscanf(f, "%d", &lit) != 1) {
            fprintf(stderr, "FAIL: malformed CNF\n");
            exit(1);
        }
        if (lit == 0) {
            cid++;
            add_clause_db(cid, lits.data, lits.len);
            lits.len = 0;
        } else {
            int v = lit > 0 ? lit : -lit;
            ensure_var(v);
            iv_push(&lits, lit);
        }
    }
    if (lits.len > 0) {
        fprintf(stderr, "FAIL: unterminated clause in CNF\n");
        exit(1);
    }
    free(lits.data);
    fclose(f);
    *out_nclauses = cid;
}

/* Run unit propagation hints[start..end). Returns 1 if conflict reached, 0 otherwise. */
static int run_hints(const int *hints, int start, int end) {
    for (int i = start; i < end; i++) {
        int hid = hints[i];
        if (hid <= 0 || (size_t)hid > max_cid || !clauses[hid].active) {
            fprintf(stderr, "FAIL: invalid or inactive hint clause id %d\n", hid);
            return 0;
        }
        Clause *cl = &clauses[hid];
        int unit_lit = 0;
        int unassigned = 0;
        int satisfied = 0;
        for (int j = 0; j < cl->len; j++) {
            int lv = lit_val(cl->lits[j]);
            if (lv == 1) { satisfied = 1; break; }
            if (lv == 0) { unit_lit = cl->lits[j]; unassigned++; if (unassigned > 1) break; }
        }
        if (satisfied) {
            fprintf(stderr, "FAIL: hint clause %d already satisfied\n", hid);
            return 0;
        }
        if (unassigned == 0) {
            return 1; /* Conflict derived! */
        }
        if (unassigned == 1) {
            set_lit_true(unit_lit);
        } else {
            fprintf(stderr, "FAIL: hint clause %d is not unit (%d unassigned)\n", hid, unassigned);
            return 0;
        }
    }
    return 0;
}

/* Fast token reader for LRAT */
static int read_token(FILE *f, char *buf, size_t bsz) {
    int c;
    while ((c = fgetc(f)) != EOF) {
        if (isspace(c)) continue;
        if (c == 'c') {
            while ((c = fgetc(f)) != EOF && c != '\n') {}
            continue;
        }
        size_t i = 0;
        while (c != EOF && !isspace(c)) {
            if (i + 1 < bsz) buf[i++] = (char)c;
            c = fgetc(f);
        }
        buf[i] = '\0';
        return 1;
    }
    return 0;
}

int main(int argc, char **argv) {
    if (argc != 3) {
        fprintf(stderr, "Usage: %s <input.cnf> <proof.lrat>\n", argv[0]);
        return 2;
    }
    size_t orig_clauses = 0;
    parse_cnf(argv[1], &orig_clauses);

    FILE *pf = fopen(argv[2], "r");
    if (!pf) { perror(argv[2]); return 2; }

    char tok[64];
    IntVec lits = {0};
    IntVec hints = {0};
    unsigned char *rat_seen = NULL;
    size_t rat_seen_cap = 0;

    size_t steps_add = 0, steps_del = 0, steps_rat = 0;
    int derived_empty = 0;

    while (read_token(pf, tok, sizeof(tok))) {
        long long id_ll = strtoll(tok, NULL, 10);
        if (id_ll <= 0) {
            fprintf(stderr, "FAIL: invalid step id '%s'\n", tok);
            return 1;
        }
        size_t cid = (size_t)id_ll;

        if (!read_token(pf, tok, sizeof(tok))) {
            fprintf(stderr, "FAIL: truncated step %zu\n", cid);
            return 1;
        }

        if (strcmp(tok, "d") == 0) {
            /* Deletion line */
            while (read_token(pf, tok, sizeof(tok))) {
                long long did = strtoll(tok, NULL, 10);
                if (did == 0) break;
                if (did < 0) {
                    fprintf(stderr, "FAIL: negative delete id %lld\n", did);
                    return 1;
                }
                del_clause_db((size_t)did);
            }
            steps_del++;
            continue;
        }

        /* Addition line: tok is first literal or "0" */
        lits.len = 0;
        hints.len = 0;
        int lit = (int)strtol(tok, NULL, 10);
        while (lit != 0) {
            iv_push(&lits, lit);
            ensure_var(lit > 0 ? lit : -lit);
            if (!read_token(pf, tok, sizeof(tok))) {
                fprintf(stderr, "FAIL: truncated clause in step %zu\n", cid);
                return 1;
            }
            lit = (int)strtol(tok, NULL, 10);
        }
        /* Read hints until 0 */
        while (read_token(pf, tok, sizeof(tok))) {
            int h = (int)strtol(tok, NULL, 10);
            if (h == 0) break;
            iv_push(&hints, h);
        }

        /* Check if clause is RUP or RAT */
        backtrack(0);
        int taut = 0;
        for (int i = 0; i < lits.len; i++) {
            int lv = lit_val(lits.data[i]);
            if (lv == -1) {
                /* Already assigned false -> duplicate literal, ignore */
            } else if (lv == 1) {
                /* Complementary literal -> tautology */
                taut = 1;
                break;
            } else {
                set_lit_true(-lits.data[i]);
            }
        }

        if (!taut) {
            /* Find first negative hint */
            int first_neg = hints.len;
            for (int i = 0; i < hints.len; i++) {
                if (hints.data[i] < 0) { first_neg = i; break; }
            }

            if (first_neg == hints.len) {
                /* Pure RUP check */
                if (!run_hints(hints.data, 0, hints.len)) {
                    fprintf(stderr, "FAIL: RUP check failed at clause %zu\n", cid);
                    return 1;
                }
            } else {
                /* RAT check */
                steps_rat++;
                if (lits.len == 0) {
                    fprintf(stderr, "FAIL: empty clause cannot use RAT at %zu\n", cid);
                    return 1;
                }
                int pivot = lits.data[0];
                /* First propagate leading positive hints (if any) */
                int conflict_rup = 0;
                for (int i = 0; i < first_neg; i++) {
                    int hid = hints.data[i];
                    if (hid <= 0 || (size_t)hid > max_cid || !clauses[hid].active) {
                        fprintf(stderr, "FAIL: invalid RAT prefix hint %d at %zu\n", hid, cid);
                        return 1;
                    }
                    Clause *cl = &clauses[hid];
                    int unit_lit = 0, unass = 0, sat = 0;
                    for (int j = 0; j < cl->len; j++) {
                        int lv = lit_val(cl->lits[j]);
                        if (lv == 1) { sat = 1; break; }
                        if (lv == 0) { unit_lit = cl->lits[j]; unass++; if (unass > 1) break; }
                    }
                    if (sat || unass > 1) {
                        fprintf(stderr, "FAIL: bad RAT prefix hint %d at %zu\n", hid, cid);
                        return 1;
                    }
                    if (unass == 0) { conflict_rup = 1; break; }
                    set_lit_true(unit_lit);
                }

                if (!conflict_rup) {
                    int base_level = trail_len;
                    if (max_cid + 1 > rat_seen_cap) {
                        rat_seen_cap = (max_cid + 1) * 2;
                        rat_seen = (unsigned char *)realloc(rat_seen, rat_seen_cap);
                        if (!rat_seen) { fprintf(stderr, "OOM rat_seen\n"); return 2; }
                    }
                    memset(rat_seen, 0, max_cid + 1);

                    int pos = first_neg;
                    while (pos < hints.len) {
                        int rid = -hints.data[pos++];
                        int next_neg = pos;
                        while (next_neg < hints.len && hints.data[next_neg] > 0) next_neg++;
                        if (rid <= 0 || (size_t)rid > max_cid || !clauses[rid].active) {
                            fprintf(stderr, "FAIL: invalid RAT clause id %d at %zu\n", rid, cid);
                            return 1;
                        }
                        rat_seen[rid] = 1;
                        Clause *rcl = &clauses[rid];
                        int has_neg_pivot = 0;
                        int res_taut = 0;
                        for (int j = 0; j < rcl->len; j++) {
                            int rl = rcl->lits[j];
                            if (rl == -pivot) { has_neg_pivot = 1; continue; }
                            int lv = lit_val(rl);
                            if (lv == 1) { res_taut = 1; break; }
                            if (lv == 0) set_lit_true(-rl);
                        }
                        if (!has_neg_pivot) {
                            fprintf(stderr, "FAIL: RAT target %d lacks -pivot %d at %zu\n", rid, -pivot, cid);
                            return 1;
                        }
                        if (!res_taut) {
                            if (!run_hints(hints.data, pos, next_neg)) {
                                fprintf(stderr, "FAIL: RAT subproof failed for target %d at %zu\n", rid, cid);
                                return 1;
                            }
                        }
                        backtrack(base_level);
                        pos = next_neg;
                    }

                    /* Soundness: verify every active clause containing -pivot was checked or blocked */
                    for (size_t k = 1; k <= max_cid; k++) {
                        if (!clauses[k].active || rat_seen[k]) continue;
                        Clause *rcl = &clauses[k];
                        int has_np = 0, blocked = 0;
                        for (int j = 0; j < rcl->len; j++) {
                            if (rcl->lits[j] == -pivot) has_np = 1;
                            else if (lit_val(rcl->lits[j]) == 1) blocked = 1;
                        }
                        if (has_np && !blocked) {
                            fprintf(stderr, "FAIL: RAT at %zu missed active clause %zu containing %d\n", cid, k, -pivot);
                            return 1;
                        }
                    }
                }
            }
        }

        backtrack(0);
        add_clause_db(cid, lits.data, lits.len);
        steps_add++;
        if (lits.len == 0) {
            derived_empty = 1;
            break;
        }
    }

    fclose(pf);
    free(lits.data);
    free(hints.data);
    free(rat_seen);

    if (!derived_empty) {
        fprintf(stderr, "FAIL: proof ended without deriving empty clause\n");
        return 1;
    }
    printf("VERIFIED UNSAT (orig=%zu add=%zu del=%zu rat=%zu)\n",
           orig_clauses, steps_add, steps_del, steps_rat);
    return 0;
}

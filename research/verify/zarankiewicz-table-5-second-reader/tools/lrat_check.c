/* Clean-room standalone ASCII LRAT proof checker (RUP + RAT).
 *
 * Usage: lrat_check <formula.cnf> <proof.lrat>
 * Exits 0 iff the LRAT proof validly derives the empty clause from formula.cnf.
 * Zero external dependencies; checks every hint strictly against active clauses.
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
static int64_t clauses_cap = 0;
static int64_t max_cid = 0;
static int max_var = 0;

/* Value table indexed by literal: var v in [1..max_var] -> val[v] in {-1, 0, +1}
 * where +1 means +v is TRUE, -1 means +v is FALSE. */
static signed char *val = NULL;
static int val_cap = 0;
static int *trail = NULL;
static int trail_cap = 0;
static int trail_len = 0;

static void ensure_var(int v) {
    if (v <= val_cap) return;
    int ncap = val_cap ? val_cap : 1024;
    while (ncap < v) ncap *= 2;
    val = (signed char *)realloc(val, (size_t)(ncap + 1));
    memset(val + val_cap + 1, 0, (size_t)(ncap - val_cap));
    trail = (int *)realloc(trail, (size_t)(ncap + 1) * sizeof(int));
    val_cap = ncap;
    trail_cap = ncap;
}

static void ensure_cid(int64_t cid) {
    if (cid < clauses_cap) return;
    int64_t ncap = clauses_cap ? clauses_cap : 4096;
    while (ncap <= cid) ncap *= 2;
    clauses = (Clause *)realloc(clauses, (size_t)ncap * sizeof(Clause));
    memset(clauses + clauses_cap, 0, (size_t)(ncap - clauses_cap) * sizeof(Clause));
    clauses_cap = ncap;
}

static inline int lit_val(int lit) {
    int v = lit > 0 ? lit : -lit;
    if (v > val_cap) return 0;
    return lit > 0 ? (int)val[v] : -(int)val[v];
}

static inline void assign_true(int lit) {
    int v = lit > 0 ? lit : -lit;
    ensure_var(v);
    if (v > max_var) max_var = v;
    val[v] = (lit > 0) ? 1 : -1;
    trail[trail_len++] = v;
}

static inline void undo_to(int saved) {
    while (trail_len > saved) {
        int v = trail[--trail_len];
        val[v] = 0;
    }
}

static void add_clause(int64_t cid, const int *lits, int len) {
    ensure_cid(cid);
    if (clauses[cid].active) {
        fprintf(stderr, "ERROR: duplicate active clause id %lld\n", (long long)cid);
        exit(2);
    }
    clauses[cid].lits = NULL;
    if (len > 0) {
        clauses[cid].lits = (int *)malloc((size_t)len * sizeof(int));
        memcpy(clauses[cid].lits, lits, (size_t)len * sizeof(int));
    }
    clauses[cid].len = len;
    clauses[cid].active = 1;
    if (cid > max_cid) max_cid = cid;
    for (int i = 0; i < len; i++) {
        int v = lits[i] > 0 ? lits[i] : -lits[i];
        ensure_var(v);
        if (v > max_var) max_var = v;
    }
}

static void delete_clause(int64_t cid) {
    if (cid <= 0 || cid >= clauses_cap || !clauses[cid].active) {
        return; /* CaDiCaL may delete already-deleted clauses? Strictly warn/ignore if inactive */
    }
    free(clauses[cid].lits);
    clauses[cid].lits = NULL;
    clauses[cid].len = 0;
    clauses[cid].active = 0;
}

/* Verify RUP conflict from current partial assignment using hints[0..nhints-1]. */
static int verify_rup(const int64_t *hints, int nhints) {
    for (int i = 0; i < nhints; i++) {
        int64_t hid = hints[i];
        if (hid <= 0 || hid >= clauses_cap || !clauses[hid].active) {
            fprintf(stderr, "ERROR: hint clause %lld not active\n", (long long)hid);
            return 0;
        }
        Clause *cl = &clauses[hid];
        int unassigned = 0;
        int unit_lit = 0;
        int satisfied = 0;
        for (int j = 0; j < cl->len; j++) {
            int lv = lit_val(cl->lits[j]);
            if (lv > 0) {
                satisfied = 1;
                break;
            } else if (lv == 0) {
                unassigned++;
                unit_lit = cl->lits[j];
                if (unassigned > 1) break;
            }
        }
        if (satisfied) {
            fprintf(stderr, "ERROR: hint clause %lld is already satisfied\n", (long long)hid);
            return 0;
        }
        if (unassigned == 0) {
            return 1; /* Conflict derived! */
        }
        if (unassigned == 1) {
            assign_true(unit_lit);
        } else {
            fprintf(stderr, "ERROR: hint clause %lld is not unit (%d unassigned)\n",
                    (long long)hid, unassigned);
            return 0;
        }
    }
    fprintf(stderr, "ERROR: hints ended without deriving conflict\n");
    return 0;
}

static int parse_cnf(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) {
        fprintf(stderr, "ERROR: cannot open CNF %s\n", path);
        return 0;
    }
    int nvars = 0, nclauses = 0;
    int got_header = 0;
    int *buf = (int *)malloc(1024 * sizeof(int));
    int bcap = 1024, blen = 0;
    int64_t cid = 0;

    int ch;
    while ((ch = fgetc(f)) != EOF) {
        if (isspace(ch)) continue;
        if (ch == 'c') {
            while ((ch = fgetc(f)) != EOF && ch != '\n') {}
            continue;
        }
        if (ch == 'p') {
            char fmt[32];
            if (fscanf(f, "%31s %d %d", fmt, &nvars, &nclauses) != 3 || strcmp(fmt, "cnf") != 0) {
                fprintf(stderr, "ERROR: malformed DIMACS header\n");
                fclose(f);
                free(buf);
                return 0;
            }
            ensure_var(nvars);
            max_var = nvars;
            ensure_cid(nclauses + 16);
            got_header = 1;
            continue;
        }
        ungetc(ch, f);
        int lit;
        if (fscanf(f, "%d", &lit) != 1) {
            fprintf(stderr, "ERROR: malformed literal in CNF\n");
            fclose(f);
            free(buf);
            return 0;
        }
        if (lit == 0) {
            cid++;
            add_clause(cid, buf, blen);
            blen = 0;
        } else {
            if (blen == bcap) {
                bcap *= 2;
                buf = (int *)realloc(buf, (size_t)bcap * sizeof(int));
            }
            buf[blen++] = lit;
        }
    }
    fclose(f);
    free(buf);
    if (!got_header) {
        fprintf(stderr, "ERROR: missing DIMACS header\n");
        return 0;
    }
    if (cid != nclauses) {
        fprintf(stderr, "ERROR: CNF clause count mismatch (%lld != %d)\n",
                (long long)cid, nclauses);
        return 0;
    }
    return 1;
}

static int check_lrat(const char *path, int64_t *out_steps, int64_t *out_rat_steps) {
    FILE *f = fopen(path, "r");
    if (!f) {
        fprintf(stderr, "ERROR: cannot open LRAT %s\n", path);
        return 0;
    }

    int *lits = (int *)malloc(1024 * sizeof(int));
    int lcap = 1024;
    int64_t *hints = (int64_t *)malloc(1024 * sizeof(int64_t));
    int hcap = 1024;
    unsigned char *rat_seen = NULL;
    int64_t rat_seen_cap = 0;

    int empty_derived = 0;
    int64_t steps = 0, rat_steps = 0;

    char tok[64];
    while (fscanf(f, "%63s", tok) == 1) {
        if (tok[0] == 'c') {
            int ch;
            while ((ch = fgetc(f)) != EOF && ch != '\n') {}
            continue;
        }
        int64_t cid = strtoll(tok, NULL, 10);
        if (fscanf(f, "%63s", tok) != 1) {
            fprintf(stderr, "ERROR: unexpected EOF after id %lld\n", (long long)cid);
            fclose(f);
            return 0;
        }
        if (strcmp(tok, "d") == 0) {
            int64_t did;
            while (fscanf(f, "%lld", (long long *)&did) == 1 && did != 0) {
                delete_clause(did);
            }
            continue;
        }

        /* Clause addition: first literal (or 0 for empty clause) is in tok */
        int llen = 0;
        int lit = (int)strtol(tok, NULL, 10);
        while (lit != 0) {
            if (llen == lcap) {
                lcap *= 2;
                lits = (int *)realloc(lits, (size_t)lcap * sizeof(int));
            }
            lits[llen++] = lit;
            if (fscanf(f, "%d", &lit) != 1) {
                fprintf(stderr, "ERROR: EOF reading clause %lld\n", (long long)cid);
                fclose(f);
                return 0;
            }
        }

        /* Read hints until 0 */
        int hlen = 0;
        int has_neg = 0;
        int64_t h;
        while (fscanf(f, "%lld", (long long *)&h) == 1 && h != 0) {
            if (h < 0) has_neg = 1;
            if (hlen == hcap) {
                hcap *= 2;
                hints = (int64_t *)realloc(hints, (size_t)hcap * sizeof(int64_t));
            }
            hints[hlen++] = h;
        }

        steps++;
        int saved0 = trail_len;
        int taut = 0;
        for (int i = 0; i < llen; i++) {
            int lv = lit_val(lits[i]);
            if (lv > 0) {
                taut = 1;
                break;
            }
            if (lv == 0) assign_true(-lits[i]);
        }

        int ok = 0;
        if (taut) {
            ok = 1;
        } else if (!has_neg) {
            ok = verify_rup(hints, hlen);
        } else {
            rat_steps++;
            if (llen == 0) {
                fprintf(stderr, "ERROR: RAT step on empty clause %lld\n", (long long)cid);
                undo_to(saved0);
                fclose(f);
                return 0;
            }
            int pivot = lits[0];
            /* First split initial positive hints (RUP prefix) before first negative hint */
            int pos = 0;
            while (pos < hlen && hints[pos] > 0) pos++;
            int rup_conflict = 0;
            if (pos > 0) {
                /* Apply RUP prefix units; if conflict occurs directly, RAT succeeds */
                int ok_pref = 1;
                for (int i = 0; i < pos; i++) {
                    int64_t hid = hints[i];
                    if (hid <= 0 || hid >= clauses_cap || !clauses[hid].active) {
                        ok_pref = 0;
                        break;
                    }
                    Clause *cl = &clauses[hid];
                    int un = 0, ul = 0, sat = 0;
                    for (int j = 0; j < cl->len; j++) {
                        int lv = lit_val(cl->lits[j]);
                        if (lv > 0) { sat = 1; break; }
                        else if (lv == 0) { un++; ul = cl->lits[j]; if (un > 1) break; }
                    }
                    if (sat || un > 1) { ok_pref = 0; break; }
                    if (un == 0) { rup_conflict = 1; break; }
                    assign_true(ul);
                }
                if (!ok_pref) {
                    fprintf(stderr, "ERROR: invalid RAT prefix at clause %lld\n", (long long)cid);
                    undo_to(saved0);
                    fclose(f);
                    return 0;
                }
            }
            if (rup_conflict) {
                ok = 1;
            } else {
                if (max_cid + 1 > rat_seen_cap) {
                    rat_seen_cap = max_cid + 4096;
                    rat_seen = (unsigned char *)realloc(rat_seen, (size_t)rat_seen_cap);
                }
                memset(rat_seen, 0, (size_t)(max_cid + 1));

                ok = 1;
                while (pos < hlen) {
                    int64_t rcid = -hints[pos++];
                    if (rcid <= 0 || rcid > max_cid || !clauses[rcid].active) {
                        fprintf(stderr, "ERROR: RAT candidate clause %lld inactive at step %lld\n",
                                (long long)rcid, (long long)cid);
                        ok = 0;
                        break;
                    }
                    rat_seen[rcid] = 1;
                    int next_pos = pos;
                    while (next_pos < hlen && hints[next_pos] > 0) next_pos++;
                    int saved_rat = trail_len;
                    Clause *rcl = &clauses[rcid];
                    int res_taut = 0;
                    int has_neg_pivot = 0;
                    for (int j = 0; j < rcl->len; j++) {
                        int rl = rcl->lits[j];
                        if (rl == -pivot) {
                            has_neg_pivot = 1;
                            continue;
                        }
                        int lv = lit_val(rl);
                        if (lv > 0) {
                            res_taut = 1;
                            break;
                        }
                        if (lv == 0) assign_true(-rl);
                    }
                    if (!has_neg_pivot) {
                        fprintf(stderr, "ERROR: RAT clause %lld lacks -pivot %d at step %lld\n",
                                (long long)rcid, -pivot, (long long)cid);
                        undo_to(saved_rat);
                        ok = 0;
                        break;
                    }
                    if (!res_taut) {
                        if (!verify_rup(hints + pos, next_pos - pos)) {
                            fprintf(stderr, "ERROR: RAT resolvent %lld failed at step %lld\n",
                                    (long long)rcid, (long long)cid);
                            undo_to(saved_rat);
                            ok = 0;
                            break;
                        }
                    }
                    undo_to(saved_rat);
                    pos = next_pos;
                }
                /* Verify no active clause containing -pivot was omitted unless resolvent is tautological */
                if (ok) {
                    for (int64_t k = 1; k <= max_cid; k++) {
                        if (!clauses[k].active || rat_seen[k]) continue;
                        Clause *rcl = &clauses[k];
                        int has_np = 0, res_taut = 0;
                        for (int j = 0; j < rcl->len; j++) {
                            int rl = rcl->lits[j];
                            if (rl == -pivot) has_np = 1;
                            else if (lit_val(rl) > 0) res_taut = 1;
                        }
                        if (has_np && !res_taut) {
                            fprintf(stderr, "ERROR: active clause %lld with -pivot %d omitted from RAT step %lld\n",
                                    (long long)k, -pivot, (long long)cid);
                            ok = 0;
                            break;
                        }
                    }
                }
            }
        }

        undo_to(saved0);
        if (!ok) {
            fprintf(stderr, "FAILED at clause id %lld\n", (long long)cid);
            fclose(f);
            return 0;
        }
        add_clause(cid, lits, llen);
        if (llen == 0) {
            empty_derived = 1;
            break;
        }
    }

    fclose(f);
    free(lits);
    free(hints);
    free(rat_seen);
    *out_steps = steps;
    *out_rat_steps = rat_steps;
    if (!empty_derived) {
        fprintf(stderr, "ERROR: proof ended without deriving empty clause\n");
        return 0;
    }
    return 1;
}

int main(int argc, char **argv) {
    if (argc != 3) {
        fprintf(stderr, "Usage: %s <formula.cnf> <proof.lrat>\n", argv[0]);
        return 2;
    }
    if (!parse_cnf(argv[1])) return 1;
    int64_t steps = 0, rat_steps = 0;
    if (!check_lrat(argv[2], &steps, &rat_steps)) return 1;
    printf("VERIFIED steps=%lld rat_steps=%lld\n", (long long)steps, (long long)rat_steps);
    return 0;
}

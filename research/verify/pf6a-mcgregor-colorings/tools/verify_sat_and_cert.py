#!/usr/bin/env python3
"""
Auditable DIMACS CNF encoder + CaDiCaL LRAT proof generator + independent
LRAT proof verifier (cert_check) + solver-free witness verifier (mcgregor.py)
for TAOCP 7.2.2.2 McGregor graph exercises 17-19 and err4b.textxt:205.
"""
from __future__ import annotations
import json
import os
import subprocess
import sys
import tempfile
import time
from typing import Dict, List, Optional, Sequence, Tuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mcgregor import (
    Vertex,
    answer18_coloring,
    mcgregor_graph,
    verify_double_coloring,
    verify_independent_set,
    verify_proper_4_coloring,
)


class CNFBuilder:
    def __init__(self) -> None:
        self.nvars = 0
        self.clauses: List[List[int]] = []

    def new_var(self) -> int:
        self.nvars += 1
        return self.nvars

    def add_clause(self, lits: Sequence[int]) -> None:
        self.clauses.append(list(lits))

    def add_at_most_k(self, lits: Sequence[int], k: int) -> None:
        """
        Sinz sequential counter encoding for sum(lits) <= k (TAOCP 7.2.2.2 (18)-(19)).
        Exact and auditable:
          s[i][j] (0 <= i < m-1, 0 <= j < k) means sum_{t<=i} lits[t] >= j+1.
        """
        m = len(lits)
        if k < 0:
            self.add_clause([])
            return
        if k >= m:
            return
        if k == 0:
            for x in lits:
                self.add_clause([-x])
            return
        s = [[self.new_var() for _ in range(k)] for _ in range(m - 1)]
        # i = 0
        self.add_clause([-lits[0], s[0][0]])
        for j in range(1, k):
            self.add_clause([-s[0][j]])
        # 1 <= i < m - 1
        for i in range(1, m - 1):
            self.add_clause([-lits[i], s[i][0]])
            self.add_clause([-s[i - 1][0], s[i][0]])
            for j in range(1, k):
                self.add_clause([-lits[i], -s[i - 1][j - 1], s[i][j]])
                self.add_clause([-s[i - 1][j], s[i][j]])
            self.add_clause([-lits[i], -s[i - 1][k - 1]])
        # i = m - 1
        self.add_clause([-lits[m - 1], -s[m - 2][k - 1]])

    def add_at_least_k(self, lits: Sequence[int], k: int) -> None:
        """sum(lits) >= k  <=>  sum(~lits) <= len(lits) - k."""
        self.add_at_most_k([-x for x in lits], len(lits) - k)

    def write_dimacs(self, path: str) -> None:
        with open(path, "w") as f:
            f.write(f"p cnf {self.nvars} {len(self.clauses)}\n")
            for cl in self.clauses:
                f.write(" ".join(str(x) for x in cl) + " 0\n")


def run_cadical_with_cert(
    cnf: CNFBuilder,
    cert_bin: str,
    workdir: str,
    tag: str,
    emit_lrat: bool = True,
    timeout_s: float = 180.0,
) -> Dict:
    cnf_path = os.path.join(workdir, f"{tag}.cnf")
    lrat_path = os.path.join(workdir, f"{tag}.lrat")
    cnf.write_dimacs(cnf_path)

    cmd = ["cadical"]
    if emit_lrat:
        cmd += ["--lrat", "--no-binary", cnf_path, lrat_path]
    else:
        cmd += [cnf_path]

    t0 = time.monotonic()
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout_s)
    except subprocess.TimeoutExpired:
        return {"status": "TIMEOUT", "solve_s": time.monotonic() - t0, "cert": "none"}
    solve_s = time.monotonic() - t0

    if proc.returncode == 10:
        # SAT: parse model
        model: Dict[int, bool] = {}
        for line in proc.stdout.splitlines():
            if line.startswith("v "):
                for tok in line.split()[1:]:
                    val = int(tok)
                    if val == 0:
                        continue
                    model[abs(val)] = val > 0
        # Clean up temporary files
        for p in (cnf_path, lrat_path):
            if os.path.exists(p):
                os.remove(p)
        return {"status": "SAT", "solve_s": solve_s, "model": model, "cert": "witness"}
    elif proc.returncode == 20:
        cert_status = "solver-dependent"
        cert_s = 0.0
        cert_msg = ""
        if emit_lrat and os.path.exists(lrat_path):
            tc0 = time.monotonic()
            try:
                cproc = subprocess.run(
                    [cert_bin, cnf_path, lrat_path],
                    capture_output=True,
                    text=True,
                    timeout=timeout_s,
                )
                cert_s = time.monotonic() - tc0
                if cproc.returncode == 0:
                    cert_status = "certified-proof"
                    cert_msg = cproc.stdout.strip()
                else:
                    cert_status = "CERT_FAILED"
                    cert_msg = (cproc.stdout + " " + cproc.stderr).strip()
            except subprocess.TimeoutExpired:
                cert_s = time.monotonic() - tc0
                cert_status = "solver-dependent-cert-timeout"
        for p in (cnf_path, lrat_path):
            if os.path.exists(p):
                os.remove(p)
        return {
            "status": "UNSAT",
            "solve_s": solve_s,
            "cert": cert_status,
            "cert_s": cert_s,
            "cert_msg": cert_msg,
        }
    else:
        return {
            "status": f"ERROR({proc.returncode})",
            "solve_s": solve_s,
            "stderr": proc.stderr[:300],
        }


def encode_h(n: int, target: int, use_kernel: bool = False) -> Tuple[CNFBuilder, Dict[Tuple[Vertex, int], int], Dict[Vertex, int]]:
    verts, adj, edges = mcgregor_graph(n)
    cnf = CNFBuilder()
    cvar: Dict[Tuple[Vertex, int], int] = {}
    dvar: Dict[Vertex, int] = {}
    for v in verts:
        for k in (1, 2, 3, 4):
            cvar[(v, k)] = cnf.new_var()
        dvar[v] = cnf.new_var()

    # Each vertex has >= 1 color
    for v in verts:
        cnf.add_clause([cvar[(v, 1)], cvar[(v, 2)], cvar[(v, 3)], cvar[(v, 4)]])

    # Proper edge disjointness
    for u, v in sorted(edges):
        for k in (1, 2, 3, 4):
            cnf.add_clause([-cvar[(u, k)], -cvar[(v, k)]])

    # d(v) -> at least 2 colors on v (exact 4 clauses of Answer 19)
    for v in verts:
        dv = dvar[v]
        cnf.add_clause([-dv, cvar[(v, 1)], cvar[(v, 2)], cvar[(v, 3)]])
        cnf.add_clause([-dv, cvar[(v, 1)], cvar[(v, 2)], cvar[(v, 4)]])
        cnf.add_clause([-dv, cvar[(v, 1)], cvar[(v, 3)], cvar[(v, 4)]])
        cnf.add_clause([-dv, cvar[(v, 2)], cvar[(v, 3)], cvar[(v, 4)]])

    # Optional kernel clauses (every color class is a maximal independent set)
    if use_kernel:
        for v in verts:
            nbrs = sorted(adj[v])
            for k in (1, 2, 3, 4):
                cnf.add_clause([cvar[(v, k)]] + [cvar[(u, k)] for u in nbrs])

    # 4-clique symmetry breaking (exact by 4-color symmetry)
    clique = [(0, n - 2), (0, n - 1), (1, n - 1), (n, n - 1)]
    for idx, qv in enumerate(clique, start=1):
        cnf.add_clause([cvar[(qv, idx)]])
        for k in (1, 2, 3, 4):
            if k != idx:
                cnf.add_clause([-cvar[(qv, k)]])

    # sum d(v) >= target
    cnf.add_at_least_k([dvar[v] for v in verts], target)
    return cnf, cvar, dvar


def encode_f_case(
    n: int,
    max_c1: int,
    clique_c1_idx: int,
    forbid_colorings: Optional[List[Dict[Vertex, int]]] = None,
) -> Tuple[CNFBuilder, Dict[Tuple[Vertex, int], int]]:
    """
    Encode: G_n has a proper 4-coloring with |color 1| <= max_c1,
    where clique vertex `clique_c1_idx` (0..3) has color 1,
    and the other 3 clique vertices have colors 2, 3, 4 in fixed order.
    """
    verts, _, edges = mcgregor_graph(n)
    cnf = CNFBuilder()
    cvar: Dict[Tuple[Vertex, int], int] = {}
    for v in verts:
        for k in (1, 2, 3, 4):
            cvar[(v, k)] = cnf.new_var()

    for v in verts:
        cnf.add_clause([cvar[(v, 1)], cvar[(v, 2)], cvar[(v, 3)], cvar[(v, 4)]])
        for a in range(1, 5):
            for b in range(a + 1, 5):
                cnf.add_clause([-cvar[(v, a)], -cvar[(v, b)]])

    for u, v in sorted(edges):
        for k in (1, 2, 3, 4):
            cnf.add_clause([-cvar[(u, k)], -cvar[(v, k)]])

    clique = [(0, n - 2), (0, n - 1), (1, n - 1), (n, n - 1)]
    other_cols = [2, 3, 4]
    oi = 0
    for idx, qv in enumerate(clique):
        col = 1 if idx == clique_c1_idx else other_cols[oi]
        if idx != clique_c1_idx:
            oi += 1
        cnf.add_clause([cvar[(qv, col)]])

    cnf.add_at_most_k([cvar[(v, 1)] for v in verts], max_c1)

    if forbid_colorings:
        for fcol in forbid_colorings:
            cnf.add_clause([-cvar[(v, fcol[v])] for v in verts])

    return cnf, cvar


def encode_alpha(
    n: int,
    target_size: int,
    forbid_sets: Optional[List[Sequence[Vertex]]] = None,
) -> Tuple[CNFBuilder, Dict[Vertex, int]]:
    """Encode: G_n has an independent set of size >= target_size."""
    verts, _, edges = mcgregor_graph(n)
    cnf = CNFBuilder()
    xvar: Dict[Vertex, int] = {v: cnf.new_var() for v in verts}
    for u, v in sorted(edges):
        cnf.add_clause([-xvar[u], -xvar[v]])
    cnf.add_at_least_k([xvar[v] for v in verts], target_size)
    if forbid_sets:
        for fs in forbid_sets:
            cnf.add_clause([-xvar[v] for v in fs])
    return cnf, xvar


def extract_masks(verts: Sequence[Vertex], cvar: Dict[Tuple[Vertex, int], int], model: Dict[int, bool]) -> Dict[Vertex, int]:
    masks: Dict[Vertex, int] = {}
    for v in verts:
        m = 0
        for k in (1, 2, 3, 4):
            if model.get(cvar[(v, k)], False):
                m |= 1 << (k - 1)
        masks[v] = m
    return masks


def extract_coloring(verts: Sequence[Vertex], cvar: Dict[Tuple[Vertex, int], int], model: Dict[int, bool]) -> Dict[Vertex, int]:
    col: Dict[Vertex, int] = {}
    for v in verts:
        cs = [k for k in (1, 2, 3, 4) if model.get(cvar[(v, k)], False)]
        assert len(cs) == 1
        col[v] = cs[0]
    return col


def main() -> None:
    if len(sys.argv) < 3:
        print("Usage: verify_sat_and_cert.py <cert_check_bin> <workdir> [section: h|f|alpha|uniq|all]")
        sys.exit(2)
    cert_bin = sys.argv[1]
    workdir = sys.argv[2]
    section = sys.argv[3] if len(sys.argv) >= 4 else "all"
    os.makedirs(workdir, exist_ok=True)

    printed_h = {3: 1, 4: 3, 5: 4, 6: 7, 7: 9, 8: 13, 9: 18, 10: 23}  # with err4b:205 h(6)=7
    printed_f = {3: 2, 4: 2, 5: 3, 6: 4, 7: 5, 8: 7, 9: 7, 10: 7, 11: 8, 12: 9, 13: 10, 14: 12, 15: 12, 16: 12}
    printed_g = {3: 4, 4: 6, 5: 10, 6: 13, 7: 17, 8: 23, 9: 28, 10: 35, 11: 42, 12: 50, 13: 58, 14: 68, 15: 77, 16: 88}

    out_records = []

    if section in ("h", "all"):
        print("=== VERIFYING h(n) (Exercise 19 & err4b.textxt:205) ===")
        for n in range(3, 11):
            L = printed_h[n]
            verts, _, _ = mcgregor_graph(n)
            # First run WITHOUT kernel clauses for n <= 8, WITH kernel clauses for n >= 9 (and also test n<=8 with kernel!)
            use_kern = n >= 9
            # Lower bound witness
            cnf_lb, cvar_lb, _ = encode_h(n, L, use_kernel=use_kern)
            res_lb = run_cadical_with_cert(cnf_lb, cert_bin, workdir, f"h{n}_lb", emit_lrat=False, timeout_s=180.0)
            w_ok = False
            w_ge2 = -1
            w_maxc = -1
            w_str = ""
            if res_lb["status"] == "SAT":
                masks = extract_masks(verts, cvar_lb, res_lb["model"])
                w_ok, msg, w_ge2, w_maxc = verify_double_coloring(n, masks)
                assert w_ok and w_ge2 >= L, f"Witness verify failed for h({n}): {msg}, ge2={w_ge2}"
                w_str = "".join(f"{masks[v]:x}" for v in verts)

            # Upper bound UNSAT + LRAT certification
            cnf_ub, _, _ = encode_h(n, L + 1, use_kernel=use_kern)
            res_ub = run_cadical_with_cert(cnf_ub, cert_bin, workdir, f"h{n}_ub", emit_lrat=True, timeout_s=180.0)
            print(
                f"h({n:2d}): LB={L} ({res_lb['status']}, witness_ok={w_ok}, ge2={w_ge2}, maxc={w_maxc}, {res_lb['solve_s']:.2f}s) | "
                f"UB<={L} ({res_ub['status']}, {res_ub['cert']}, solve={res_ub['solve_s']:.2f}s, cert={res_ub.get('cert_s', 0):.2f}s, kernel={use_kern})"
            )
            sys.stdout.flush()
            out_records.append({
                "kind": "h",
                "n": n,
                "expected": L,
                "kernel_clauses": use_kern,
                "lb_status": res_lb["status"],
                "lb_verified": w_ok,
                "lb_ge2": w_ge2,
                "lb_maxc": w_maxc,
                "lb_solve_s": round(res_lb["solve_s"], 4),
                "ub_status": res_ub["status"],
                "ub_cert": res_ub["cert"],
                "ub_solve_s": round(res_ub["solve_s"], 4),
                "ub_cert_s": round(res_ub.get("cert_s", 0.0), 4),
                "ub_cert_msg": res_ub.get("cert_msg", ""),
                "witness_hex": w_str,
            })

    if section in ("f", "all"):
        print("\n=== VERIFYING f(n) (Exercise 17) ===")
        for n in range(3, 17):
            L = printed_f[n]
            verts, _, _ = mcgregor_graph(n)
            # Lower witness (a proper 4-coloring with some color of size L)
            if n >= 4:
                col = answer18_coloring(n)
                ok, msg, cnts = verify_proper_4_coloring(n, col)
                assert ok and min(cnts) == L
                w_src = "answer18"
            else:
                # Find witness for n=3
                col = None
                for ci in range(4):
                    cnf_w, cvar_w = encode_f_case(n, L, ci)
                    rw = run_cadical_with_cert(cnf_w, cert_bin, workdir, f"f{n}_w{ci}", emit_lrat=False, timeout_s=30.0)
                    if rw["status"] == "SAT":
                        col = extract_coloring(verts, cvar_w, rw["model"])
                        break
                assert col is not None
                ok, msg, cnts = verify_proper_4_coloring(n, col)
                assert ok and min(cnts) == L
                w_src = "sat-verified-solver-free"
            w_str = "".join(str(col[v]) for v in verts)

            # Upper bound (lower bound on f(n)): all 4 clique cases with |color 1| <= L - 1 must be UNSAT!
            case_results = []
            all_unsat = True
            all_cert = True
            tot_solve = 0.0
            tot_cert = 0.0
            for ci in range(4):
                cnf_u, _ = encode_f_case(n, L - 1, ci)
                ru = run_cadical_with_cert(cnf_u, cert_bin, workdir, f"f{n}_c{ci}", emit_lrat=True, timeout_s=180.0)
                case_results.append(ru)
                tot_solve += ru["solve_s"]
                tot_cert += ru.get("cert_s", 0.0)
                if ru["status"] != "UNSAT":
                    all_unsat = False
                if ru["cert"] != "certified-proof":
                    all_cert = False
            cert_label = "certified-proof" if (all_unsat and all_cert) else ("solver-dependent" if all_unsat else "INCOMPLETE")
            print(
                f"f({n:2d}): witness={L} ({w_src}, ok={ok}) | no |c1|<={L-1}: all_unsat={all_unsat}, {cert_label} "
                f"(4 cases solve={tot_solve:.2f}s, cert={tot_cert:.2f}s)"
            )
            sys.stdout.flush()
            out_records.append({
                "kind": "f",
                "n": n,
                "expected": L,
                "witness_src": w_src,
                "witness_ok": ok,
                "all_unsat": all_unsat,
                "cert": cert_label,
                "solve_s": round(tot_solve, 4),
                "cert_s": round(tot_cert, 4),
                "cases": [{k: v for k, v in r.items() if k != "model"} for r in case_results],
                "witness_str": w_str,
            })

    if section in ("alpha", "all"):
        print("\n=== VERIFYING g(n) = alpha(G_n) (Exercises 17-18) ===")
        for n in range(3, 17):
            L = printed_g[n]
            verts, _, _ = mcgregor_graph(n)
            if n >= 4:
                col = answer18_coloring(n)
                ok, _, cnts = verify_proper_4_coloring(n, col)
                assert ok and max(cnts) == L
                max_c = 1 + cnts.index(max(cnts))
                ind = {v for v in verts if col[v] == max_c}
                iok, _, isz = verify_independent_set(n, ind)
                assert iok and isz == L
                w_src = "answer18"
            else:
                # n=3 coloring with color class of size 4
                cnf_w, xvar_w = encode_alpha(n, L)
                # Also get a 4-coloring with color 1 >= 4
                col = None
                for ci in range(4):
                    cnf_c, cvar_c = encode_f_case(n, 12, ci)
                    cnf_c.add_at_least_k([cvar_c[(v, 1)] for v in verts], L)
                    rc = run_cadical_with_cert(cnf_c, cert_bin, workdir, f"g3_c{ci}", emit_lrat=False, timeout_s=30.0)
                    if rc["status"] == "SAT":
                        col = extract_coloring(verts, cvar_c, rc["model"])
                        break
                assert col is not None
                ok, _, cnts = verify_proper_4_coloring(n, col)
                assert ok and max(cnts) == L
                max_c = 1 + cnts.index(max(cnts))
                ind = {v for v in verts if col[v] == max_c}
                iok, _, isz = verify_independent_set(n, ind)
                assert iok and isz == L
                w_src = "sat-verified-solver-free"

            # Prove alpha(G_n) <= L (which implies g(n) <= alpha(G_n) <= L!)
            cnf_u, _ = encode_alpha(n, L + 1)
            ru = run_cadical_with_cert(cnf_u, cert_bin, workdir, f"alpha{n}_ub", emit_lrat=True, timeout_s=180.0)
            print(
                f"g({n:2d}) = alpha({n:2d}): witness={L} ({w_src}, ok={iok}) | alpha<={L}: {ru['status']}, {ru['cert']} "
                f"(solve={ru['solve_s']:.2f}s, cert={ru.get('cert_s', 0):.2f}s)"
            )
            sys.stdout.flush()
            out_records.append({
                "kind": "g_alpha",
                "n": n,
                "expected": L,
                "witness_src": w_src,
                "witness_ok": iok,
                "ub_status": ru["status"],
                "ub_cert": ru["cert"],
                "solve_s": round(ru["solve_s"], 4),
                "cert_s": round(ru.get("cert_s", 0.0), 4),
                "cert_msg": ru.get("cert_msg", ""),
                "witness_str": "".join("1" if v in ind else "0" for v in verts),
            })

    if section in ("uniq", "all"):
        print("\n=== VERIFYING UNIQUENESS CLAIMS (p.7 Bryant G_10; Answer 18 MIS n=12) ===")
        # 1. Bryant's G_10 coloring with a color class of size 7 is unique up to color permutation
        n = 10
        verts, _, _ = mcgregor_graph(n)
        bryant_col = answer18_coloring(10)
        ok, _, cnts = verify_proper_4_coloring(10, bryant_col)
        assert ok and cnts[3] == 7
        # Canonicalize Bryant's coloring so its color 4 becomes color 1, and clique colors are 1,2,3,4
        clique = [(0, 8), (0, 9), (1, 9), (10, 9)]
        # Which clique vertex has Bryant's color 4?
        b_c4_idx = [i for i, qv in enumerate(clique) if bryant_col[qv] == 4]
        assert len(b_c4_idx) == 1
        b_ci = b_c4_idx[0]
        # Build canonical permutation mapping bryant_col to (color 1 on clique[b_ci], colors 2,3,4 on rest)
        perm = {4: 1}
        other_cols = [2, 3, 4]
        oi = 0
        for i, qv in enumerate(clique):
            if i != b_ci:
                perm[bryant_col[qv]] = other_cols[oi]
                oi += 1
        canon_bryant = {v: perm[bryant_col[v]] for v in verts}
        # Test all 4 clique cases for |color 1| <= 7, forbidding canon_bryant in case b_ci!
        b_cases = []
        b_all_unsat = True
        b_all_cert = True
        for ci in range(4):
            forb = [canon_bryant] if ci == b_ci else None
            cnf_b, _ = encode_f_case(10, 7, ci, forbid_colorings=forb)
            rb = run_cadical_with_cert(cnf_b, cert_bin, workdir, f"bryant10_c{ci}", emit_lrat=True, timeout_s=180.0)
            b_cases.append(rb)
            if rb["status"] != "UNSAT":
                b_all_unsat = False
            if rb["cert"] != "certified-proof":
                b_all_cert = False
        print(
            f"Bryant G_10 uniqueness (|c1|<=7): unique={b_all_unsat}, all_cert={b_all_cert}, "
            f"cases={[(r['status'], r['cert'], round(r['solve_s'],2)) for r in b_cases]}"
        )
        out_records.append({
            "kind": "uniq_bryant_g10",
            "n": 10,
            "unique": b_all_unsat,
            "cert": "certified-proof" if (b_all_unsat and b_all_cert) else "solver-dependent",
            "cases": [{k: v for k, v in r.items() if k != "model"} for r in b_cases],
        })

        # 2. MIS uniqueness for n=12 (Answer 18 conjecture: unique for n=0 mod 6, n>6)
        n = 12
        verts12, _, _ = mcgregor_graph(12)
        col12 = answer18_coloring(12)
        ok12, _, cnts12 = verify_proper_4_coloring(12, col12)
        assert ok12 and max(cnts12) == 50
        max_c12 = 1 + cnts12.index(50)
        mis12 = [v for v in verts12 if col12[v] == max_c12]
        cnf_m12, _ = encode_alpha(12, 50, forbid_sets=[mis12])
        rm12 = run_cadical_with_cert(cnf_m12, cert_bin, workdir, "mis12_uniq", emit_lrat=True, timeout_s=180.0)
        print(
            f"MIS G_12 uniqueness (|I|>=50 excluding answer18 MIS): status={rm12['status']}, "
            f"cert={rm12['cert']}, solve={rm12['solve_s']:.2f}s, cert_s={rm12.get('cert_s', 0):.2f}s"
        )
        out_records.append({
            "kind": "uniq_mis_g12",
            "n": 12,
            "unique": rm12["status"] == "UNSAT",
            "cert": rm12["cert"],
            "solve_s": round(rm12["solve_s"], 4),
            "cert_s": round(rm12.get("cert_s", 0.0), 4),
            "cert_msg": rm12.get("cert_msg", ""),
        })

    out_json = os.path.join(workdir, f"sat_results_{section}.json")
    with open(out_json, "w") as f:
        json.dump(out_records, f, indent=2)
    print(f"Wrote {out_json} ({len(out_records)} records)")


if __name__ == "__main__":
    main()

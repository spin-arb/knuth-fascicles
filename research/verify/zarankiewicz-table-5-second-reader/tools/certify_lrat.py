"""Clean-room LRAT-certified upper-bound prover for non-counting Zarankiewicz entries.

Zero imports from PySAT or research/verify/zarankiewicz-table-5/tools/.
Uses:
  - Sinz sequential counter for exact cardinality constraints (unit-tested exhaustively)
  - Tseitin lex_geq for sound block-wise doubly-lexical symmetry breaking (unit-tested)
  - CaDiCaL 1.7.3 (--lrat --no-binary) ONLY as an untrusted proof producer
  - Standalone C LRAT proof checker (tools/lrat_check.c) to certify every UNSAT case

Budget (frozen in README.md):
  - Per-entry wall cap: 30 seconds
  - Per-case wall cap: 15 seconds
"""
from __future__ import annotations

import concurrent.futures
import csv
import hashlib
import itertools
import json
import os
import subprocess
import sys
import tempfile
import time
from collections import Counter

from verify_independent import (
    REPO,
    PR210,
    OUT_DIR,
    c2,
    double_counting_upper,
    enumerate_col_multisets,
    enumerate_row_type_multisets,
)

LRAT_CHECK_BIN = "/tmp/lrat_check"


class CNFBuilder:
    def __init__(self):
        self.nvars = 0
        self.clauses: list[list[int]] = []

    def new_var(self) -> int:
        self.nvars += 1
        return self.nvars

    def add(self, clause: list[int]) -> None:
        self.clauses.append(clause)

    def at_most_k(self, lits: list[int], k: int) -> None:
        """Sinz (2005) sequential counter encoding sum(lits) <= k."""
        p = len(lits)
        if k < 0:
            self.add([])
            return
        if k >= p:
            return
        if k == 0:
            for v in lits:
                self.add([-v])
            return
        # Allocate s[i][j] for i in 0..p-2, j in 1..k (0-indexed as j-1)
        s = [[self.new_var() for _ in range(k)] for _ in range(p - 1)]
        self.add([-lits[0], s[0][0]])
        for j in range(1, k):
            self.add([-s[0][j]])
        for i in range(1, p - 1):
            self.add([-lits[i], s[i][0]])
            self.add([-s[i - 1][0], s[i][0]])
            for j in range(1, k):
                self.add([-lits[i], -s[i - 1][j - 1], s[i][j]])
                self.add([-s[i - 1][j], s[i][j]])
            self.add([-lits[i], -s[i - 1][k - 1]])
        self.add([-lits[p - 1], -s[p - 2][k - 1]])

    def exact_k(self, lits: list[int], k: int) -> None:
        p = len(lits)
        if k < 0 or k > p:
            self.add([])
            return
        if k == 0:
            for v in lits:
                self.add([-v])
            return
        if k == p:
            for v in lits:
                self.add([v])
            return
        self.at_most_k(lits, k)
        self.at_most_k([-v for v in lits], p - k)

    def lex_geq(self, a: list[int], b: list[int]) -> None:
        """Encode bitvector a >=_lex b with index 0 most significant."""
        assert len(a) == len(b)
        L = len(a)
        prev = None
        for k in range(L):
            if prev is None:
                self.add([a[k], -b[k]])
            else:
                self.add([-prev, a[k], -b[k]])
            if k == L - 1:
                break
            e = self.new_var()
            if prev is not None:
                self.add([-e, prev])
            self.add([-e, a[k], -b[k]])
            self.add([-e, -a[k], b[k]])
            base = [] if prev is None else [-prev]
            self.add(base + [-a[k], -b[k], e])
            self.add(base + [a[k], b[k], e])
            prev = e

    def to_dimacs(self) -> str:
        lines = [f"p cnf {self.nvars} {len(self.clauses)}"]
        lines.extend(" ".join(map(str, cl)) + " 0" for cl in self.clauses)
        return "\n".join(lines) + "\n"


def unit_test_encodings() -> None:
    """Exhaustively verify exact_k and lex_geq via CaDiCaL on small inputs."""
    # Test exact_k on p=1..6, k=0..p
    for p in range(1, 7):
        for k in range(p + 1):
            # Check all 2^p assignments by unit-assuming x_0..x_{p-1}
            b = CNFBuilder()
            xs = [b.new_var() for _ in range(p)]
            b.exact_k(xs, k)
            base_clauses = list(b.clauses)
            for bits in itertools.product((0, 1), repeat=p):
                # Evaluate satisfiability of base_clauses under assignment to xs
                # Use quick SAT check on tiny CNF
                b2 = CNFBuilder()
                b2.nvars = b.nvars
                b2.clauses = list(base_clauses) + [[xs[i] if bits[i] else -xs[i]] for i in range(p)]
                r = subprocess.run(
                    ["cadical", "-q"],
                    input=b2.to_dimacs(),
                    text=True,
                    capture_output=True,
                )
                sat = r.returncode == 10
                assert sat == (sum(bits) == k), (p, k, bits, sat)

    # Test lex_geq on length 1..4
    for L in range(1, 5):
        b = CNFBuilder()
        a = [b.new_var() for _ in range(L)]
        c = [b.new_var() for _ in range(L)]
        b.lex_geq(a, c)
        base_clauses = list(b.clauses)
        for ab in itertools.product((0, 1), repeat=L):
            for cb in itertools.product((0, 1), repeat=L):
                b2 = CNFBuilder()
                b2.nvars = b.nvars
                b2.clauses = (
                    list(base_clauses)
                    + [[a[i] if ab[i] else -a[i]] for i in range(L)]
                    + [[c[i] if cb[i] else -c[i]] for i in range(L)]
                )
                r = subprocess.run(
                    ["cadical", "-q"],
                    input=b2.to_dimacs(),
                    text=True,
                    capture_output=True,
                )
                sat = r.returncode == 10
                assert sat == (ab >= cb), (L, ab, cb, sat)


def build_case_cnf(
    m: int,
    n: int,
    sizes: tuple[int, ...],
    blocks: list[int] | None = None,
    rtypes: tuple[tuple[int, ...], ...] | None = None,
) -> CNFBuilder:
    b = CNFBuilder()
    x = [[b.new_var() for _ in range(n)] for _ in range(m)]
    # Quad-free clauses
    for i1, i2 in itertools.combinations(range(m), 2):
        for j1, j2 in itertools.combinations(range(n), 2):
            b.add([-x[i1][j1], -x[i1][j2], -x[i2][j1], -x[i2][j2]])
    # Column exact sizes
    cols = [[x[i][j] for i in range(m)] for j in range(n)]
    for j in range(n):
        b.exact_k(cols[j], sizes[j])
    # Column within-equal-size-block lex symmetry breaking
    for j in range(n - 1):
        if sizes[j] == sizes[j + 1]:
            b.lex_geq(cols[j], cols[j + 1])
    if rtypes is None:
        # Row lex symmetry breaking across all m rows
        for i in range(m - 1):
            b.lex_geq(x[i], x[i + 1])
    else:
        assert blocks is not None
        # Row exact type constraints per column-size block
        block_cols = [[j for j in range(n) if sizes[j] == s] for s in blocks]
        for i in range(m):
            for bi, js in enumerate(block_cols):
                b.exact_k([x[i][j] for j in js], rtypes[i][bi])
        # Row within-equal-type-block lex symmetry breaking
        for i in range(m - 1):
            if rtypes[i] == rtypes[i + 1]:
                b.lex_geq(x[i], x[i + 1])
    return b


def solve_and_certify_case(args: tuple) -> dict:
    m, n, sizes, blocks, rtypes, case_timeout = args
    t0 = time.monotonic()
    b = build_case_cnf(m, n, sizes, blocks, rtypes)
    dimacs = b.to_dimacs()
    cnf_sha = hashlib.sha256(dimacs.encode()).hexdigest()

    with tempfile.TemporaryDirectory(prefix="lrat_case_") as tmp:
        cnf_path = os.path.join(tmp, "f.cnf")
        lrat_path = os.path.join(tmp, "p.lrat")
        with open(cnf_path, "w") as f:
            f.write(dimacs)
        try:
            r = subprocess.run(
                ["cadical", "--lrat", "--no-binary", "-q", cnf_path, lrat_path],
                capture_output=True,
                text=True,
                timeout=case_timeout,
            )
        except subprocess.TimeoutExpired:
            return {"status": "TIMEOUT", "sec": time.monotonic() - t0, "clauses": len(b.clauses), "cnf_sha": cnf_sha}

        if r.returncode == 10:
            return {"status": "SAT_COUNTEREXAMPLE", "sec": time.monotonic() - t0, "clauses": len(b.clauses), "cnf_sha": cnf_sha}
        if r.returncode != 20:
            return {"status": f"SOLVER_ERR_{r.returncode}", "sec": time.monotonic() - t0, "clauses": len(b.clauses), "cnf_sha": cnf_sha}

        # Independently check LRAT proof with our standalone C checker!
        chk = subprocess.run(
            [LRAT_CHECK_BIN, cnf_path, lrat_path],
            capture_output=True,
            text=True,
            timeout=max(10.0, case_timeout),
        )
        if chk.returncode != 0:
            return {
                "status": "LRAT_CHECK_FAIL",
                "err": chk.stderr.strip(),
                "sec": time.monotonic() - t0,
                "clauses": len(b.clauses),
                "cnf_sha": cnf_sha,
            }
        # Parse "VERIFIED steps=X rat_steps=Y"
        steps, rat_steps = 0, 0
        for tok in chk.stdout.strip().split():
            if tok.startswith("steps="):
                steps = int(tok.split("=", 1)[1])
            elif tok.startswith("rat_steps="):
                rat_steps = int(tok.split("=", 1)[1])
        return {
            "status": "CERTIFIED",
            "sec": time.monotonic() - t0,
            "vars": b.nvars,
            "clauses": len(b.clauses),
            "steps": steps,
            "rat_steps": rat_steps,
            "cnf_sha": cnf_sha,
        }


def certify_entry(m: int, n: int, r: int, entry_timeout: float = 30.0, case_timeout: float = 15.0) -> dict:
    """Certify that no quad-free m x n matrix has r ones (m <= n canonical orientation).

    For each admissible column-size multiset:
      - If defect-pruned row-type enumeration finds 0 feasible row-type multisets,
        that column-size multiset is ruled out purely arithmetically (0 SAT calls).
      - If it finds 1..25 row-type multisets, split into those exact row-type CNF cases.
      - Otherwise keep it as a single column-size CNF case.
    """
    t0 = time.monotonic()
    col_ms, c_trunc = enumerate_col_multisets(m, n, r, max_out=None)
    assert not c_trunc

    cases = []
    used_rt = False
    used_col = False
    empty_col_ms = 0
    allow_rt_split = len(col_ms) <= 20
    for sizes in col_ms:
        slack = c2(m) - sum(c2(c) for c in sizes)
        rt_cap = 40 if slack >= 5 else (25 if allow_rt_split else 0)
        lim = max(1, rt_cap + 1)
        blocks, rts, trunc = enumerate_row_type_multisets(m, sizes, limit=lim, node_budget=500_000)
        if not trunc and len(rts) == 0:
            empty_col_ms += 1
        elif rt_cap > 0 and not trunc and len(rts) <= rt_cap:
            used_rt = True
            for rt in rts:
                cases.append((m, n, sizes, blocks, rt, case_timeout))
        else:
            used_col = True
            cases.append((m, n, sizes, None, None, case_timeout))

    if used_rt and used_col:
        mode = "hybrid"
    elif used_rt:
        mode = "row-types"
    elif used_col:
        mode = "col-sizes"
    else:
        mode = "row-types"

    if len(cases) == 0:
        return {
            "m": m,
            "n": n,
            "r": r,
            "mode": mode,
            "status": "CERTIFIED_EMPTY",
            "col_multisets": len(col_ms),
            "empty_col_ms": empty_col_ms,
            "cases": 0,
            "certified_cases": 0,
            "total_clauses": 0,
            "total_steps": 0,
            "total_rat_steps": 0,
            "manifest_sha256": "-",
            "sec": round(time.monotonic() - t0, 3),
        }

    certified = 0
    total_steps = 0
    total_rat_steps = 0
    total_clauses = 0
    manifest_h = hashlib.sha256()
    status = "CERTIFIED"
    fail_detail = None

    rem_wall = max(0.1, entry_timeout - (time.monotonic() - t0))
    with concurrent.futures.ProcessPoolExecutor(max_workers=4) as ex:
        futs = [ex.submit(solve_and_certify_case, c) for c in cases]
        try:
            for fut in concurrent.futures.as_completed(futs, timeout=rem_wall):
                res = fut.result()
                if res["status"] != "CERTIFIED":
                    status = res["status"]
                    fail_detail = res
                    for f2 in futs:
                        f2.cancel()
                    break
                certified += 1
                total_steps += res["steps"]
                total_rat_steps += res["rat_steps"]
                total_clauses += res["clauses"]
                manifest_h.update(f"{res['cnf_sha']}:{res['steps']}\n".encode())
        except concurrent.futures.TimeoutError:
            status = "ENTRY_TIMEOUT"
            for f2 in futs:
                f2.cancel()

    return {
        "m": m,
        "n": n,
        "r": r,
        "mode": mode,
        "status": status,
        "col_multisets": len(col_ms),
        "empty_col_ms": empty_col_ms,
        "cases": len(cases),
        "certified_cases": certified,
        "total_clauses": total_clauses,
        "total_steps": total_steps,
        "total_rat_steps": total_rat_steps,
        "manifest_sha256": manifest_h.hexdigest()[:16] if status == "CERTIFIED" else "-",
        "sec": round(time.monotonic() - t0, 3),
        "detail": fail_detail,
    }


def main():
    if not os.path.exists(LRAT_CHECK_BIN):
        raise SystemExit(f"Compile {LRAT_CHECK_BIN} first")

    print("Running clean-room encoding unit tests...", flush=True)
    unit_test_encodings()
    print("Encoding unit tests PASSED (exact_k + lex_geq).", flush=True)

    audit = json.load(open(os.path.join(OUT_DIR, "independent-audit.json")))
    rem = [
        x
        for x in audit["counting_and_row_type_audit"]["non_counting_details"]
        if not x["solver_free_empty_mn"] and not x["solver_free_empty_nm"]
    ]
    # Canonical entries m <= n (excluding (13,22) which we also run as an extra LRAT cross-check!)
    canonical = sorted({(min(x["m"], x["n"]), max(x["m"], x["n"]), x["target_unsat"]) for x in rem})
    print(f"Certifying {len(canonical)} canonical entries (including (13,22) as LRAT cross-check)...", flush=True)

    results = []
    t_all = time.monotonic()
    for idx, (m, n, r) in enumerate(canonical, 1):
        res = certify_entry(m, n, r, entry_timeout=30.0, case_timeout=15.0)
        results.append(res)
        print(
            f"[{idx:2d}/{len(canonical)}] ({m:2d},{n:2d}) r={r:2d} mode={res['mode']:9s} "
            f"status={res['status']:15s} cases={res['certified_cases']}/{res['cases']} "
            f"steps={res['total_steps']} rat={res['total_rat_steps']} sec={res['sec']:.2f}",
            flush=True,
        )

    out_path = os.path.join(OUT_DIR, "lrat-certification.json")
    with open(out_path, "w") as f:
        json.dump(
            {
                "wall_seconds": round(time.monotonic() - t_all, 2),
                "cadical_version": subprocess.check_output(["cadical", "--version"], text=True).strip(),
                "canonical_entries": results,
            },
            f,
            indent=2,
        )
    ok_cnt = sum(1 for x in results if x["status"] in ("CERTIFIED", "CERTIFIED_EMPTY"))
    print(f"\nDONE in {time.monotonic() - t_all:.1f}s: {ok_cnt}/{len(results)} canonical entries certified -> {out_path}")


if __name__ == "__main__":
    main()

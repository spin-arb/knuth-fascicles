#!/usr/bin/env python3
"""Independent solver-free verification of pf6a Section 7.2.2.2 endomorphism claims.

Covers:
  - p. 108 counting formulas: N^N, K^K N^{N-K}, K!(N-K)!, K^K (N-K)^{N-K}
  - Diagram (187) and Exercise/Answer 455 + err4f6.textxt:1435 (1101 -> 1011)
  - Exercise/Answer 456 + err4b.textxt:1744 (0.06% -> 0.62%)
  - Exercise/Answer 457 + err4f6.textxt:1439 (51.3 x 10^16 -> 51.3 x 10^15)
"""

import itertools
import math
from decimal import Decimal, getcontext
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

# Functional digraph (187) on pf6a p. 108 (read from 300-dpi Ghostscript render).
# Vertices are 4-bit strings x1 x2 x3 x4 represented as integers 0..15.
TAU_187_STR = {
    "0001": "0010",
    "0010": "0100",
    "0100": "1111",
    "1111": "1101",
    "1101": "0000",
    "0000": "0011",
    "1100": "0011",
    "0011": "0011",
    "1011": "1010",
    "1010": "0101",
    "0101": "0110",
    "0110": "1010",
    "0111": "1000",
    "1001": "1000",
    "1110": "1000",
    "1000": "1000",
}
assert len(TAU_187_STR) == 16
assert set(TAU_187_STR.keys()) == {f"{i:04b}" for i in range(16)}
TAU_187 = [int(TAU_187_STR[f"{i:04b}"], 2) for i in range(16)]


def verify_p108_formulas():
    rows = []
    for n_dom in range(1, 7):
        for k in range(0, n_dom + 1):
            sol = set(range(k))
            total = 0
            endo = 0
            auto = 0
            eq_pres = 0
            for mapping in itertools.product(range(n_dom), repeat=n_dom):
                total += 1
                is_endo = all((mapping[x] in sol) for x in sol)
                if is_endo:
                    endo += 1
                    if all((mapping[x] not in sol) for x in range(k, n_dom)):
                        eq_pres += 1
                        if len(set(mapping)) == n_dom:
                            auto += 1
            exp_total = n_dom ** n_dom
            exp_endo = (k ** k) * (n_dom ** (n_dom - k))
            exp_auto = math.factorial(k) * math.factorial(n_dom - k)
            exp_eq = (k ** k) * ((n_dom - k) ** (n_dom - k))
            assert total == exp_total
            assert endo == exp_endo
            assert auto == exp_auto
            assert eq_pres == exp_eq
            rows.append((n_dom, k, total, endo, auto, eq_pres))
    return rows


def find_cycles(tau):
    n = len(tau)
    visited = [0] * n  # 0=unvisited, 1=visiting, 2=done
    cycles = []
    for start in range(n):
        if visited[start]:
            continue
        path = []
        pos = {}
        cur = start
        while not visited[cur]:
            visited[cur] = 1
            pos[cur] = len(path)
            path.append(cur)
            cur = tau[cur]
        if visited[cur] == 1:
            cyc = path[pos[cur]:]
            cycles.append(cyc)
        for v in path:
            visited[v] = 2
    return cycles


def is_endomorphism(mask, tau):
    """mask is a 16-bit integer representing f: {0..15} -> {0,1}."""
    for x in range(16):
        if (mask >> x) & 1:
            if not ((mask >> tau[x]) & 1):
                return False
    return True


def verify_ex455_456():
    cycles = find_cycles(TAU_187)
    cycles_str = [tuple(f"{v:04b}" for v in c) for c in cycles]

    # Exhaustive enumeration of all 65,536 4-variable Boolean functions
    compat = [m for m in range(1 << 16) if is_endomorphism(m, TAU_187)]
    assert len(compat) == 405

    # Independent component-wise upward-closed ideal count (DAG / tree-ideal product)
    # Build undirected components of TAU_187
    adj = [set() for _ in range(16)]
    rev = [[] for _ in range(16)]
    for u, v in enumerate(TAU_187):
        adj[u].add(v)
        adj[v].add(u)
        if u != v:
            rev[v].append(u)
    seen = set()
    comp_counts = []
    for u in range(16):
        if u in seen:
            continue
        comp = []
        q = [u]
        seen.add(u)
        while q:
            cur = q.pop()
            comp.append(cur)
            for nb in adj[cur]:
                if nb not in seen:
                    seen.add(nb)
                    q.append(nb)
        # Count valid subsets within this component by brute force over 2^|comp|
        comp_set = set(comp)
        cnt = 0
        for sub in range(1 << len(comp)):
            chosen = {comp[i] for i in range(len(comp)) if (sub >> i) & 1}
            if all(TAU_187[x] in chosen for x in chosen):
                cnt += 1
        comp_counts.append((len(comp), cnt, sorted(f"{x:04b}" for x in comp)))
    prod = 1
    for _, c, _ in comp_counts:
        prod *= c
    assert prod == 405

    # Clause evaluator for 4-variable clauses in Knuth's notation
    def clause_mask(lits):
        """lits is list of (var_1based, negated_bool). Returns 16-bit mask of satisfying assignments."""
        mask = 0
        for x in range(16):
            # bit 3 is x1, bit 2 is x2, bit 1 is x3, bit 0 is x4
            sat = False
            for var, neg in lits:
                val = (x >> (4 - var)) & 1
                if (val == 0) if neg else (val == 1):
                    sat = True
                    break
            if sat:
                mask |= (1 << x)
        return mask

    # Exercise 455 clauses:
    # (a) C = \bar1 2 \bar4 = (~x1 v x2 v ~x4)
    # (b) C = 2 \bar3 \bar4 = (x2 v ~x3 v ~x4)
    # (c) C = 1 2 3 = (x1 v x2 v x3)
    # (d) C = 1 \bar3 4 = (x1 v ~x3 v x4)
    clauses = [
        ("a", "~1 2 ~4", [(1, True), (2, False), (4, True)]),
        ("b", "2 ~3 ~4", [(2, False), (3, True), (4, True)]),
        ("c", "1 2 3", [(1, False), (2, False), (3, False)]),
        ("d", "1 ~3 4", [(1, False), (3, True), (4, False)]),
    ]
    ex455_results = []
    for part, label, lits in clauses:
        cmask = clause_mask(lits)
        falsified = [f"{x:04b}" for x in range(16) if not ((cmask >> x) & 1)]
        equisat_all = True
        equisat_counterexamples = []
        still_endo_all = True
        still_endo_counterexamples = []
        for m in compat:
            sat_f = (m != 0)
            sat_fc = ((m & cmask) != 0)
            if sat_f != sat_fc:
                equisat_all = False
                if len(equisat_counterexamples) < 5:
                    equisat_counterexamples.append([f"{x:04b}" for x in range(16) if (m >> x) & 1])
            if not is_endomorphism(m & cmask, TAU_187):
                still_endo_all = False
                if len(still_endo_counterexamples) < 5:
                    still_endo_counterexamples.append([f"{x:04b}" for x in range(16) if (m >> x) & 1])
        ex455_results.append({
            "part": part,
            "clause": label,
            "falsified": falsified,
            "equisat_all": equisat_all,
            "equisat_ce": equisat_counterexamples,
            "still_endo_all": still_endo_all,
            "still_endo_ce": still_endo_counterexamples,
        })

    # Also test what would happen if C falsified {1001, 1101} (the erroneous pf6a text before err4f6:1435)
    bad_mask = ((1 << 16) - 1) ^ (1 << int("1001", 2)) ^ (1 << int("1101", 2))
    bad_still_endo = all(is_endomorphism(m & bad_mask, TAU_187) for m in compat)
    assert not bad_still_endo  # 1111 -> 1101 breaks endomorphism!

    pct = Decimal(405) * Decimal(100) / Decimal(65536)
    return {
        "cycles": cycles_str,
        "comp_counts": comp_counts,
        "compat_count": len(compat),
        "pct": pct,
        "ex455": ex455_results,
        "pf6a_1101_keeps_endo": bad_still_endo,
    }


def verify_ex457():
    getcontext().prec = 60
    # Full table for n = 4 (N = 16)
    n4_rows = []
    best_k4, best_v4 = None, None
    for k in range(0, 17):
        val = (k ** k) * (16 ** (16 - k))
        n4_rows.append((k, val))
        if best_v4 is None or val < best_v4:
            best_k4, best_v4 = k, val
    assert best_k4 == 6
    assert best_v4 == (6 ** 6) * (16 ** 10)
    assert best_v4 > 51 * (10 ** 15)

    # General n = 1..12
    e_const = math.e
    x_asymp = 1.0 / (e_const * math.log(2.0))
    gen_rows = []
    for n in range(1, 13):
        N = 1 << n
        # f(K) = K^K * N^(N-K) is log-convex in K; find exact minimum using exact logs + integer comparison around N/e
        k_est = max(1, int(round(N / e_const)))
        # Search generous window around N/e (or full range for small N)
        lo = 0 if N <= 256 else max(0, k_est - 10)
        hi = N if N <= 256 else min(N, k_est + 10)
        best_k = None
        best_log2 = None
        for k in range(lo, hi + 1):
            log2_val = (0.0 if k == 0 else k * math.log2(k)) + (N - k) * n
            if best_log2 is None or log2_val < best_log2:
                best_log2 = log2_val
                best_k = k
        # Exact integer verification among best_k - 1, best_k, best_k + 1 (and exact check > 2^(N*(n-1)))
        # Compare K^K * N^(N-K) using exact ints for n <= 10 (N <= 1024), exact logs+check for n=11,12
        if n <= 10:
            exact_vals = {k: (k ** k) * (N ** (N - k)) for k in range(max(0, best_k - 2), min(N, best_k + 2) + 1)}
            best_k = min(exact_vals, key=exact_vals.get)
            exact_min = exact_vals[best_k]
            threshold = 1 << (N * (n - 1))
            strictly_gt = exact_min > threshold
        else:
            # Verify exact ratio (k+1)^(k+1) / (k^k * N) > 1 and (k-1)^(k-1) * N / k^k > 1 via exact ints
            k = best_k
            assert ((k + 1) ** (k + 1)) > (k ** k) * N
            assert ((k - 1) ** (k - 1)) * N > (k ** k)
            strictly_gt = best_log2 > N * (n - 1)
        x_n = n - (best_log2 / N)
        diff_x = x_n - x_asymp
        diff_k = best_k - (N / e_const)
        gen_rows.append((n, N, best_k, diff_k, x_n, diff_x, strictly_gt))
    return best_k4, best_v4, n4_rows, x_asymp, gen_rows


def main():
    p108 = verify_p108_formulas()
    res455 = verify_ex455_456()
    best_k4, best_v4, n4_rows, x_asymp, gen_rows = verify_ex457()

    # Write data/ex455-456.tsv
    with open(DATA_DIR / "ex455-456.tsv", "w") as f:
        f.write("part\tclause\tfalsified_assignments\tequisatisfiable_all_405\tpreserves_tau187_all_405\texample_counterexample\n")
        for r in res455["ex455"]:
            ce = ""
            if r["equisat_ce"]:
                ce = "equisat_ce=" + ",".join(r["equisat_ce"][0])
            elif r["still_endo_ce"]:
                ce = "endo_ce=" + ",".join(r["still_endo_ce"][0])
            f.write(
                f"{r['part']}\t{r['clause']}\t{','.join(r['falsified'])}\t"
                f"{r['equisat_all']}\t{r['still_endo_all']}\t{ce}\n"
            )

    # Write data/ex457-n4.tsv
    with open(DATA_DIR / "ex457-n4.tsv", "w") as f:
        f.write("K\tK^K_16^(16-K)\n")
        for k, val in n4_rows:
            f.write(f"{k}\t{val}\n")

    # Write data/ex457-general.tsv
    with open(DATA_DIR / "ex457-general.tsv", "w") as f:
        f.write("n\tN\tK_star\tK_star_minus_N_over_e\tx_n\tx_n_minus_asymp\tgt_2_to_N_n_minus_1\n")
        for n, N, bk, dk, xn, dx, gt in gen_rows:
            f.write(f"{n}\t{N}\t{bk}\t{dk:+.6f}\t{xn:.10f}\t{dx:+.3e}\t{gt}\n")

    print(f"p.108 formulas verified exhaustively for 1<=N<=6 ({len(p108)} (N,K) pairs): ALL PASS")
    print(f"Digraph (187) cycles: {res455['cycles']}")
    print(f"Component ideal counts: {[(sz, cnt) for sz, cnt, _ in res455['comp_counts']]} -> product = {res455['compat_count']}")
    print(f"Ex 456: 405 / 65536 = {res455['pct']:.8f}% (rounds to {res455['pct']:.2f}%)")
    print(f"Ex 455(a) pf6a typo {{1001,1101}} preserves tau_187 for all 405? {res455['pf6a_1101_keeps_endo']}")
    for r in res455["ex455"]:
        print(f"  455({r['part']}) C=({r['clause']}): falsifies {r['falsified']}, equisat={r['equisat_all']}, keeps_endo={r['still_endo_all']}")
    print(f"Ex 457 (n=4): min at K={best_k4}, value={best_v4:,} = {best_v4/1e15:.6f} x 10^15")
    print(f"Ex 457 asymptote 1/(e ln 2) = {x_asymp:.10f}; n=1..12 all > 2^(2^n (n-1)): {all(r[6] for r in gen_rows)}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Method M1 (Python): Exact solver-free certification of pf6a Section 7.2.2.2 fault testing.

Covers:
  - C1: Table 1 (pf6a p. 11) — all 50 x 101 = 5,050 printed bits
  - C2: Text claims (pf6a p. 12) — 44 detected faults at (11,110), undetectable s^2=1,
        and simplified circuit c2 <- p v c1
  - C3: Exercise/Answer 49 (pf6a pp. 136, 193) and err4b.textxt:208 (26.03.17, v4b p. 557) —
        all 32 x 100 fault detections, singleton/pair-only lists, 99-clause CNF,
        exact brute-force minimum covering sets, and overlap with M*
  - C4: Exercise/Answer 48 (pf6a pp. 136, 193) — 8-wire XOR circuit detections and covers
  - C5: Larrabee SAT encoding (pf6a p. 13 q=0 and Exercise/Answer 50 x2^1=1) —
        exact solver-free projection equivalence against direct circuit simulation
"""
from __future__ import annotations

import csv
import itertools
import json
import os
import sys

# Fig. 34 netlist in exact Table 1 row order (50 wires)
FIG34_GATES: list[tuple[str, str, tuple[str, ...]]] = [
    ("x1", "IN", ()),
    ("x1^1", "BUF", ("x1",)),
    ("x1^2", "BUF", ("x1",)),
    ("x1^3", "BUF", ("x1^1",)),
    ("x1^4", "BUF", ("x1^1",)),
    ("x2", "IN", ()),
    ("x2^1", "BUF", ("x2",)),
    ("x2^2", "BUF", ("x2",)),
    ("x2^3", "BUF", ("x2^1",)),
    ("x2^4", "BUF", ("x2^1",)),
    ("y1", "IN", ()),
    ("y1^1", "BUF", ("y1",)),
    ("y1^2", "BUF", ("y1",)),
    ("y2", "IN", ()),
    ("y2^1", "BUF", ("y2",)),
    ("y2^2", "BUF", ("y2",)),
    ("y3", "IN", ()),
    ("y3^1", "BUF", ("y3",)),
    ("y3^2", "BUF", ("y3",)),
    ("z1", "AND", ("x1^2", "y1^1")),
    ("a2", "AND", ("x1^3", "y2^1")),
    ("a2^1", "BUF", ("a2",)),
    ("a2^2", "BUF", ("a2",)),
    ("a3", "AND", ("x1^4", "y3^1")),
    ("a3^1", "BUF", ("a3",)),
    ("a3^2", "BUF", ("a3",)),
    ("b1", "AND", ("x2^2", "y1^2")),
    ("b1^1", "BUF", ("b1",)),
    ("b1^2", "BUF", ("b1",)),
    ("b2", "AND", ("x2^3", "y2^2")),
    ("b2^1", "BUF", ("b2",)),
    ("b2^2", "BUF", ("b2",)),
    ("b3", "AND", ("x2^4", "y3^2")),
    ("b3^1", "BUF", ("b3",)),
    ("b3^2", "BUF", ("b3",)),
    ("z2", "XOR", ("a2^1", "b1^1")),
    ("c1", "AND", ("a2^2", "b1^2")),
    ("c1^1", "BUF", ("c1",)),
    ("c1^2", "BUF", ("c1",)),
    ("s", "XOR", ("a3^1", "b2^1")),
    ("s^1", "BUF", ("s",)),
    ("s^2", "BUF", ("s",)),
    ("p", "AND", ("a3^2", "b2^2")),
    ("z3", "XOR", ("s^1", "c1^1")),
    ("q", "AND", ("s^2", "c1^2")),
    ("c2", "OR", ("p", "q")),
    ("c2^1", "BUF", ("c2",)),
    ("c2^2", "BUF", ("c2",)),
    ("z4", "XOR", ("b3^1", "c2^1")),
    ("z5", "AND", ("b3^2", "c2^2")),
]
FIG34_OUTPUTS = ("z5", "z4", "z3", "z2", "z1")

EX48_GATES: list[tuple[str, str, tuple[str, ...]]] = [
    ("p", "IN", ()),
    ("q", "IN", ()),
    ("r", "IN", ()),
    ("q^1", "BUF", ("q",)),
    ("q^2", "BUF", ("q",)),
    ("x", "XOR", ("p", "q^1")),
    ("y", "XOR", ("q^2", "r")),
    ("z", "XOR", ("x", "y")),
]
EX48_OUTPUTS = ("z",)


def eval_circuit(
    gates: list[tuple[str, str, tuple[str, ...]]],
    inputs: dict[str, int],
    fault: tuple[str, int] | None = None,
) -> dict[str, int]:
    vals: dict[str, int] = {}
    for w, op, args in gates:
        if op == "IN":
            v = inputs[w]
        elif op == "BUF":
            v = vals[args[0]]
        elif op == "AND":
            v = vals[args[0]] & vals[args[1]]
        elif op == "OR":
            v = vals[args[0]] | vals[args[1]]
        elif op == "XOR":
            v = vals[args[0]] ^ vals[args[1]]
        else:
            raise ValueError(op)
        if fault is not None and fault[0] == w:
            v = fault[1]
        vals[w] = v
    return vals


def pat_bits_fig34(idx: int) -> dict[str, int]:
    """Pattern index idx in 0..31 represents y3 y2 y1 x2 x1 (MSB to LSB), per pf6a p.10 & Ans 49."""
    return {
        "y3": (idx >> 4) & 1,
        "y2": (idx >> 3) & 1,
        "y1": (idx >> 2) & 1,
        "x2": (idx >> 1) & 1,
        "x1": (idx >> 0) & 1,
    }


def fmt_fault(wire: str, val: int) -> str:
    """Knuth's notation from Ans 48-49: unbarred = stuck-at-1, barred (~) = stuck-at-0."""
    return wire if val == 1 else f"~{wire}"


def verify_c1_c2(printed_table1_path: str) -> dict:
    # Input for Table 1: x2 x1 = 11, y3 y2 y1 = 110 -> y3 y2 y1 x2 x1 = 11011 = 27
    inp = pat_bits_fig34(0b11011)
    assert inp == {"y3": 1, "y2": 1, "y1": 0, "x2": 1, "x1": 1}

    # Build 101 scenarios: col 0 = OK, col 2*i+1 = wire i stuck-at-0, col 2*i+2 = wire i stuck-at-1
    scenarios: list[tuple[str, int] | None] = [None]
    for w, _, _ in FIG34_GATES:
        scenarios.append((w, 0))
        scenarios.append((w, 1))

    sim_cols = [eval_circuit(FIG34_GATES, inp, f) for f in scenarios]
    sim_rows = {
        w: "".join(str(col[w]) for col in sim_cols) for w, _, _ in FIG34_GATES
    }

    # Compare against printed Table 1
    printed_rows = {}
    with open(printed_table1_path, encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            printed_rows[r["wire"]] = r["bits_101"]

    mismatches = []
    for r_idx, (w, _, _) in enumerate(FIG34_GATES):
        p_bits = printed_rows[w]
        s_bits = sim_rows[w]
        assert len(p_bits) == 101 and len(s_bits) == 101
        for c_idx in range(101):
            if p_bits[c_idx] != s_bits[c_idx]:
                mismatches.append((r_idx, w, c_idx, p_bits[c_idx], s_bits[c_idx]))

    # C2 checks at (11, 110)
    ok_out = tuple(sim_cols[0][o] for o in FIG34_OUTPUTS)
    assert ok_out == (1, 0, 0, 1, 0)  # 18 = 3 * 6
    detected_at_27 = []
    active_at_27 = []  # faults where wire's stuck value differs from OK
    for c_idx in range(1, 101):
        w, val = scenarios[c_idx]
        if sim_cols[0][w] != val:
            active_at_27.append((w, val))
        out = tuple(sim_cols[c_idx][o] for o in FIG34_OUTPUTS)
        if out != ok_out:
            detected_at_27.append((w, val))

    q1_detected = ("q", 1) in detected_at_27
    x12_0_detected = ("x1^2", 0) in detected_at_27
    # Check active faults NOT detected at (11,110)
    masked_at_27 = [fmt_fault(w, v) for (w, v) in active_at_27 if (w, v) not in detected_at_27]

    # Check simplified circuit (replace q <- s^c1, c2 <- p v q with c2 <- p v c1) across all 32 inputs
    simp_ok = True
    for idx in range(32):
        ip = pat_bits_fig34(idx)
        orig = eval_circuit(FIG34_GATES, ip)
        # Verify Fig 34 actually computes x * y
        x_val = (ip["x2"] << 1) | ip["x1"]
        y_val = (ip["y3"] << 2) | (ip["y2"] << 1) | ip["y1"]
        z_val = sum(orig[f"z{k}"] << (k - 1) for k in range(1, 6))
        assert z_val == x_val * y_val
        # Simplified c2 = p | c1
        c2_simp = orig["p"] | orig["c1"]
        z4_simp = orig["b3"] ^ c2_simp
        z5_simp = orig["b3"] & c2_simp
        if (orig["z5"], orig["z4"], orig["z3"], orig["z2"], orig["z1"]) != (
            z5_simp, z4_simp, orig["z3"], orig["z2"], orig["z1"]
        ):
            simp_ok = False

    return {
        "table1_total_bits": 50 * 101,
        "table1_mismatches": mismatches,
        "ok_output_at_27": "".join(map(str, ok_out)),
        "active_faults_at_27": len(active_at_27),
        "detected_faults_at_27": len(detected_at_27),
        "masked_active_faults_at_27": masked_at_27,
        "q_stuck_1_detected_at_27": q1_detected,
        "x1^2_stuck_0_detected_at_27": x12_0_detected,
        "simplified_circuit_equivalent_all_32": simp_ok,
    }


def verify_c3_fig34_all(out_dir: str) -> dict:
    # All 100 faults -> bitmask of detecting patterns (bit p set iff pattern p in 0..31 detects fault)
    faults: list[tuple[str, int]] = []
    for w, _, _ in FIG34_GATES:
        faults.append((w, 0))
        faults.append((w, 1))

    fault_masks: dict[tuple[str, int], int] = {}
    for f in faults:
        mask = 0
        for p in range(32):
            ip = pat_bits_fig34(p)
            ok = eval_circuit(FIG34_GATES, ip)
            bad = eval_circuit(FIG34_GATES, ip, f)
            if any(ok[o] != bad[o] for o in FIG34_OUTPUTS):
                mask |= 1 << p
        fault_masks[f] = mask

    undetectable = [fmt_fault(*f) for f, m in fault_masks.items() if m == 0]
    detectable_faults = [f for f, m in fault_masks.items() if m != 0]

    only_01111 = [fmt_fault(*f) for f, m in fault_masks.items() if m == (1 << 0b01111)]
    only_27_31 = [
        fmt_fault(*f) for f, m in fault_masks.items() if m == ((1 << 0b11011) | (1 << 0b11111))
    ]
    a2_2_bar_pats = [f"{p:05b}" for p in range(32) if (fault_masks[("a2^2", 0)] >> p) & 1]
    z5_bar_pats = [p for p in range(32) if (fault_masks[("z5", 0)] >> p) & 1]
    x2_2_1_pats = [p for p in range(32) if (fault_masks[("x2^2", 1)] >> p) & 1]

    # Write full 100-fault detection table
    with open(os.path.join(out_dir, "fig34-fault-matrix.tsv"), "w", encoding="utf-8") as fh:
        fh.write("fault_id\twire\tstuck_val\tknuth_label\tnum_patterns\tpattern_mask_hex\tpatterns_dec\tpatterns_bin\n")
        for idx, f in enumerate(faults):
            m = fault_masks[f]
            pats = [p for p in range(32) if (m >> p) & 1]
            fh.write(
                f"{idx}\t{f[0]}\t{f[1]}\t{fmt_fault(*f)}\t{len(pats)}\t0x{m:08x}\t"
                f"{','.join(map(str, pats))}\t{','.join(f'{p:05b}' for p in pats)}\n"
            )

    # Exact brute-force minimum covering sets over ALL C(32, k) for k=1..5 (zero solver!)
    # Deduplicate clause masks for speed (still exact: covering all unique masks <=> covering all 99 clauses)
    unique_masks = sorted(set(fault_masks[f] for f in detectable_faults))
    # Also verify with ALL 99 masks directly for every candidate found!
    all_99_masks = [fault_masks[f] for f in detectable_faults]

    covers_by_k: dict[int, list[tuple[int, ...]]] = {}
    for k in range(1, 6):
        found = []
        for comb in itertools.combinations(range(32), k):
            s_mask = 0
            for p in comb:
                s_mask |= 1 << p
            if all((s_mask & cm) != 0 for cm in unique_masks):
                # Re-verify against all 99 masks directly
                assert all((s_mask & cm) != 0 for cm in all_99_masks)
                found.append(comb)
        covers_by_k[k] = found

    m_star = {0b01111, 0b10111, 0b11011, 0b11101, 0b11110}
    min_covers = covers_by_k[5]
    overlaps = []
    with open(os.path.join(out_dir, "fig34-min-covers.tsv"), "w", encoding="utf-8") as fh:
        fh.write("cover_idx\tpatterns_dec\tpatterns_bin\toverlap_with_Mstar\tshared_with_Mstar\n")
        for i, comb in enumerate(min_covers, 1):
            shared = sorted(set(comb) & m_star)
            overlaps.append(len(shared))
            fh.write(
                f"{i}\t{','.join(map(str, comb))}\t{','.join(f'{p:05b}' for p in comb)}\t"
                f"{len(shared)}\t{','.join(f'{p:05b}' for p in shared)}\n"
            )

    return {
        "total_faults": len(faults),
        "detectable_faults": len(detectable_faults),
        "undetectable_faults": undetectable,
        "only_01111": only_01111,
        "only_11011_or_11111": only_27_31,
        "a2^2_stuck_0_patterns": a2_2_bar_pats,
        "z5_stuck_0_patterns_dec": z5_bar_pats,
        "x2^2_stuck_1_patterns_dec": x2_2_1_pats,
        "unique_clause_masks": len(unique_masks),
        "covers_count_k1_to_k5": {k: len(v) for k, v in covers_by_k.items()},
        "m_star_is_cover": tuple(sorted(m_star)) in min_covers,
        "min_overlap_with_m_star": min(overlaps),
        "overlap_histogram": {o: overlaps.count(o) for o in sorted(set(overlaps))},
        "min_covers_bin": [[f"{p:05b}" for p in c] for c in min_covers],
    }


def verify_c4_ex48(out_dir: str) -> dict:
    # Printed Answer 48 detections per pattern pqr in 000..111 (p=unbarred=1, ~p=barred=0)
    printed_ans48 = {
        "000": ["p", "q^1", "q^2", "r", "x", "y", "z"],
        "001": ["p", "q^1", "q^2", "~r", "x", "~y", "~z"],
        "010": ["p", "~q^1", "~q^2", "r", "~x", "~y", "z"],
        "011": ["p", "~q^1", "~q^2", "~r", "~x", "y", "~z"],
        "100": ["~p", "q^1", "q^2", "r", "~x", "y", "~z"],
        "101": ["~p", "q^1", "q^2", "~r", "~x", "~y", "z"],
        "110": ["~p", "~q^1", "~q^2", "r", "x", "~y", "~z"],
        "111": ["~p", "~q^1", "~q^2", "~r", "x", "y", "z"],
    }
    faults = [(w, v) for w, _, _ in EX48_GATES for v in (0, 1)]
    fault_masks = {f: 0 for f in faults}
    pattern_detections = {}
    mismatches = []

    with open(os.path.join(out_dir, "ex48-detections.tsv"), "w", encoding="utf-8") as fh:
        fh.write("pqr\tcomputed_faults\tprinted_ans48_faults\tagrees\n")
        for idx in range(8):
            pqr = f"{idx:03b}"
            ip = {"p": (idx >> 2) & 1, "q": (idx >> 1) & 1, "r": idx & 1}
            ok = eval_circuit(EX48_GATES, ip)
            det = []
            for f in faults:
                bad = eval_circuit(EX48_GATES, ip, f)
                if bad["z"] != ok["z"]:
                    det.append(fmt_fault(*f))
                    fault_masks[f] |= 1 << idx
            pattern_detections[pqr] = det
            agrees = set(det) == set(printed_ans48[pqr])
            if not agrees:
                mismatches.append((pqr, det, printed_ans48[pqr]))
            fh.write(f"{pqr}\t{','.join(det)}\t{','.join(printed_ans48[pqr])}\t{agrees}\n")

    undetectable = [fmt_fault(*f) for f, m in fault_masks.items() if m == 0]
    det_masks = [m for m in fault_masks.values() if m != 0]

    covers_by_k = {}
    for k in range(1, 5):
        found = []
        for comb in itertools.combinations(range(8), k):
            sm = sum(1 << p for p in comb)
            if all((sm & cm) != 0 for cm in det_masks):
                found.append(comb)
        covers_by_k[k] = found

    ex_cover = tuple(sorted([0b100, 0b010, 0b001]))
    return {
        "pattern_mismatches": mismatches,
        "undetectable_faults": undetectable,
        "detectable_faults": len(det_masks),
        "covers_count_k1_to_k4": {k: len(v) for k, v in covers_by_k.items()},
        "printed_example_100_010_001_valid": ex_cover in covers_by_k[3],
        "all_min_covers_bin": [[f"{p:03b}" for p in c] for c in covers_by_k[3]],
    }


def tseytin_clauses_gate(op: str, u: str, v: str, t: str) -> list[tuple[tuple[str, bool], ...]]:
    """Tseytin clauses from pf6a eq. (24). Literal (var, True)=var, (var, False)=~var."""
    if op == "AND":
        return [
            ((u, True), (t, False)),
            ((v, True), (t, False)),
            ((u, False), (v, False), (t, True)),
        ]
    elif op == "OR":
        return [
            ((u, False), (t, True)),
            ((v, False), (t, True)),
            ((u, True), (v, True), (t, False)),
        ]
    elif op == "XOR":
        return [
            ((u, False), (v, True), (t, True)),
            ((u, True), (v, False), (t, True)),
            ((u, True), (v, True), (t, False)),
            ((u, False), (v, False), (t, False)),
        ]
    raise ValueError(op)


def eval_cnf(clauses: list[tuple[tuple[str, bool], ...]], assign: dict[str, int]) -> bool:
    for cl in clauses:
        if not any((assign[v] == 1) == sign for v, sign in cl):
            return False
    return True


def verify_c5_larrabee(out_dir: str) -> dict:
    # Build Fig. 34 base 49 Tseytin clauses on the 20 non-fanout wire variables (eq. 23)
    # Note: in Knuth's Tseytin encoding, fanout wires share the same base variable name as their source
    base_map = {}
    for w, op, args in FIG34_GATES:
        if op == "BUF":
            base_map[w] = base_map[args[0]]
        else:
            base_map[w] = w

    base_clauses: list[tuple[tuple[str, bool], ...]] = []
    for w, op, args in FIG34_GATES:
        if op in ("AND", "OR", "XOR"):
            u, v = base_map[args[0]], base_map[args[1]]
            base_clauses.extend(tseytin_clauses_gate(op, u, v, w))
    assert len(base_clauses) == 49

    # Direct simulation ground truth for q=0 and x2^1=1
    direct_q0 = []
    direct_x21_1 = []
    for p in range(32):
        ip = pat_bits_fig34(p)
        ok = eval_circuit(FIG34_GATES, ip)
        if any(eval_circuit(FIG34_GATES, ip, ("q", 0))[o] != ok[o] for o in FIG34_OUTPUTS):
            direct_q0.append(p)
        if any(eval_circuit(FIG34_GATES, ip, ("x2^1", 1))[o] != ok[o] for o in FIG34_OUTPUTS):
            direct_x21_1.append(p)

    # --- C5a: Text p. 13 exact Larrabee clauses for "q stuck at 0" ---
    # Tarnished non-fanout wires: q, c2, z4, z5 (plus fanout branches c2^1, c2^2)
    q0_clauses = list(base_clauses)
    # Companion faulty circuit F'
    q0_clauses.append((("q'", False),))
    q0_clauses.extend(tseytin_clauses_gate("OR", "p", "q'", "c2'"))
    q0_clauses.extend(tseytin_clauses_gate("XOR", "b3", "c2'", "z4'"))
    q0_clauses.extend(tseytin_clauses_gate("AND", "b3", "c2'", "z5'"))
    # Larrabee active-path clauses verbatim from pf6a p. 13
    q0_sharps = ["q#", "c2#", "c2^1#", "c2^2#", "z4#", "z5#"]
    q0_larrabee = [
        (("q#", False), ("q", True), ("q'", True)),
        (("q#", False), ("q", False), ("q'", False)),
        (("q#", False), ("c2#", True)),
        (("c2#", False), ("c2", True), ("c2'", True)),
        (("c2#", False), ("c2", False), ("c2'", False)),
        (("c2#", False), ("c2^1#", True), ("c2^2#", True)),
        (("c2^1#", False), ("z4#", True)),
        (("z4#", False), ("z4", True), ("z4'", True)),
        (("z4#", False), ("z4", False), ("z4'", False)),
        (("c2^2#", False), ("z5#", True)),
        (("z5#", False), ("z5", True), ("z5'", True)),
        (("z5#", False), ("z5", False), ("z5'", False)),
        (("q#", True),),
        (("z4#", True), ("z5#", True)),
    ]
    q0_clauses.extend(q0_larrabee)

    # Exhaustive check over all 32 inputs x all 2^6 sharp assignments (base & primed values uniquely forced)
    sat_q0 = []
    for p in range(32):
        ip = pat_bits_fig34(p)
        ok = eval_circuit(FIG34_GATES, ip)
        bad = eval_circuit(FIG34_GATES, ip, ("q", 0))
        assign = {w: ok[w] for w in set(base_map.values())}
        for tw in ("q", "c2", "z4", "z5"):
            assign[f"{tw}'"] = bad[tw]
        # Verify base + companion clauses hold on this deterministic evaluation
        assert eval_cnf(q0_clauses[:-len(q0_larrabee)], assign)
        found = False
        for bits in itertools.product((0, 1), repeat=len(q0_sharps)):
            for sv, b in zip(q0_sharps, bits):
                assign[sv] = b
            if eval_cnf(q0_clauses, assign):
                found = True
                break
        if found:
            sat_q0.append(p)

    # --- C5b: Exercise/Answer 50 for "x2^1 stuck at 1" ---
    # Tarnished wires in Fig. 34 downstream of x2^1:
    # Fanout: x2^1 -> x2^3, x2^4
    # Gates: b2 <- x2^3 & y2^2; b3 <- x2^4 & y3^2; s <- a3^1 ^ b2^1; p <- a3^2 & b2^2;
    #        z3 <- s^1 ^ c1^1; q <- s^2 & c1^2; c2 <- p | q; z4 <- b3^1 ^ c2^1; z5 <- b3^2 & c2^2.
    # Primed variables in Ans 50 (10): x2' (representing faulty x2^1), b2', b3', s', p', q', z3', c2', z4', z5'.
    x21_primed = ["x2'", "b2'", "b3'", "s'", "p'", "q'", "z3'", "c2'", "z4'", "z5'"]
    x21_gate_sharps = ["b2#", "b3#", "s#", "p#", "q#", "z3#", "c2#", "z4#", "z5#"]  # 9 (x2# doesn't exist)
    x21_fanout_sharps = [
        "x2^1#", "x2^3#", "x2^4#",
        "b2^1#", "b2^2#",
        "b3^1#", "b3^2#",
        "s^1#", "s^2#",
        "c2^1#", "c2^2#",
    ]  # 11 fanout sharps

    x21_companion: list[tuple[tuple[str, bool], ...]] = [
        (("x2'", True),),
        (("x2", False),),  # Ans 50 unit clauses (x2') & (~x2) since x2^1=x2 must differ from x2'=1
    ]
    x21_companion.extend(tseytin_clauses_gate("AND", "x2'", "y2", "b2'"))
    x21_companion.extend(tseytin_clauses_gate("AND", "x2'", "y3", "b3'"))
    x21_companion.extend(tseytin_clauses_gate("XOR", "a3", "b2'", "s'"))
    x21_companion.extend(tseytin_clauses_gate("AND", "a3", "b2'", "p'"))
    x21_companion.extend(tseytin_clauses_gate("XOR", "s'", "c1", "z3'"))
    x21_companion.extend(tseytin_clauses_gate("AND", "s'", "c1", "q'"))
    x21_companion.extend(tseytin_clauses_gate("OR", "p'", "q'", "c2'"))
    x21_companion.extend(tseytin_clauses_gate("XOR", "b3'", "c2'", "z4'"))
    x21_companion.extend(tseytin_clauses_gate("AND", "b3'", "c2'", "z5'"))

    # Eq (25) for the 9 tarnished non-x2 wires: 18 clauses
    x21_eq25 = []
    for w in ("b2", "b3", "s", "p", "q", "z3", "c2", "z4", "z5"):
        x21_eq25.append(((f"{w}#", False), (w, True), (f"{w}'", True)))
        x21_eq25.append(((f"{w}#", False), (w, False), (f"{w}'", False)))
    assert len(x21_eq25) == 18

    # Eq (26) for the 5 tarnished fanout gates: 5 clauses
    x21_eq26 = [
        (("x2^1#", False), ("x2^3#", True), ("x2^4#", True)),
        (("b2#", False), ("b2^1#", True), ("b2^2#", True)),
        (("b3#", False), ("b3^1#", True), ("b3^2#", True)),
        (("s#", False), ("s^1#", True), ("s^2#", True)),
        (("c2#", False), ("c2^1#", True), ("c2^2#", True)),
    ]
    assert len(x21_eq26) == 5

    # Tarnished inputs to gates: 11 clauses
    x21_gate_prop = [
        (("x2^3#", False), ("b2#", True)),
        (("x2^4#", False), ("b3#", True)),
        (("b2^1#", False), ("s#", True)),
        (("b2^2#", False), ("p#", True)),
        (("s^1#", False), ("z3#", True)),
        (("s^2#", False), ("q#", True)),
        (("p#", False), ("c2#", True)),
        (("q#", False), ("c2#", True)),
        (("b3^1#", False), ("z4#", True)),
        (("c2^1#", False), ("z4#", True)),
        (("b3^2#", False), ("z5#", True)),
        (("c2^2#", False), ("z5#", True)),
    ]
    # WAIT A SECOND! COUNT x21_gate_prop! Let's check len(x21_gate_prop)!
    gate_prop_count = len(x21_gate_prop)

    def check_x21_cnf(end_clause: tuple[tuple[str, bool], ...]) -> list[int]:
        """Exact solver-free check via backwards/forwards reachability of sharp variables."""
        # For fixed input p, base and primed values are uniquely determined.
        # Eq (25) simply forbids w# = 1 whenever w == w' (i.e. w# must be 0 if ok[w]==bad[w]).
        # Remaining sharp clauses are Horn/positive-propagation from x2^1#=1 to end_clause!
        # Even simpler and 100% brute-force without any assumptions:
        # Once w# is fixed to 0 wherever ok[w]==bad[w], at most 20 sharp vars remain; we can
        # test all valid sharp assignments via exact recursive backtracking on the remaining sharp vars.
        all_cl = base_clauses + x21_companion + x21_eq25 + x21_eq26 + x21_gate_prop + [
            (("x2^1#", True),),
            end_clause,
        ]
        all_sharps = x21_gate_sharps + x21_fanout_sharps
        sat_pats = []
        for p in range(32):
            ip = pat_bits_fig34(p)
            ok = eval_circuit(FIG34_GATES, ip)
            bad = eval_circuit(FIG34_GATES, ip, ("x2^1", 1))
            base_assign = {w: ok[w] for w in set(base_map.values())}
            for w in ("b2", "b3", "s", "p", "q", "z3", "c2", "z4", "z5"):
                base_assign[f"{w}'"] = bad[w]
            base_assign["x2'"] = bad["x2^1"]  # = 1

            # Check non-sharp clauses first (includes unit (~x2) and (x2'))
            if not eval_cnf(base_clauses + x21_companion, base_assign):
                continue

            # Reduce sharp clauses under base_assign (pure unit elimination of forced-0 vars, then brute force)
            # Forced 0 from eq25 when ok[w] == bad[w]:
            forced: dict[str, int] = {"x2^1#": 1}
            for w in ("b2", "b3", "s", "p", "q", "z3", "c2", "z4", "z5"):
                if ok[w] == bad[w]:
                    forced[f"{w}#"] = 0
            free_sharps = [sv for sv in all_sharps if sv not in forced]
            # Exact backtracking on remaining sharp clauses (only ~10-15 free vars at most!)
            sharp_clauses = x21_eq25 + x21_eq26 + x21_gate_prop + [(("x2^1#", True),), end_clause]

            def bt(idx: int, cur: dict[str, int]) -> bool:
                # Quick partial-clause pruning (exact)
                for cl in sharp_clauses:
                    sat = False
                    undecided = False
                    for var, sign in cl:
                        if var in cur:
                            if (cur[var] == 1) == sign:
                                sat = True
                                break
                        else:
                            undecided = True
                    if not sat and not undecided:
                        return False
                if idx == len(free_sharps):
                    return eval_cnf(all_cl, cur)
                v = free_sharps[idx]
                cur[v] = 0
                if bt(idx + 1, cur):
                    return True
                cur[v] = 1
                if bt(idx + 1, cur):
                    return True
                del cur[v]
                return False

            cur_assign = dict(base_assign)
            cur_assign.update(forced)
            if bt(0, cur_assign):
                sat_pats.append(p)
        return sat_pats

    # Corrected end clause (z3# v z4# v z5#) vs draft printed (z3# v z4# v z5)
    sat_x21_corrected = check_x21_cnf((("z3#", True), ("z4#", True), ("z5#", True)))
    sat_x21_draft_literal = check_x21_cnf((("z3#", True), ("z4#", True), ("z5", True)))

    with open(os.path.join(out_dir, "larrabee-check.tsv"), "w", encoding="utf-8") as fh:
        fh.write("example\tdirect_sim_patterns\tlarrabee_sat_patterns\texact_match\n")
        fh.write(
            f"q_stuck_0\t{','.join(map(str, direct_q0))}\t{','.join(map(str, sat_q0))}\t{direct_q0 == sat_q0}\n"
        )
        fh.write(
            f"x2^1_stuck_1_corrected_z5#\t{','.join(map(str, direct_x21_1))}\t"
            f"{','.join(map(str, sat_x21_corrected))}\t{direct_x21_1 == sat_x21_corrected}\n"
        )
        fh.write(
            f"x2^1_stuck_1_draft_literal_z5\t{','.join(map(str, direct_x21_1))}\t"
            f"{','.join(map(str, sat_x21_draft_literal))}\t{direct_x21_1 == sat_x21_draft_literal}\n"
        )

    return {
        "base_tseytin_clauses": len(base_clauses),
        "q0_direct": direct_q0,
        "q0_larrabee_sat": sat_q0,
        "q0_exact_match": direct_q0 == sat_q0,
        "x21_gate_prop_clause_count": gate_prop_count,
        "x21_gate_prop_clauses": [f"~{cl[0][0]} v {cl[1][0]}" for cl in x21_gate_prop],
        "x21_direct": direct_x21_1,
        "x21_sat_with_z5_sharp": sat_x21_corrected,
        "x21_exact_match_with_z5_sharp": direct_x21_1 == sat_x21_corrected,
        "x21_sat_with_draft_literal_z5": sat_x21_draft_literal,
        "x21_exact_match_with_draft_literal_z5": direct_x21_1 == sat_x21_draft_literal,
    }


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit("usage: verify_m1.py PRINTED_TABLE1_TSV OUT_DIR")
    printed_t1, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    res = {
        "C1_C2": verify_c1_c2(printed_t1),
        "C3": verify_c3_fig34_all(out_dir),
        "C4": verify_c4_ex48(out_dir),
        "C5": verify_c5_larrabee(out_dir),
    }
    out_json = os.path.join(out_dir, "m1-summary.json")
    with open(out_json, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=2)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()

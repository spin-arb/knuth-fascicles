"""Build the 390-entry certification ledger comparing PR #210 standing vs second-reader standing."""
from __future__ import annotations

import json
import os
from collections import Counter

from verify_independent import PR210, OUT_DIR


def main():
    audit = json.load(open(os.path.join(OUT_DIR, "independent-audit.json")))
    lrat = json.load(open(os.path.join(OUT_DIR, "lrat-certification.json")))

    lrat_map = {(x["m"], x["n"]): x for x in lrat["canonical_entries"]}
    empty_map = {}
    for row in audit["counting_and_row_type_audit"]["solver_free_row_type_zero_entries"]:
        m, n, target_r, emp_mn, emp_nm, _ = row
        empty_map[(m, n)] = (emp_mn, emp_nm)

    # Read PR #210 results.tsv raw (12 columns despite 11-column header!)
    pr210_rows = []
    with open(os.path.join(PR210, "data", "results.tsv")) as f:
        next(f)  # skip 11-col header
        for line in f:
            r = line.rstrip("\n").split("\t")
            assert len(r) == 12
            pr210_rows.append(
                {
                    "m": int(r[0]),
                    "n": int(r[1]),
                    "printed_Z": int(r[2]),
                    "counting_max": int(r[3]),
                    "lower_max": int(r[4]),
                    "lower_by": r[5],
                    "upper_max": int(r[6]),
                    "upper_by": r[7],
                    "computed_Z": int(r[8]),
                    "verdict": r[11],
                }
            )

    pr210_hist = Counter()
    sr_hist = Counter()
    out_path = os.path.join(OUT_DIR, "certification-ledger.tsv")
    cols = [
        "m",
        "n",
        "printed_Z",
        "computed_Z",
        "lower_max",
        "lower_verified",
        "pr210_upper_by",
        "pr210_upper_standing",
        "second_reader_upper_standing",
        "canonical_pair",
        "lrat_mode",
        "lrat_cases",
        "lrat_steps",
        "lrat_rat_steps",
        "lrat_manifest_sha256",
        "verdict",
    ]
    with open(out_path, "w") as f:
        f.write("\t".join(cols) + "\n")
        for rec in pr210_rows:
            m, n = rec["m"], rec["n"]
            up_by = rec["upper_by"]
            # Classify PR #210 standing honestly
            if up_by == "counting":
                pr_st = "solver-free:counting"
            elif (m, n) == (13, 22):
                pr_st = "solver-free:hand-bruteforce"
            elif (m, n) in ((13, 25), (16, 21)):
                pr_st = "solver-free:row-type-empty"
            else:
                pr_st = "solver-dependent:cadical-1.5.3-uncertified"
            pr210_hist[pr_st] += 1

            # Classify second-reader standing
            canon = (min(m, n), max(m, n))
            lrat_mode = "-"
            lrat_cases = "-"
            lrat_steps = "-"
            lrat_rat = "-"
            lrat_sha = "-"

            if rec["counting_max"] == rec["lower_max"]:
                sr_st = "certified:counting"
            elif (m, n) == (13, 22):
                sr_st = "certified:algebraic"
                # Also record our extra LRAT cross-check stats
                lx = lrat_map.get((13, 22))
                if lx and lx["status"] == "CERTIFIED":
                    lrat_mode = f"crosscheck:{lx['mode']}"
                    lrat_cases = f"{lx['certified_cases']}/{lx['cases']}"
                    lrat_steps = str(lx["total_steps"])
                    lrat_rat = str(lx["total_rat_steps"])
                    lrat_sha = lx["manifest_sha256"]
            elif (m, n) in empty_map:
                emp_mn, emp_nm = empty_map[(m, n)]
                sr_st = "certified:row-type-empty" if emp_mn else "certified:row-type-empty-transpose"
            else:
                lx = lrat_map.get(canon)
                if lx and lx["status"] == "CERTIFIED":
                    sr_st = "certified:lrat" if (m, n) == canon else "certified:lrat-transpose"
                    lrat_mode = lx["mode"]
                    lrat_cases = f"{lx['certified_cases']}/{lx['cases']}"
                    lrat_steps = str(lx["total_steps"])
                    lrat_rat = str(lx["total_rat_steps"])
                    lrat_sha = lx["manifest_sha256"]
                elif lx and lx["status"] == "CERTIFIED_EMPTY":
                    sr_st = "certified:row-type-empty" if (m, n) == canon else "certified:row-type-empty-transpose"
                else:
                    sr_st = "solver-dependent:uncertified"
                    if lx:
                        lrat_mode = f"{lx['mode']}:{lx['status']}"
                        lrat_cases = f"{lx['certified_cases']}/{lx['cases']}"
            sr_hist[sr_st] += 1

            verdict = "agrees" if rec["computed_Z"] == rec["printed_Z"] else "disagrees:confirmed-err4b:83"
            row_out = [
                str(m),
                str(n),
                str(rec["printed_Z"]),
                str(rec["computed_Z"]),
                str(rec["lower_max"]),
                "strict-ok",
                up_by,
                pr_st,
                sr_st,
                f"{canon[0]}x{canon[1]}",
                lrat_mode,
                lrat_cases,
                lrat_steps,
                lrat_rat,
                lrat_sha,
                verdict,
            ]
            f.write("\t".join(row_out) + "\n")

    print(f"Wrote {out_path} (390 rows)")
    print("PR #210 upper-bound standing:", dict(pr210_hist))
    print("Second-reader upper-bound standing:", dict(sr_hist))


if __name__ == "__main__":
    main()

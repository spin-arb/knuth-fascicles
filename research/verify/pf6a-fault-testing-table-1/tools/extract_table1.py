#!/usr/bin/env python3
"""Extract the 50 x 101 printed bit matrix of pf6a Table 1 (p. 11) directly from fasc6a.ps.gz.

In DVIPS PostScript (%%Page: 11 19), Knuth prints each row of Table 1 as 101 bits in font FG,
using 3-pass poor-man's-bold overstrikes for the two forced diagonal bits:
  <X> <Y> y(0)-24 b(0)<X+2> <Y+2> y(0)   and   <X'> <Y> y(1)g(1)<X'+2> <Y+2> y(1)
Parsing the PostScript page directly avoids any PDF-extraction pitch ambiguity.
"""
import gzip
import re
import sys

WIRES = [
    "x1", "x1^1", "x1^2", "x1^3", "x1^4",
    "x2", "x2^1", "x2^2", "x2^3", "x2^4",
    "y1", "y1^1", "y1^2",
    "y2", "y2^1", "y2^2",
    "y3", "y3^1", "y3^2",
    "z1",
    "a2", "a2^1", "a2^2",
    "a3", "a3^1", "a3^2",
    "b1", "b1^1", "b1^2",
    "b2", "b2^1", "b2^2",
    "b3", "b3^1", "b3^2",
    "z2",
    "c1", "c1^1", "c1^2",
    "s", "s^1", "s^2",
    "p",
    "z3",
    "q",
    "c2", "c2^1", "c2^2",
    "z4", "z5",
]


def extract_from_ps_gz(ps_gz_path: str) -> list[tuple[str, str]]:
    with gzip.open(ps_gz_path, "rt", encoding="latin1") as fh:
        ps = fh.read()
    i1 = ps.find("%%Page: 11 19")
    assert i1 != -1, "could not find %%Page: 11 19 in fasc6a.ps.gz"
    i2 = ps.find("%%Page: 12 20", i1)
    assert i2 != -1, "could not find %%Page: 12 20 in fasc6a.ps.gz"
    page = ps[i1:i2]

    # Isolate Table 1 body between the column header rule and the bottom rule before prose
    # Each row starts with its wire label followed by column 0 at x=287 y=<row_y> (digit)
    # Collapse newlines inside PS stream so regexes match cleanly
    flat = " ".join(page.splitlines())

    # Collapse poor-man's-bold triples for 0 and 1:
    # e.g. 3531 3310 y(0)-24 b(0)3533 3312 y(0) -> (0)
    # and  3564 3310 y(1)g(1)3566 3312 y(1)     -> (1)
    # Note: the first coordinate before y(0) may be preceded by optional spaces; preserve separator.
    pmb_pat = re.compile(
        r"-?\d+\s+-?\d+\s+y\(([01])\)(?:-24\s+b|g)\(\1\)-?\d+\s+-?\d+\s+y\(\1\)"
    )
    # Verify exact count of PMB pairs: 50 rows x 2 diagonal bits = 100 overstrikes
    pmb_matches = pmb_pat.findall(flat)
    assert len(pmb_matches) == 100, f"expected 100 PMB diagonal bits, got {len(pmb_matches)}"
    assert all(
        pmb_matches[2 * i] == "0" and pmb_matches[2 * i + 1] == "1" for i in range(50)
    ), "PMB diagonal bits must alternate 0, 1 on every row"

    cleaned = pmb_pat.sub(r" PMB(\1) ", flat)

    # Every Table 1 row starts its OK bit either at `287 <y> y(b)` or with a relative move into `FG(b)`
    row_starts = [
        (m.start(), m.group(1))
        for m in re.finditer(r"(?:287\s+-?\d+\s+y|(?:\d+\s+b|p|o)\s+FG)\(([01])\)", cleaned)
    ]
    assert len(row_starts) == 50, f"expected 50 rows, got {len(row_starts)}"

    # Stop last row at the bottom horizontal rule `p -35 3455 V`
    end_table = cleaned.find("3455 V", row_starts[-1][0])
    assert end_table != -1

    out = []
    for r_idx in range(50):
        start_pos = row_starts[r_idx][0]
        # Slice until the start of the next row's label (just before next wire's FO/y, or next 287)
        # Better: bits in row r_idx appear continuously from `287 <y> y(b0)` until the first
        # font switch (`FO`, `FE`, `FG`? No, font stays `FG` during all 101 bits, then switches to
        # `FO` or `FE` or `-35 3455 V` at the start of the next row!)
        next_limit = row_starts[r_idx + 1][0] if r_idx + 1 < 50 else end_table
        chunk = cleaned[start_pos:next_limit]
        # Truncate chunk at the next row's left-column label (which starts with `-30 <y>` or `FO` or `FE`)
        m_end = re.search(r"(?:\bFO\b|\bFE\b|-30\s+\d+\s+y|-35\s+3455\s+V)", chunk)
        if m_end:
            chunk = chunk[: m_end.start()]
        bits = "".join(re.findall(r"\(([01])\)", chunk))
        assert len(bits) == 101, f"row {r_idx} ({WIRES[r_idx]}): expected 101 bits, got {len(bits)}"
        # Sanity check diagonal forced bits
        assert bits[2 * r_idx + 1] == "0" and bits[2 * r_idx + 2] == "1", (
            f"row {r_idx} ({WIRES[r_idx]}): diagonal mismatch"
        )
        out.append((WIRES[r_idx], bits))
    return out


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit("usage: extract_table1.py FASC6A_PS_GZ OUT_TSV")
    rows = extract_from_ps_gz(sys.argv[1])
    with open(sys.argv[2], "w", encoding="utf-8") as fh:
        fh.write("row\twire\tbits_101\n")
        for idx, (wire, bits) in enumerate(rows):
            fh.write(f"{idx}\t{wire}\t{bits}\n")
    print(f"extracted {len(rows)} rows x 101 bits ({len(rows)*101} bits) directly from PostScript -> {sys.argv[2]}")


if __name__ == "__main__":
    main()

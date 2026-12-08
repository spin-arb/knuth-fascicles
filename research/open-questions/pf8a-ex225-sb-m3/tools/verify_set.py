"""Check that a bump set gives a Hamiltonian cycle of SB(m, n).

usage: python3 -I verify_set.py M N FILE
FILE lists the (n-1)-tuples alpha (one per line, digits most significant first, m <= 10) at
which every vertex x.alpha takes the bump arc x.alpha -> alpha.(x+1 mod m); all other vertices
take the save arc x.alpha -> alpha.x. Walks from 0...0 and requires m^n distinct vertices and a
return to 0...0 after exactly m^n steps. Independent of how the set was found."""
import sys

def main():
    m, n, path = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    P = m ** (n - 1)
    N = P * m
    bump = bytearray(P)
    for line in open(path):
        line = line.strip()
        if line:
            assert len(line) == n - 1 and all(int(c) < m for c in line), line
            bump[int(line, m)] = 1
    seen = bytearray(N)
    x, steps = 0, 0
    while True:
        seen[x] = 1
        x1, al = divmod(x, P)
        x = al * m + ((x1 + 1) % m if bump[al] else x1)
        steps += 1
        if x == 0 or steps > N:
            break
    ok = steps == N and x == 0 and all(seen)
    print(f"m={m}\tn={n}\tbumps={sum(bump)}\thamiltonian={int(ok)}")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())

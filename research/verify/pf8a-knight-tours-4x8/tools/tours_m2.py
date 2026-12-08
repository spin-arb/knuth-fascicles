"""M2: independent enumeration of 4x8 knight's tours (Python).
Different method from M1: cells as (row, col) pairs, moves from |dr|*|dc| == 2,
DFS with dead-end pruning (an unvisited cell with no unvisited neighbour other
than the current cell can only be the final cell; at most one may exist), and
cycle count of k -> t_k by union-find. Run per starting cell; argv: cells."""
import sys
from multiprocessing import Pool
R, C = 4, 8
CELLS = [(r, c) for r in range(R) for c in range(C)]
IDX = {rc: i for i, rc in enumerate(CELLS)}
NB = [[IDX[(r2, c2)] for (r2, c2) in CELLS if abs(r - r2) * abs(c - c2) == 2] for (r, c) in CELLS]

def ncycles(t):
    parent = list(range(len(t)))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for k, v in enumerate(t):
        a, b = find(k), find(v)
        if a != b:
            parent[a] = b
    return len({find(x) for x in range(len(t))})

def run(start):
    count = closed = 0
    hist = {}
    best = (0, [])
    visited = [False] * 32
    free = [len(n) for n in NB]  # unvisited-neighbour counts
    t = []
    def visit(v):
        visited[v] = True
        t.append(v)
        for w in NB[v]:
            free[w] -= 1
    def unvisit(v):
        visited[v] = False
        t.pop()
        for w in NB[v]:
            free[w] += 1
    def dfs(v):
        nonlocal count, closed, best
        if len(t) == 32:
            count += 1
            if t[0] in NB[v]:
                closed += 1
            k = ncycles(t)
            hist[k] = hist.get(k, 0) + 1
            if k > best[0]:
                best = (k, [list(t)])
            elif k == best[0]:
                best[1].append(list(t))
            return
        # dead-end pruning: unvisited cells (other than next) with free==0 are unreachable
        for w in NB[v]:
            if visited[w]:
                continue
            visit(w)
            ok = True
            stuck = 0
            if len(t) < 32:
                for u in range(32):
                    if not visited[u]:
                        # neighbours of u that are unvisited, plus w itself as an entry
                        entries = free[u] + (1 if u in NB[w] else 0)
                        if entries == 0:
                            ok = False; break
                        if entries == 1 and u not in NB[w]:
                            stuck += 1
                            if stuck > 1:
                                ok = False; break
            if ok:
                dfs(w)
            unvisit(w)
    visit(start)
    dfs(start)
    return start, count, closed, hist, best

if __name__ == "__main__":
    starts = [int(a) for a in sys.argv[1:]] or list(range(32))
    with Pool(4) as p:
        for s, n, cl, hist, best in p.imap(run, starts):
            print(f"start\t{s}\t{CELLS[s]}\ttours\t{n}\tclosed\t{cl}\thist\t{sorted(hist.items())}\tbest\t{best[0]}\t{best[1]}", flush=True)

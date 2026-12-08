#!/usr/bin/env python3
"""Count connected n-element subsets of the n x n grid (rook adjacency), n = 1..6, to check pf5b answer 76."""
import itertools
def count(n):
    cells=[(i,j) for i in range(n) for j in range(n)]
    idx={c:k for k,c in enumerate(cells)}
    nb=[[idx[(i+di,j+dj)] for di,dj in((1,0),(-1,0),(0,1),(0,-1)) if (i+di,j+dj) in idx] for (i,j) in cells]
    # Redelmeier-style enumeration of connected sets of size n
    tot=0
    N=len(cells)
    for v in range(N):
        def rec(S,untried,forb,):
            nonlocal tot
            if len(S)==n: tot+=1; return
            untried=list(untried)
            while untried:
                u=untried.pop()
                S2=S|{u}
                newf=set(forb)|{u}
                add=[w for w in nb[u] if w>v and w not in forb and w not in S and w not in untried]
                rec(S2,untried+add,newf|set(add))
                forb=newf
        rec({v},[w for w in nb[v] if w>v],set([v])|{w for w in nb[v] if w>v})
    return tot
print([count(n) for n in range(1,7)])

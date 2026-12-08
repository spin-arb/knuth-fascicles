"""Component structure of words(n,0,0,0) from sgb-words.txt (pf0a pp.10, 16)."""
import sys
from collections import defaultdict, Counter
W=[w.strip() for w in open(sys.argv[1]) if w.strip()]
print('words',len(W),'first',W[0],'last',W[-1],'ranks 1000..5000',[W[i-1] for i in (1000,2000,3000,4000,5000)])
def comps(n):
    ws=W[:n]; idx={w:i for i,w in enumerate(ws)}; b=defaultdict(list)
    for i,w in enumerate(ws):
        for p in range(5): b[w[:p]+'_'+w[p+1:]].append(i)
    par=list(range(n))
    def f(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for g in b.values():
        for x in g[1:]: par[f(x)]=f(g[0])
    sz=Counter(f(i) for i in range(n)); return Counter(sz.values()), max(sz.values()), len(sz)
c,big,k=comps(5757); print('5757: singletons',c[1],'order-2',c[2],'giant',big)
print('giants n=5000..1000',[comps(n)[1] for n in (5000,4000,3000,2000,1000)])
c,big,k=comps(500); print('500: components',k,'largest',big)

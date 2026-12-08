"""Algorithm 7H (pf0a p.30) as printed, steps H1-H4, checked against Erdos-Gallai."""
import itertools, sys
def alg_h(deg):
    d=[None]+list(deg)+[0]; n0=len(deg); edges=[]
    if not deg or deg[0]==0: return edges
    c=[None]*(d[1]+2)
    k=d[1]; j=0
    while k>0:
        j+=1
        while k>d[j+1]:
            c[k]=j; k-=1
    while True:
        n=c[1]
        if n==0: return edges
        if d[1]>=n>0: return None
        i=1; t=d[1]; r=c[t]
        for j in range(d[n],0,-1):
            c[j]-=1; k=c[t]
            edges.append((k,n)); d[k]-=1; c[t]=k-1
            if k==i:
                i=r+1; t=d[i]; r=c[t] if t>0 else 0
        # loop back to H2
def erdos_gallai(ds):
    if sum(ds)%2: return False
    n=len(ds)
    for k in range(1,n+1):
        if sum(ds[:k])>k*(k-1)+sum(min(x,k) for x in ds[k:]): return False
    return True
def check(ds,E):
    from collections import Counter
    cnt=Counter(); s=set()
    for u,v in E:
        if u==v or (min(u,v),max(u,v)) in s: return False
        s.add((min(u,v),max(u,v))); cnt[u]+=1; cnt[v]+=1
    return all(cnt[k+1]==ds[k] for k in range(len(ds)))
if __name__=='__main__':
    print('example 55544322 edges:', alg_h([5,5,5,4,4,3,2,2]))
    bad=0; tot=0; good=0
    for n in range(1,10):
        for ds in itertools.combinations_with_replacement(range(n-1,-1,-1),n):
            ds=list(ds)
            if ds[0]==0: continue
            tot+=1; E=alg_h(ds); g=erdos_gallai(ds)
            if (E is not None)!=g or (E is not None and not check(ds,E)): bad+=1; print('MISMATCH',ds,E,g)
            good+= E is not None
    print('sequences', tot, 'graphical', good, 'mismatches', bad)

"""Recompute printed numbers of pf0a (Section 7 draft) used in the concept records."""
import itertools, sys
from itertools import permutations, combinations
out=[]
def rep(label, got, printed): out.append(f"{'AGREE' if got==printed else 'DIFFER'}\t{label}\tcomputed={got}\tprinted={printed}")

# Langford pairings L_n (counted up to reversal), p.2
def langford(n):
    N=2*n; cnt=0; seq=[0]*N
    def rec(k):
        nonlocal cnt
        if k==0: cnt+=1; return
        for i in range(N-k-1):
            if seq[i]==0 and seq[i+k+1]==0:
                seq[i]=seq[i+k+1]=k; rec(k-1); seq[i]=seq[i+k+1]=0
    rec(n); return cnt//2
for n,v in [(3,1),(4,1),(5,0),(6,0),(7,26),(8,150),(11,17792)]:
    rep(f"Langford L_{n} (p.2)", langford(n), v)

# Paige-Tompkins square L (6), transversals and unique mate (7), pp.6-7
L=["0123456789","1832547690","2956308471","3709861524","4675290813","5094783162","6547132908","7418029356","8360915247","9281674035"]
L=[[int(c) for c in r] for r in L]
trans=[]
def tr(r,used_c,used_v,cur):
    if r==10: trans.append(tuple(cur)); return
    for c in range(10):
        if not used_c>>c&1 and not used_v>>L[r][c]&1:
            cur.append(c); tr(r+1,used_c|1<<c,used_v|1<<L[r][c],cur); cur.pop()
tr(0,0,0,[])
rep("transversals of L (p.6)", len(trans), 808)
byk=[sum(1 for t in trans if L[0][t[0]]==k or False) for k in range(10)]
# per value k in leftmost column: transversal containing L[r][0]=k means t[r]==0 for row r with L[r][0]==k
byk=[sum(1 for t in trans if t[k]==0) for k in range(10)]
rep("transversals through leftmost-column k, k=0..9 (p.6)", tuple(byk), (79,96,76,87,70,84,83,75,95,63))
rep("example transversal 0859734216 is one (p.6)", any(''.join(str(L[r][t[r]]) for r in range(10))=='0859734216' and t==tuple(range(10)) for t in trans) or ('0859734216' in [''.join(str(L[t.index(c)][c]) for c in range(10)) for t in trans]), True)
# exact cover: 10 disjoint transversals
cells=[frozenset((r,t[r]) for r in range(10)) for t in trans]
sols=[]
def ec(chosen,covered,k):
    if k==10: sols.append(list(chosen)); return
    # cover cell (k? ) choose transversal containing row-0 cell with smallest uncovered column
    c=next(c for c in range(10) if (0,c) not in covered)
    for i,s in enumerate(cells):
        if (0,c) in s and not (s&covered):
            chosen.append(i); ec(chosen,covered|s,k+1); chosen.pop()
ec([],frozenset(),0)
rep("orthogonal mates of L (p.7)", len(sols), 1)
M=[[None]*10 for _ in range(10)]
for i in sols[0]:
    t=trans[i]; v=L[0][t[0]]  # value placed in M along this transversal: the row index of M's first column? M's row r begins with r
    for r in range(10): M[r][t[r]]=None
# M is determined by: the transversal through cell (k,0) carries value k in M
for i in sols[0]:
    t=trans[i]; k=next(r for r in range(10) if t[r]==0)
    for r in range(10): M[r][t[r]]=k
Mp=["0285947361","1749365028","2564870193","3690458217","4817536902","5178029436","6902713845","7351204689","8023691754","9436182570"]
rep("the mate M as printed in (7) (p.7)", [''.join(map(str,r)) for r in M], Mp)

# Theorem B and Algorithm B (pp.17, 22-23): all graphs on <=6 vertices
def alg_b(n,adj):
    # SGB arc lists: ARCS(v) lists neighbours; follow steps B1-B8
    color=[-1]*n; link=[None]*n
    w=n
    while True:
        if w==0: return color
        w-=1
        if color[w]>=0: continue
        color[w]=0; link[w]=None; s=w
        while s is not None:
            u=s; s=link[s]
            for v in adj[u]:
                if color[v]<0: color[v]=1-color[u]; link[v]=s; s=v
                elif color[v]==color[u]: return None
def has_odd_cycle(n,E):
    # brute force: odd closed cycle exists iff some vertex subset induces a cycle of odd length; use BFS parity instead independent: search simple cycles
    adj={v:set() for v in range(n)}
    for u,v in E: adj[u].add(v); adj[v].add(u)
    def dfs(start,cur,path):
        for x in adj[cur]:
            if x==start and len(path)>=3 and len(path)%2==1: return True
            if x not in path and x>start:
                if dfs(start,x,path|{x}): return True
        return False
    return any(dfs(s,s,{s}) for s in range(n))
mism=0; ng=0
for n in range(1,7):
    pairs=list(combinations(range(n),2))
    for mask in range(1<<len(pairs)):
        E=[p for i,p in enumerate(pairs) if mask>>i&1]; adj=[[] for _ in range(n)]
        for u,v in E: adj[u].append(v); adj[v].append(u)
        col=alg_b(n,adj); ng+=1
        if (col is None)!=has_odd_cycle(n,E): mism+=1
        if col is not None and any(col[u]==col[v] for u,v in E): mism+=1
rep(f"Algorithm B success == no odd cycle (Theorem B), all {ng} labelled graphs n<=6", mism, 0)

# Fig. 2 numbers p.14-15: P5 C5 K5 3-cube Petersen
def graph(name):
    if name=='P5': return 5,[(i,i+1) for i in range(4)]
    if name=='C5': return 5,[(i,(i+1)%5) for i in range(5)]
    if name=='K5': return 5,list(combinations(range(5),2))
    if name=='cube': return 8,[(u,v) for u in range(8) for v in range(u+1,8) if bin(u^v).count('1')==1]
    if name=='Pet':
        vs=list(combinations(range(5),2)); return 10,[(i,j) for i in range(10) for j in range(i+1,10) if not set(vs[i])&set(vs[j])]
def girth(n,E):
    adj={v:set() for v in range(n)}
    for u,v in E: adj[u].add(v); adj[v].add(u)
    best=10**9
    from collections import deque
    for s in range(n):
        dist={s:0}; par={s:None}; q=deque([s])
        while q:
            x=q.popleft()
            for y in adj[x]:
                if y not in dist: dist[y]=dist[x]+1; par[y]=x; q.append(y)
                elif par[x]!=y: best=min(best,dist[x]+dist[y]+1)
    return best if best<10**9 else 'inf'
def auts(n,E):
    S=set(frozenset(e) for e in E)
    return sum(1 for p in permutations(range(n)) if all(frozenset((p[u],p[v])) in S for u,v in E))
res=[(graph(g)[0],len(graph(g)[1]),girth(*graph(g))) for g in ['P5','C5','K5','cube','Pet']]
rep("Fig.2 (n, edges, girth) for P5,C5,K5,3-cube,Petersen (pp.14-15)", res, [(5,4,'inf'),(5,5,5),(5,10,3),(8,12,4),(10,15,5)])
rep("automorphisms of 3-cube, Petersen (p.15)", (auts(*graph('cube')),auts(*graph('Pet'))), (48,120))

# walks in multigraph (26), p.20
A=[[2,1,0],[1,0,2],[0,2,4]]
mm=lambda X,Y:[[sum(X[i][k]*Y[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
A2=mm(A,A); A3=mm(A2,A)
rep("A^2 for multigraph (26) (p.20)", A2, [[5,2,2],[2,5,8],[2,8,20]])
rep("A^3 for multigraph (26) (p.20)", A3, [[12,9,12],[9,18,42],[12,42,96]])
mats=set(tuple(tuple(A[p[i]][p[j]] for j in range(3)) for i in range(3)) for p in permutations(range(3)))
rep("distinct adjacency matrices of (26) under relabelling (p.20)", len(mats), 6)

# line graph of K_n regular of degree 2n-4 (p.26)
for n in range(3,8):
    V=list(combinations(range(n),2))
    degs={sum(1 for f in V if f!=e and set(e)&set(f)) for e in V}
    rep(f"L(K_{n}) degree set (p.26)", degs, {2*n-4})

# hypergraph (56)-(58) p.32-33
verts=[v for v in range(1,8)]; edges=[b for b in range(1,8)]
inc=lambda v,b: bin(v&b).count('1')%2==0
H={b:[v for v in verts if inc(v,b)] for b in edges}
rep("edge [001] = {010,100,110} (p.32)", sorted(format(v,'03b') for v in H[1]), ['010','100','110'])
rep("hypergraph (56) 3-uniform and 3-regular", (set(len(H[b]) for b in edges), set(sum(v in H[b] for b in edges) for v in verts)), ({3},{3}))
# cycles of length 3 in hypergraph = cycles of length 6 in incidence bigraph
cyc=set()
for e1,e2,e3 in permutations(edges,3):
    for v1 in H[e1]:
        for v2 in H[e2]:
            for v3 in H[e3]:
                if len({v1,v2,v3})==3 and v1 in H[e2] and v2 in H[e3] and v3 in H[e1]:
                    cyc.add(frozenset([(v1,e1),(v1,e2),(v2,e2),(v2,e3),(v3,e3),(v3,e1)]))
rep("cycles of length 3 in hypergraph (56) (p.33)", len(cyc), 28)

# products: k-cube via Cartesian product of K2; direct/strong/odd adjacency rules (p.28) for k=3 random small graphs
import random
random.seed(1)
def rnd(n): return {frozenset(p) for p in combinations(range(n),2) if random.random()<0.5}
Gs=[(3,rnd(3)),(3,rnd(3)),(4,rnd(4))]
def adjg(G,u,v): return frozenset((u,v)) in G[1]
def binprod(G,H,kind):
    (m,E),(n,F)=G,H; V=[(u,v) for u in range(m) for v in range(n)]; idx={x:i for i,x in enumerate(V)}
    out=set()
    for (u,v),(u2,v2) in combinations(V,2):
        a=frozenset((u,u2)) in E; b=frozenset((v,v2)) in F
        if kind=='cart': ok=(a and v==v2) or (u==u2 and b)
        if kind=='direct': ok=a and b
        if kind=='strong': ok=(a and v==v2) or (u==u2 and b) or (a and b)
        if kind=='odd': ok=a!=b
        if ok: out.add(frozenset((idx[(u,v)],idx[(u2,v2)])))
    return (m*n,out),V
def triple_rule(kind):
    # compare ((G1 x G2) x G3) with the a/b rule of p.28
    P12,V12=binprod(Gs[0],Gs[1],kind); P,V=binprod(P12,Gs[2],kind)
    bad=0
    for i,j in combinations(range(P[0]),2):
        (x,w),(x2,w2)=V[i],V[j]; t=V12[x]+(w,); t2=V12[x2]+(w2,)
        a=sum(frozenset((t[q],t2[q])) in Gs[q][1] for q in range(3)); b=sum(t[q]==t2[q] for q in range(3))
        rule={'cart':a==1 and b==2,'direct':a==3 and b==0,'strong':a+b==3 and a>0,'odd':a%2==1}[kind]
        if rule!=(frozenset((i,j)) in P[1]): bad+=1
    return bad
for kind in ['cart','direct','strong','odd']:
    rep(f"k=3 product adjacency rule '{kind}' (p.28) vs iterated binary product", triple_rule(kind), 0)

print('\n'.join(out))
print('agree', sum(l.startswith('AGREE') for l in out), 'of', len(out))

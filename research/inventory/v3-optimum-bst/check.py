"""Independent finite oracle: enumerate tree depths, then compare interval DPs."""
from functools import cache
from itertools import product
import json

@cache
def depths(n):
    if n == 0:
        return ((),)
    result=[]
    for r in range(n):
        for left in depths(r):
            for right in depths(n-r-1):
                result.append(tuple(x+1 for x in left)+(1,)+tuple(x+1 for x in right))
    return tuple(result)

def dp(w, fast=False):
    n=len(w); costs={}; roots={}; prefix=[0]
    for x in w: prefix.append(prefix[-1]+x)
    for i in range(n+1): costs[i,i-1]=0
    trials=0
    for length in range(1,n+1):
        for i in range(n-length+1):
            j=i+length-1
            lo,hi=(i,j) if length==1 or not fast else (roots[i,j-1],roots[i+1,j])
            best=None
            for r in range(lo,hi+1):
                trials+=1
                value=costs[i,r-1]+costs[r+1,j]+prefix[j+1]-prefix[i]
                if best is None or value<=best: best=value; root=r
            costs[i,j]=best; roots[i,j]=root
    return costs,roots,trials

cases=0; tree_scores=0; interval_checks=0; quadrangle_checks=0
for n in range(7):
    for w in product(range(3),repeat=n):
        c,r,t=dp(w); fc,fr,ft=dp(w,True)
        assert c==fc and r==fr
        scores=[sum(a*b for a,b in zip(w,d)) for d in depths(n)]
        assert c[0,n-1]==min(scores)
        # Hamilton's chain statement on this finite successful-search grid.
        chain_scores=[sum(a*b for a,b in zip(w,d)) for d in depths(n) if sorted(d)==list(range(1,n+1))]
        assert max(scores)==max(chain_scores)
        for (i,j),root in r.items():
            if i<j: assert r[i,j-1]<=root<=r[i+1,j]
            interval_checks+=1
        for a in range(n):
            for b in range(a,n+1):
                for end in range(max(a,b-1),n):
                    for d in range(end,n):
                        assert c[a,end]+c[b,d] <= c[a,d]+c[b,end]
                        quadrangle_checks+=1
        # An independent endpoint recurrence for maximal chain cost.
        m={(i,i-1):0 for i in range(n+1)}
        for length in range(1,n+1):
            for i in range(n-length+1):
                j=i+length-1
                m[i,j]=sum(w[i:j+1])+max(m[i+1,j],m[i,j-1])
        assert m[0,n-1]==max(scores)
        cases+=1; tree_scores+=len(scores)
w=(4,3,4); c,r,t=dp(w)
assert c[0,2]==19 and r[0,2]==1
print(json.dumps({'domain':'n=0..6; all key weights in {0,1,2}; successful searches only','instances':cases,'enumerated_tree_scores':tree_scores,'interval_root_checks':interval_checks,'quadrangle_checks':quadrangle_checks,'checks':'cubic and restricted DP tables agree; exhaustive minimum agrees; largest-root monotonicity; extended quadrangle inequality; exhaustive maximum attained by a chain; chain endpoint recurrence agrees','example':{'weights':w,'minimum_cost':c[0,2],'root_1_based':r[0,2]+1},'scope':'Finite verification, not a proof of the root theorem or Hamilton theorem.'},indent=2))

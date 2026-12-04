"""Independent arithmetic checks, not a reconstruction of unobserved book text."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path

def online(xs):
    m=s=F(0)
    for k,x in enumerate(xs,1):
        old=m
        m += (x-m)/k
        s += (x-old)*(x-m)
        assert m == sum(xs[:k])/k
        assert s == sum((t-m)**2 for t in xs[:k])
    return len(xs),m,s

def merge(a,b):
    n,m,s=a; k,v,t=b
    d=v-m
    return n+k,m+d*k/(n+k),s+t+d*d*n*k/(n+k)

streams=0; prefixes=0; merges=0
for n in range(1,7):
    for tup in product((-2,0,3),repeat=n):
        xs=list(map(F,tup)); out=online(xs);streams+=1;prefixes+=n
        for split in range(1,n):
            assert merge(online(xs[:split]),online(xs[split:]))==out
            merges+=1
rounds=0
for b in (2,3,10):
    for p in (1,2,3):
        u=F(1,2)*F(b)**(1-p)
        vals=sorted({F(m)*F(b)**(e-p+1) for e in range(-2,3) for m in range(b**(p-1),b**p)})
        for lo,hi in zip(vals,vals[1:]):
            for j in range(9):
                x=lo+(hi-lo)*F(j,8)
                for r in (lo,hi):
                    if abs(x-r)==min(x-lo,hi-x):
                        assert abs(x-r)<=u*min(abs(x),abs(r))
                        rounds+=1
xs=[1e12+v for v in (1,2,3,4)]
m=s=0.0
for k,x in enumerate(xs,1):
    old=m;m+=(x-m)/k;s+=(x-old)*(x-m)
naive=sum(x*x for x in xs)-sum(xs)**2/len(xs)
result={'exact_streams':streams,'prefix_invariants':prefixes,'split_merges':merges,'nearest_round_cases':rounds,'float_example':{'xs':xs,'centered_sum_of_squares':s,'raw_moment_subtraction':naive,'exact_centered_sum_of_squares':5},'scope':'finite checks support algebra; not a proof of uniform floating-point accuracy'}
Path(__file__).with_name('check-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))

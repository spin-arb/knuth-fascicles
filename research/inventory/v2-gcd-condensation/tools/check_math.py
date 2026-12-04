"""Independent checks of the record's negative-magnitude gcd model and claims.

This is a mathematical model using Python exact integers, not a Java test or a
copy of Apache's implementation. Explicit signed-range assertions check the
operations whose representation behavior the records discuss.
"""
from math import gcd
from itertools import product

def twos(z):
    assert z != 0
    z=abs(z)
    return (z & -z).bit_length()-1

def model(p,q,w):
    low=-(1<<(w-1)); high=(1<<(w-1))-1
    assert low <= p <= high and low <= q <= high
    truth=gcd(p,q)
    a,b=-abs(p),-abs(q)
    if not a or not b:
        negative=a or b
    else:
        s=min(twos(a),twos(b))
        a//=1<<twos(a); b//=1<<twos(b)
        n=max(abs(p).bit_length(),abs(q).bit_length())
        iterations=0
        while a!=b:
            assert a<0 and b<0 and a%2 and b%2
            assert (1<<s)*gcd(a,b)==truth
            old_product=a*b
            d=a-b
            assert low <= d <= high and low <= -d <= high
            a,b=-abs(d),max(a,b)
            a//=1<<twos(a)
            iterations+=1
            assert 2*a*b < old_product
            assert iterations < 2*n
        negative=a*(1<<s)
    assert low <= negative <= 0
    assert -negative==truth
    overflow=negative==low
    assert overflow == ((p,q) in ((low,0),(0,low),(low,low)))
    return None if overflow else -negative

count=0
for p,q in product(range(-128,128),repeat=2):
    model(p,q,8); count+=1
for w in (32,64):
    low=-(1<<(w-1)); high=-low-1
    values=[low,low+1,low+2,-(1<<(w-2)),-3,-2,-1,0,1,2,3,1<<(w-2),high-1,high]
    for p,q in product(values,repeat=2):
        model(p,q,w); count+=1
for x,y in product(range(1,65,2),repeat=2):
    for i,j in product(range(4),repeat=2):
        assert gcd(x<<i,y<<j)==gcd(x,y)<<min(i,j)
assert model(1764,868,32)==28
assert gcd(1<<63,1<<62)==1<<62
print(f'{count} signed-input checks passed; 16384 two-adic identity checks passed; example passed')

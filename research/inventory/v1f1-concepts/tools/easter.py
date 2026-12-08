# Algorithm E (v1f1 p.49, exercise 1.3.2'-32) and the claims of answer 33 (p.111)
from collections import Counter
def easter(Y, trunc=False):
    G=Y%19+1; C=Y//100+1; X=3*C//4-12; Z=(8*C+5)//25-5; D=5*Y//4-X-10
    v=11*G+20+Z-X
    if trunc and v<0: E=-((-v)%30)   # remainder with the dividend's sign
    else: E=v%30
    if (E==25 and G>11) or E==24: E+=1
    N=44-E
    if N<21: N+=30
    N=N+7-((D+N)%7)
    return (N-31,'APRIL') if N>31 else (N,'MARCH')
assert easter(2026)==(5,'APRIL') and easter(2000)==(23,'APRIL') and easter(1950)==(9,'APRIL')
# answer 33: first year where a negative-remainder machine gives a wrong date
first=next(Y for Y in range(1583,10**6) if easter(Y,True)!=easter(Y))
print('first failure',first)
near=[Y for Y in range(1583,first) if (11*(Y%19+1)+20+((8*(Y//100+1)+5)//25-5)-(3*(Y//100+1)//4-12))<0]
print('years<first with negative E5 quantity:',near[:15], len(near))
print('10108+19k k=0..10 ->', [10108+19*k for k in range(11)])
# periodicity and frequencies (O'Beirne / Hill)
P=5700000
cnt=Counter(easter(Y) for Y in range(1583,1583+P))
same=all(easter(Y)==easter(Y+P) for Y in range(1583,1583+20000))
print('period check sample', same, 'sum', sum(cnt.values()))
mc=cnt.most_common(); print('most',mc[0],'least',mc[-1],'next least',mc[-2])
print('March22',cnt[(22,'MARCH')],'April25',cnt[(25,'APRIL')],'all mult of 25', all(v%25==0 for v in cnt.values()))
print('min date', min(cnt, key=lambda d:(d[1]=='APRIL',d[0])), 'max', max(cnt, key=lambda d:(d[1]=='APRIL',d[0])))
def parts(Y):
    G=Y%19+1; C=Y//100+1; X=3*C//4-12; Z=(8*C+5)//25-5
    v=11*G+20+Z-X; return G,X,Z,v,v%30
print('14250', parts(14250))
neg=[(Y,parts(Y)[3],parts(Y)[4]) for Y in range(1583,10400) if parts(Y)[3]<0]
from collections import Counter
print(Counter(e for _,_,e in neg))
print([ (Y,v,e) for Y,v,e in neg if 10100<=Y<=10320])

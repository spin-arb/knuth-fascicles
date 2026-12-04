from pathlib import Path
import json
q=lambda x:json.dumps(x,ensure_ascii=False)
SRC='sources/registry.tsv:apache-arithmetic-utils-509c72c'
def record(cid,label,typ,summary,occurs,relations,content,facets=[]):
    data=dict(id=cid,label=label,aliases=[],type=typ,summary=summary,defined_in=[],occurs_in=occurs,relations=relations,facets=facets,content=content,standing='provisional',evidence=[SRC],merged_into='')
    lines=[]
    for k,v in data.items():
        if isinstance(v,list) and v and isinstance(v[0],dict):
            lines.append(k+' = [')
            lines.extend('  { '+', '.join(a+' = '+q(b) for a,b in row.items())+' },' for row in v)
            lines.append(']')
        else: lines.append(k+' = '+q(v))
    Path('inventory/concepts/'+cid+'.toml').write_text('\n'.join(lines)+'\n')
def c(kind,text,lines,derived=False):
    return dict(kind=kind,text=text,at='unknown',standing='provisional',evidence=SRC+' ArithmeticUtils.java '+lines+('; independent derivation from the cited implementation, checked in research/inventory/v2-gcd-condensation/tools/check_math.py; not asserted as Knuth text' if derived else '; implementation statement, not a located reading of Knuth'))
record('greatest-common-divisor','Greatest common divisor','mathematical-object',
'Nonnegative common-divisor measure underlying the gcd algorithm family. The documented programming convention extends gcd(0,0) to zero.',
['v2:4.5.2'],[],[
c('definition','For integers p,q not both zero, gcd(p,q) is the largest positive integer dividing both; signs do not matter. The programming extension is gcd(0,0)=0.', 'lines 39-64'),
c('formula','gcd(p,0)=gcd(0,p)=gcd(p,p)=|p|. Coprime means gcd(p,q)=1.', 'lines 51-59'),
c('theorem','For positive x,y and nonnegative i,j with x,y odd, gcd(2^i*x,2^j*y)=2^min(i,j)*gcd(x,y). More generally, removing a factor 2 from one operand preserves gcd when the other operand is odd.', 'lines 78-104',True),
c('proof','Every common divisor of odd x,y is odd. After extracting 2^min(i,j), any remaining power of 2 in just one operand cannot divide the odd operand; the common odd divisors remain unchanged.', 'lines 78-104',True),
c('theorem','For integers x,y, gcd(x,y)=gcd(x-y,y)=gcd(x,y-x). For unequal positive odd x,y, gcd(x,y)=gcd(|x-y|/2^k,min(x,y)), where k is the exponent of 2 dividing |x-y|.', 'lines 85-100',True),
c('proof','A divisor divides x and y exactly when it divides x-y and y. Their odd common divisors also divide the odd part of x-y; exchanging operands preserves the set of divisors.', 'lines 85-100',True),
c('formula','For nonzero integers p,q, lcm(p,q)=|(p/gcd(p,q))*q|; if either input is zero the implementation returns zero. Divide before multiplying to reduce intermediate overflow, but the final nonnegative result may still be unrepresentable.', 'lines 194-259'),
])
record('binary-gcd-algorithm','Binary gcd algorithm','algorithm',
'Gcd computation by removing powers of two and subtracting odd operands. Apache Commons Numbers explicitly identifies its signed-word implementation as a modification of TAOCP section 4.5.2 Algorithm B; the details below describe that implementation and derived mathematics, not a transcription of Knuth.',
['v2:4.5.2:alg-B'],[
 dict(rel='requires',to='greatest-common-divisor',standing='provisional',evidence=SRC+' lines 39-64 and 78-104'),
], [
c('contract','For w=32 or 64 and signed w-bit inputs p,q, return gcd(|p|,|q|) as a nonnegative signed w-bit integer, including zero for (0,0); raise overflow if the mathematical answer is 2^(w-1).', 'lines 39-64, 111-141'),
c('method','For positive magnitudes x,y, extract s=min(v2(x),v2(y)) and remove all powers of two from each operand; v2(z) is the exponent of 2 dividing nonzero z. While the resulting odd operands differ, replace the larger by the odd part of their positive difference. At equality return 2^s times either operand. Handle zero inputs before computing v2.', 'lines 66-110'),
c('invariant','In the odd-operand loop, a,b are strictly negative odd integers and 2^s*gcd(-a,-b)=gcd(|p|,|q|). The exponent s is constant. The mathematical answer may be held as its negative even when its positive form is unrepresentable.', 'lines 66-109',True),
c('construction','Use a=-|p| and b=-|q|. For nonzero a,b, compute s=min(ctz(a),ctz(b)) and arithmetic-shift each by its own trailing-zero count. In two\u2019s-complement representation ctz(-z)=v2(z) for z>0, including z=2^(w-1).', 'lines 68-84',True),
c('method','For unequal negative odd a,b, let d=a-b. Simultaneously replace (a,b) by (-|d|,max(a,b)), then divide a by its largest power-of-two factor using arithmetic right shift. This is the negative-magnitude representation of odd subtraction; it uses no general division or remainder.', 'lines 85-101, 170-191'),
c('proof','The gcd identities preserve the invariant. Equality implies gcd(-a,-b)=-a; restoring 2^s therefore gives the original gcd. A zero difference is handled before any trailing-zero shift, so zero never enters the odd-operand loop.', 'lines 85-109, 170-199',True),
c('proof','For positive unequal odd magnitudes x>y, the replaced operand z=(x-y)/2^v2(x-y) satisfies 0<z<x/2. Thus the product of the two positive operands decreases by more than a factor of two per iteration and cannot decrease indefinitely.', 'lines 85-101',True),
c('cost','For nonzero inputs with magnitudes of at most n bits (n>=1), there are fewer than 2n odd-subtraction iterations: the initial positive product is below 2^(2n), and each iteration more than halves it. With linear-time n-bit subtraction, comparison and shifts, this gives O(n^2) bit operations and O(n) bits of state; fixed-word instruction costs are a different model.', 'lines 78-104',True),
c('limitation','Taking the positive absolute value first can overflow on -2^(w-1). Keeping all magnitudes negative avoids that problem. Two negative odd loop operands lie between -2^(w-1)+1 and -1, so their difference and its negation fit signed w-bit arithmetic.', 'lines 68-71, 86-98',True),
c('limitation','Let L=2^(w-1). A nonnegative result is unrepresentable exactly for input pairs (-L,0),(0,-L),(-L,-L). The test concerns the final gcd, not merely the presence of an input equal to -L; gcd(-L,2^(w-2))=2^(w-2) is representable.', 'lines 45-54, 105-109, 120-139, 187-191',True),
c('example','For magnitudes 1764 and 868, s=2 gives odd pair (441,217). Successive unordered pairs may be (7,217),(105,7),(49,7),(21,7),(7,7), yielding 4*7=28.', 'lines 78-104; arithmetic example independently calculated',True),
c('limitation','The integer and long overloads use different equality tests: int tests a!=b at the loop head; long tests a-b==0 inside the loop. The source attributes this to benchmark behavior. It supplies no machine-independent speed ranking or constant-time security guarantee.', 'lines 92, 166-181'),
], [dict(scheme='msc2020',code='68Q25',match='relatedMatch',standing='provisional',evidence='inventory/vocabularies/msc2020/codes.tsv:68Q25 (Analysis of algorithms and problem complexity); classification judgement for the invariant and bit-cost analysis')])
p=Path('inventory/units/v2/4.5.2.toml')
s=p.read_text().replace('label = "Algorithm 4.5.2B", page = "338", standing = "observed", evidence = "sources/registry.tsv:2-appc.ps.gz (Appendix C index)"','label = "Binary gcd (secondary identification of Algorithm 4.5.2B)", page = "338", standing = "provisional", evidence = "sources/registry.tsv:2-appc.ps.gz (observed Algorithm B page); sources/registry.tsv:apache-arithmetic-utils-509c72c lines 39-41 and 113-116 (secondary name correspondence)"')
s=s.replace('uses = []','uses = ["greatest-common-divisor", "binary-gcd-algorithm"]')
s=s.replace('\nstanding = "observed"','\nstanding = "provisional"')
s=s.replace('evidence = ["sources/registry.tsv:2-appc.ps.gz"]','evidence = ["sources/registry.tsv:2-appc.ps.gz", "sources/registry.tsv:apache-arithmetic-utils-509c72c"]')
s=s.replace('unknown from this source."""','unknown from this source. The binary-gcd identification and concept links are provisional secondary evidence from Apache Commons Numbers, whose gcd documentation explicitly cites section 4.5.2 Algorithm B. Its implementation details are not asserted to occur on Knuth page 338; those concept content locators remain unknown. All other index item locators retain their observed standing."""')
p.write_text(s)

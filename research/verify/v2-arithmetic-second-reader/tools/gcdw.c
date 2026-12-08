/* Independent second reading: exhaustive model of the pinned Apache signed-word
 * binary gcd (ArithmeticUtils.java gcd(int,int) / gcd(long,long), 509c72c4),
 * transliterated to a parametric word size w, with checks of every assertion
 * of inventory/concepts/{binary-gcd-algorithm,greatest-common-divisor}.toml.
 * Usage: gcdw W   (exhaustive over all 2^W x 2^W signed W-bit input pairs) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int W; static int64_t L, MASK;
static int64_t wrap(int64_t x){ x &= MASK; return x >= L ? x - 2*L : x; }   /* two's complement W bits */
static int ctz(int64_t x){ uint64_t u = (uint64_t)x & MASK; int c=0; if(!u) return W; while(!(u&1)){u>>=1;c++;} return c; }
static int64_t sar(int64_t x,int k){ return x >> k; }                       /* arithmetic shift, x in range */
static int64_t shl(int64_t x,int k){ return wrap(x * ((int64_t)1<<k)); }
static int64_t g(int64_t x,int64_t y){ if(x<0)x=-x; if(y<0)y=-y; while(y){int64_t t=x%y;x=y;y=t;} return x; }
static int v2(int64_t z){ int c=0; while(!(z&1)){z>>=1;c++;} return c; }
static int bits(int64_t x){ int c=0; while(x){x>>=1;c++;} return c; }
static long fails[32]; static const char *names[32];
#define CHECK(k,cond,nm) do{ names[k]=nm; if(!(cond)){ if(fails[k]<3) fprintf(stderr,"FAIL %s p=%lld q=%lld\n",nm,(long long)p,(long long)q); fails[k]++; } }while(0)
int main(int argc,char**argv){
  W = atoi(argv[1]); L = (int64_t)1 << (W-1); MASK = 2*L - 1;
  long pairs=0, ovf=0, maxit=0, loops=0; long ovf_listed=0;
  for(int64_t p=-L;p<L;p++) for(int64_t q=-L;q<L;q++){
    pairs++;
    int64_t G = g(p,q);
    /* ---- int variant (lines 67-109) ---- */
    int64_t a = p>0 ? -p : p, b = q>0 ? -q : q;   /* -p never wraps for p>0 */
    int64_t neg; int it=0, s=-1;
    if(a==0) neg=b; else if(b==0) neg=a; else {
      int at=ctz(a), bt=ctz(b);
      CHECK(0, at==v2(-a) && bt==v2(-b), "construction: ctz(-z)=v2(z) incl z=L");
      a=sar(a,at); b=sar(b,bt); s = at<bt?at:bt;
      int64_t prevprod = (-a)*(-b);
      while(a!=b){
        CHECK(1, a<0 && b<0 && (a&1) && (b&1), "invariant: a,b negative odd");
        CHECK(2, ((int64_t)1<<s)*g(a,b)==G, "invariant: 2^s gcd(-a,-b)=gcd(|p|,|q|)");
        int64_t x=-a>-b?-a:-b, y=-a>-b?-b:-a;          /* magnitudes x>y */
        int64_t d_exact = a-b;
        CHECK(3, d_exact>=-L && d_exact<L && -d_exact>=-L && -d_exact<L, "limitation: delta and -delta fit in W bits");
        int64_t delta=wrap(a-b);
        b = a>b?a:b;
        a = delta>0 ? wrap(-delta) : delta;
        CHECK(4, a!=0, "proof: zero never enters the shift");
        a = sar(a, ctz(a));
        int64_t z=-a;
        CHECK(5, z==(x-y)>>v2(x-y) && -b==y, "method: replace larger by odd part of difference");
        CHECK(6, 2*z < x && z>0, "proof: 0<z<x/2");
        int64_t prod=(-a)*(-b);
        CHECK(7, 2*prod < prevprod, "proof: product more than halves");
        prevprod=prod; it++;
      }
      CHECK(8, ((int64_t)1<<s)*(-a)==G, "proof: equality gives gcd after restoring 2^s");
      int n = bits(llabs(p))>bits(llabs(q))?bits(llabs(p)):bits(llabs(q));
      CHECK(9, it < 2*n, "cost: fewer than 2n iterations");
      if(it>maxit)maxit=it; loops++;
      neg = shl(a,s);
    }
    int overflow = (neg==-L);
    int64_t res = overflow ? 0 : -neg;
    if(overflow){ ovf++; if((p==-L&&q==0)||(p==0&&q==-L)||(p==-L&&q==-L)) ovf_listed++; }
    CHECK(10, overflow ? (G==L) : (res==G && res>=0), "contract: result gcd(|p|,|q|) or overflow iff gcd=2^(W-1)");
    CHECK(11, (p==0&&q==0) == (!overflow && res==0), "contract: only (0,0) returns 0");
    if(p==q || p==0 || q==0) CHECK(12, overflow || res==llabs(p==0?q:p), "formula: gcd(x,x)=gcd(0,x)=gcd(x,0)=|x|");
    /* ---- long variant loop shape (lines 141-191), same semantics ---- */
    { int64_t A=p>0?-p:p, B=q>0?-q:q, N;
      if(A==0)N=B; else if(B==0)N=A; else { int at=ctz(A),bt=ctz(B); A=sar(A,at);B=sar(B,bt); int S=at<bt?at:bt;
        while(1){ int64_t d=wrap(A-B); if(d==0)break; B=A>B?A:B; A=d>0?wrap(-d):d; A=sar(A,ctz(A)); } N=shl(A,S);} 
      CHECK(13, N==neg, "limitation: int and long loop shapes agree"); }
    /* ---- lcm (lines 215-225): |(p/gcd)*q| in exact arithmetic vs true lcm ---- */
    if(p!=0 && q!=0 && !overflow){
      int64_t l = llabs((p/res)*q);  /* exact (no wrap) */
      CHECK(14, l == llabs(p)/G*llabs(q) , "formula: lcm=|(p/gcd)*q|");
    }
  }
  /* example: 1764, 868 at W large enough */
  printf("W=%d pairs=%ld nonzero-loop-pairs=%ld max-iterations=%ld overflow-pairs=%ld (of which listed three: %ld)\n",W,pairs,loops,maxit,ovf,ovf_listed);
  int bad=0; for(int k=0;k<32;k++) if(names[k]){ printf("%-70s %s (%ld)\n",names[k],fails[k]?"FAIL":"ok",fails[k]); bad+=fails[k]!=0; }
  return bad;
}

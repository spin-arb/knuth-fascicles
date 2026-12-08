/* Independent second reading of the 2026 err2 2.271-2.272 trial-quotient cluster.
 * For every radix b in [2,BMAX], divisor length n >= 2 with b^(2n+1) <= LIMIT,
 * every n-digit v (v_{n-1}>0) and every u with 0 <= u < b*v, compute
 *   q = floor(u/v), h = floor((u_n b + u_{n-1})/v_{n-1}) (no cap),
 *   H = floor((u_n b^2 + u_{n-1} b + u_{n-2})/(v_{n-1} b + v_{n-2})),
 * and test the assertions of the four concept records. */
#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
static long fails[40]; static const char *names[40]; static ll ex[40][4];
#define CHECK(k,cond,nm) do{ names[k]=nm; if(!(cond)){ if(!fails[k]){ex[k][0]=b;ex[k][1]=n;ex[k][2]=u;ex[k][3]=v;} fails[k]++; } }while(0)
static int dig(ll x, ll b, int i){ while(i--) x/=b; return (int)(x%b); }
int main(int argc,char**argv){
  int BMAX=atoi(argv[1]); ll LIMIT=atoll(argv[2]);
  ll cases=0, normcases=0; long eq3=0, eq3_literal_v1_ok=0, maxerr_even=0, maxerr_odd=0, maxerr_unnorm=0;
  long eq3_by_b[64]={0}; long sufficient_tot=0, sufficient_hit=0;
  for(ll b=2;b<=BMAX;b++) for(int n=2;;n++){
    ll bn1=1; for(int i=0;i<n-1;i++) bn1*=b;            /* b^(n-1) */
    if((double)bn1*b*bn1*b*b > (double)LIMIT) break;       /* about b^(2n+1)/2 (u,v) pairs */
    for(ll v=bn1; v<bn1*b; v++){
      int a=dig(v,b,n-1), vn2=dig(v,b,n-2), v1=dig(v,b,1);
      int norm = a >= b/2;
      for(ll u=0; u<b*v; u++){
        cases++; normcases+=norm;
        ll q=u/v, r=u-q*v;
        int un=dig(u,b,n), un1=dig(u,b,n-1), un2=dig(u,b,n-2);
        ll h=(un*b+un1)/a;
        CHECK(0, q<=b-1 && r>=0 && r<v, "definition: 0<=q<=b-1, 0<=r<v");
        CHECK(1, h == u/((ll)a*bn1), "formula: h = floor(u/(a b^(n-1)))");
        CHECK(2, q<=h, "theorem A shape: q <= h (a>0 only)");
        CHECK(3, (double)h < q+1+(double)(q+1)/a, "proof: h < q+1+(q+1)/a");
        /* generic correction loop from an upper estimate, capped at b-1 */
        { ll hh = h>b-1?b-1:h, R=u-hh*v; int dec=0; while(R<0){hh--;R+=v;dec++;}
          CHECK(4, hh==q && R==r, "method: capped subtract-and-correct ends at q, r");
          if(norm){ CHECK(5, dec<=3, "cost: <=3 corrections (normalized)"); if(b%2==0) CHECK(6, dec<=2, "cost: <=2 corrections, b even"); } }
        if(norm){
          ll e=h-q;
          if(b%2==0){ if(e>maxerr_even)maxerr_even=e; } else { if(e>maxerr_odd)maxerr_odd=e; }
          CHECK(7, e<=3, "theorem B: h <= q+3");
          if(b%2==0) CHECK(8, e<=2, "theorem B: b even => h <= q+2");
          if(e==3){ eq3++; eq3_by_b[b]++;
            CHECK(9, b%2==1 && q==b-1 && 2*a==b-1, "theorem B (leading digit): h=q+3 only if b odd, q=b-1, v_{n-1}=(b-1)/2");
            if(b%2==1 && q==b-1 && 2*v1==b-1) eq3_literal_v1_ok++; }
          if(b%2==1 && q==b-1 && 2*a==b-1){ sufficient_tot++; sufficient_hit += (e==3); }
          if(h==b+2) CHECK(10, b%2==1 && q==b-1, "D3: h=b+2 => b odd and q=b-1");
          if(b%2==0) CHECK(11, h<=b+1, "b even => h <= b+1");
          ll H=((ll)un*b*b+(ll)un1*b+un2)/((ll)a*b+vn2);
          CHECK(12, H-1<=q && q<=H, "(3): H-1 <= q <= H (normalized)");
          { ll HH=H, R=u-H*v; if(R<0){HH--;R+=v;} CHECK(13, HH==q && R==r, "two-digit method: one correction"); }
          ll C=bn1/b, d=v/C; CHECK(14, H==u/(d*C) && d>=b, "proof: H=floor(u/(dC)), d>=b");
        } else { ll e=h-q; if(e>maxerr_unnorm)maxerr_unnorm=e; }
      }
    }
  }
  printf("BMAX=%d LIMIT=%lld cases=%lld normalized=%lld\n",BMAX,LIMIT,cases,normcases);
  printf("max h-q normalized: even b %ld, odd b %ld; unnormalized %ld\n",maxerr_even,maxerr_odd,maxerr_unnorm);
  printf("h=q+3 cases %ld; of which literal v_1=(b-1)/2 also holds: %ld\n",eq3,eq3_literal_v1_ok);
  printf("h=q+3 by radix:"); for(int b=2;b<=BMAX;b++) if(eq3_by_b[b]) printf(" b=%d:%ld",b,eq3_by_b[b]); printf("\n");
  printf("cases meeting all three conditions: %ld, of which h=q+3: %ld (conditions necessary, not sufficient)\n",sufficient_tot,sufficient_hit);
  for(int k=0;k<40;k++) if(names[k]) printf("%-72s %s (%ld)%s\n",names[k],fails[k]?"FAIL":"ok",fails[k],"");
  for(int k=0;k<40;k++) if(fails[k]) printf("  first failure %s: b=%lld n=%lld u=%lld v=%lld\n",names[k],ex[k][0],ex[k][1],ex[k][2],ex[k][3]);
  return 0;
}

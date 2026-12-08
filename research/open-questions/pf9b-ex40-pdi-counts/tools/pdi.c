/* Independent enumeration of radix-10 perfect digital invariants of order m
   (x = pi_m x, pi_m = sum of m-th powers of the decimal digits).
   Every solution has at most m+1 digits, so a solution is determined by the
   multiset of its m+1 digits (leading zeros included).  We choose the
   multiplicities n9, n8, ..., n0 in turn.  With digits > d fixed (power sum S)
   and r slots left for digits <= d, x lies in [S, S + r*d^m]; the decimal
   digits on which both ends agree must occur in x, which prunes the search.
   Forced digits <= d are added to the lower bound and the test repeated.
   Arithmetic: little-endian base-1e9 limbs.  Usage: pdi m [m2 [slices slice]]  */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define B 1000000000u
#define MAXL 130
typedef struct { uint32_t l[MAXL]; } num;
static int m, NL, ND;           /* order, limbs, digits (= m+1) */
static num P[10];               /* P[d] = d^m */
static int n[10];               /* chosen multiplicities */
static unsigned long long nodes, sols;
static int slices=1, slice=0;   /* run only n9 = K with K % slices == slice */
static const uint32_t p10[9]={1,10,100,1000,10000,100000,1000000,10000000,100000000};

static void add(num *a, const num *b){ uint64_t c=0; for(int i=0;i<NL;i++){ c+= (uint64_t)a->l[i]+b->l[i]; a->l[i]=c%B; c/=B; } if(c){fprintf(stderr,"overflow\n");exit(2);} }
static void addmul(num *a, const num *b, uint32_t k){ uint64_t c=0; for(int i=0;i<NL;i++){ c+= (uint64_t)a->l[i]+(uint64_t)b->l[i]*k; a->l[i]=c%B; c/=B; } if(c){fprintf(stderr,"overflow\n");exit(2);} }
static inline int dig(const num *a,int i){ return (a->l[i/9]/p10[i%9])%10; }

/* need[] := digit counts of the common prefix of lo and hi over positions ND-1..0 */
static void prefix(const num *lo,const num *hi,int need[10]){
  memset(need,0,10*sizeof(int));
  int top=(ND-1)/9, tdig=(ND-1)%9+1;     /* digits used in the top limb */
  for(int L=top;L>=0;L--){
    uint32_t a=lo->l[L], b=hi->l[L]; int w=(L==top)?tdig:9;
    if(a==b){ for(int t=0;t<w;t++){ need[a%10]++; a/=10; } continue; }
    /* count the agreeing leading digits of the w-digit fields a and b */
    uint32_t q=p10[w-1];
    for(int t=0;t<w;t++){ uint32_t da=a/q%10, db=b/q%10; if(da!=db) return; need[da]++; q/=10; }
    return;
  }
}
/* 1 if the state (digits > d fixed, sum S, r slots for digits <= d) may hold a solution */
static int viable(const num *S,int d,int r,int F[10]){
  int need[10], forced=0; memset(F,0,10*sizeof(int));
  for(;;){
    num lo=*S, hi;
    for(int e=0;e<=d;e++) if(F[e]) addmul(&lo,&P[e],F[e]);
    hi=lo; addmul(&hi,&P[d],r-forced);
    prefix(&lo,&hi,need);
    for(int e=d+1;e<10;e++) if(need[e]>n[e]) return 0;
    int f=0; for(int e=0;e<=d;e++) f+=need[e];
    if(f>r) return 0;
    if(f==forced) return 1;
    for(int e=0;e<=d;e++) F[e]=need[e];
    forced=f;
  }
}
static void out(const num *x){
  for(int i=ND-1;i>=0;i--) putchar('0'+dig(x,i));
  putchar('\n');
}
static void rec(int d,const num *S,int r){
  nodes++;
  int F[10];
  if(!viable(S,d,r,F)) return;
  if(d==0){ /* x = S; check its m+1 digit multiset */
    int c[10]={0}; for(int i=0;i<ND;i++) c[dig(S,i)]++;
    n[0]=r; for(int e=0;e<10;e++) if(c[e]!=n[e]) return;
    sols++; out(S); return;
  }
  /* The forced digits bound n_d: at least F[d], and at most r minus the
     forced digits below d.  Try n_d = K for K from the top of that range. */
  int below=0; for(int e=0;e<d;e++) below+=F[e];
  for(int K=r-below;K>=F[d];K--){
    if(d==9 && K%slices!=slice) continue;
    num T=*S; addmul(&T,&P[d],K);
    n[d]=K; rec(d-1,&T,r-K);
  }
  n[d]=0;
}
int main(int argc,char**argv){
  int m1=atoi(argv[1]), m2=argc>2?atoi(argv[2]):m1;
  if(argc>4){ slices=atoi(argv[3]); slice=atoi(argv[4]); }
  for(m=m1;m<=m2;m++){
    if(m<1){ continue; }
    ND=m+1; NL=ND/9+2; if(NL>MAXL){fprintf(stderr,"m too large\n");return 2;}
    for(int d=0;d<10;d++){ memset(&P[d],0,sizeof(num)); P[d].l[0]=1; for(int j=0;j<m;j++){ num t; memset(&t,0,sizeof t); addmul(&t,&P[d],d); P[d]=t; } }
    num Z; memset(&Z,0,sizeof Z); memset(n,0,sizeof n);
    nodes=sols=0; printf("# m=%d\n",m);
    rec(9,&Z,ND);
    printf("# m=%d slice=%d/%d solutions=%llu nodes=%llu\n",m,slice,slices,sols,nodes); fflush(stdout);
  }
  return 0;
}

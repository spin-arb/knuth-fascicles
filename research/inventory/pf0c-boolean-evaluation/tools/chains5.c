/* Partial check of pf0c Table 2 (p.9), n = 5: numbers of functions with C(f) = 0..5 (exact, by
   the canonical chain enumeration of chains4.c: 4 steps plus a final operation on every pair, the
   first step on x1,x2, then closure under the 120 variable permutations), and with depth D(f) =
   0..3 (all pairs of functions of depth <= d-1). Truth tables in the (11) convention, 32 bits,
   normal tables < 2^31; counts are doubled for complements. Class counts are not computed.
   Usage: chains5 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define N 5
#define MAXS 4
static uint8_t *cost;            /* 2^31 entries, 255 = not reached */
static uint32_t val[N+MAXS+1]; static int key[N+MAXS+1];
static uint32_t *found; static long nfound=0;
static inline uint32_t op(int o,uint32_t a,uint32_t b){
  switch(o){case 0:return a&b;case 1:return a&~b;case 2:return ~a&b;case 3:return a|b;default:return a^b;}}
static void mark(uint32_t f,int c){ if(cost[f]==255) found[nfound++]=f; if(c<cost[f]) cost[f]=c; }
static void dfs(int s){ int m=N+s;
  if(s==MAXS){ for(int j=0;j<m;j++)for(int k=j+1;k<m;k++)for(int o=0;o<5;o++) mark(op(o,val[j],val[k]),MAXS+1); return; }
  for(int j=0;j<m;j++)for(int k=j+1;k<m;k++)for(int o=0;o<5;o++){
    if(s==0&&!(j==0&&k==1)) continue;
    int kk=(j*16+k)*5+o; int up=(s>0)&&(j==m-1||k==m-1);
    if(s>0&&!up&&kk<=key[m-1]) continue;
    uint32_t f=op(o,val[j],val[k]); if(!f) continue;
    int dup=0; for(int t=0;t<m;t++) if(val[t]==f){dup=1;break;} if(dup) continue;
    val[m]=f; key[m]=kk; mark(f,s+1); dfs(s+1); }}
static int P[120][5];
static uint32_t perm(uint32_t f,const int*p){ uint32_t g=0;
  for(int x=0;x<32;x++){ int y=0; for(int i=0;i<5;i++) if((x>>(4-i))&1) y|=1<<(4-p[i]);
    if((f>>(31-y))&1) g|=1u<<(31-x);} return g; }
int main(){
  cost=malloc(1u<<31); memset(cost,255,1u<<31); found=malloc(sizeof(uint32_t)*400000000L);
  const uint32_t X[5]={0x0000FFFF,0x00FF00FF,0x0F0F0F0F,0x33333333,0x55555555};
  for(int i=0;i<5;i++){val[i]=X[i]; mark(X[i],0);} mark(0,0);
  dfs(0);
  int np=0; int a[5];
  for(a[0]=0;a[0]<5;a[0]++)for(a[1]=0;a[1]<5;a[1]++)for(a[2]=0;a[2]<5;a[2]++)for(a[3]=0;a[3]<5;a[3]++)for(a[4]=0;a[4]<5;a[4]++){
    int ok=1; for(int i=0;i<5;i++)for(int j=i+1;j<5;j++) if(a[i]==a[j]) ok=0; if(ok){memcpy(P[np],a,sizeof a); np++;} }
  long base=nfound;
  for(long i=0;i<base;i++){ uint32_t f=found[i]; int c=cost[f]; for(int q=1;q<120;q++) mark(perm(f,P[q]),c); }
  long cnt[8]={0}; for(long i=0;i<nfound;i++) cnt[cost[found[i]]]++;
  printf("C counts (functions, complements included):"); for(int c=0;c<=5;c++) printf(" %ld",2*cnt[c]); printf("\n");
  /* depth */
  memset(cost,255,1u<<31); nfound=0;
  long lo=0; for(int i=0;i<5;i++) mark(X[i],0); mark(0,0);
  long start[5]; start[0]=0;
  for(int d=1;d<=3;d++){ long hi=nfound; start[d]=hi;
    for(long i=0;i<hi;i++)for(long j=i+1;j<hi;j++){ if(cost[found[i]]!=d-1&&cost[found[j]]!=d-1) continue;
      for(int o=0;o<5;o++){ uint32_t f=op(o,found[i],found[j]); if(cost[f]==255){found[nfound++]=f; cost[f]=d;} } } }
  long dc[4]={0}; for(long i=0;i<nfound;i++) dc[cost[found[i]]]++;
  printf("D counts (functions):"); for(int d=0;d<=3;d++) printf(" %ld",2*dc[d]);
  printf("; depth 4 by complement: %lld\n",(1LL<<32)-2*(dc[0]+dc[1]+dc[2]+dc[3]));
  (void)lo; return 0;}

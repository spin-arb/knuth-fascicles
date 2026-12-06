/* Exact minimum Boolean-chain cost C(f) for every 4-variable function, by exhaustive
   enumeration of normal chains (independent of the footprint method of pf0c p.5).
   Truth tables follow pf0c (11): the integer's binary digits, most significant first, are
   f(0000), f(0001), ..., f(1111); so x1 = 0x00FF, x2 = 0x0F0F, x3 = 0x3333, x4 = 0x5555.
   Chains use the five nontrivial normal operators (pf0c p.4). Steps are generated in a canonical
   topological order: a step not using its predecessor must have a larger (j,k,op) key; every
   chain has such an ordering (the lexicographically least ordering of its key sequence), so no
   computed set is missed. The first step is restricted to x1,x2 (variable symmetry); costs are
   closed under the 24 permutations of variables afterwards. A chain of 5 steps is extended by
   one final operation on every pair, which marks all functions of cost <= 6. Also records, for
   each function and each cost c <= 6, the minimum depth among chains of length c.
   Output: binary file of 65536 records (cost byte; depth-at-cost bytes for c=0..6), unnormal
   functions filled by complement. With a second argument 4 the operator x^y is omitted (canalizing chains, exercise 20).
   Usage: chains4 OUT [NOPS] */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define N 4
#define MAXS 5
static uint8_t cost[1<<16];
static uint8_t dep[7][1<<16]; /* min depth achieving value with chain length exactly <= c */
static uint16_t val[N+MAXS+1];
static uint8_t vd[N+MAXS+1];
static int key[N+MAXS+1];
static int usesprev[N+MAXS+1];
static long nodes=0; static int NOPS=5;
static inline uint16_t op(int o,uint16_t a,uint16_t b){
  switch(o){case 0:return a&b;case 1:return a&~b;case 2:return ~a&b;case 3:return a|b;default:return a^b;}}
static void mark(uint16_t f,int c,int d){
  if(c<cost[f]) cost[f]=c;
  for(int cc=c;cc<=6;cc++) if(d<dep[cc][f]) dep[cc][f]=d;
}
static void dfs(int s){ /* s steps done; values val[0..N+s-1] */
  nodes++;
  int m=N+s;
  if(s==MAXS){ /* final step: any pair */
    for(int j=0;j<m;j++)for(int k=j+1;k<m;k++)for(int o=0;o<NOPS;o++){
      uint16_t f=op(o,val[j],val[k])&0xFFFF; int d=1+(vd[j]>vd[k]?vd[j]:vd[k]);
      mark(f,MAXS+1,d);}
    return;}
  for(int j=0;j<m;j++)for(int k=j+1;k<m;k++)for(int o=0;o<NOPS;o++){
    if(s==0 && !(j==0&&k==1)) continue;
    int kk=(j*16+k)*5+o;
    int up=(s>0)&&(j==m-1||k==m-1);
    if(s>0 && !up && kk<=key[m-1]) continue;
    uint16_t f=op(o,val[j],val[k]);
    if(f==0) continue;
    int dup=0; for(int t=0;t<m;t++) if(val[t]==f){dup=1;break;}
    if(dup) continue;
    val[m]=f; key[m]=kk; vd[m]=1+(vd[j]>vd[k]?vd[j]:vd[k]);
    mark(f,s+1,vd[m]);
    dfs(s+1);
  }
}
static uint16_t perm(uint16_t f,const int*p){ /* new variable i takes old variable p[i] */
  uint16_t g=0;
  for(int x=0;x<16;x++){ /* x = (x1x2x3x4)_2, bit of x1 is 8 */
    int y=0; for(int i=0;i<4;i++){ if((x>>(3-i))&1) y|=1<<(3-p[i]); }
    if((f>>(15-y))&1) g|=1<<(15-x);}
  return g;}
int main(int argc,char**argv){
  if(argc>2) NOPS=atoi(argv[2]);
  memset(cost,99,sizeof cost); memset(dep,99,sizeof dep);
  val[0]=0x00FF; val[1]=0x0F0F; val[2]=0x3333; val[3]=0x5555;
  for(int i=0;i<4;i++){vd[i]=0; mark(val[i],0,0);} mark(0,0,0);
  dfs(0);
  fprintf(stderr,"nodes %ld\n",nodes);
  /* close under permutations */
  int ps[24][4],np=0; for(int a=0;a<4;a++)for(int b=0;b<4;b++)for(int c=0;c<4;c++)for(int d=0;d<4;d++)
    if(a!=b&&a!=c&&a!=d&&b!=c&&b!=d&&c!=d){ps[np][0]=a;ps[np][1]=b;ps[np][2]=c;ps[np][3]=d;np++;}
  static uint8_t c2[1<<16]; static uint8_t d2[7][1<<16];
  memcpy(c2,cost,sizeof cost); memcpy(d2,dep,sizeof dep);
  for(int f=0;f<0x8000;f++) for(int q=0;q<24;q++){ uint16_t g=perm(f,ps[q]);
    if(cost[g]<c2[f]) c2[f]=cost[g];
    for(int c=0;c<7;c++) if(dep[c][g]<d2[c][f]) d2[c][f]=dep[c][g]; }
  FILE*o=fopen(argv[1],"wb");
  for(int f=0;f<65536;f++){ int g=f<0x8000?f:(f^0xFFFF); uint8_t r[8]; r[0]=c2[g]; for(int c=0;c<7;c++) r[1+c]=d2[c][g]; fwrite(r,1,8,o);}
  fclose(o); return 0;}

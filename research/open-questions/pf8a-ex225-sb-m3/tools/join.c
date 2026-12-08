// Cycle-joining search for Hamiltonian cycles of SB(m,n): start from S = all (n-1)-tuples
// (pure rotation, cycles = necklaces); in a random order, remove alpha from S when the m
// vertices x.alpha lie in m distinct current cycles (union-find), which merges them.
// usage: join m n tries seed   -> prints whether one cycle was reached and the bump set size
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static long *par; static long fnd(long a){while(par[a]!=a){par[a]=par[par[a]];a=par[a];}return a;}
static unsigned long long rs; static unsigned long long rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
int main(int c,char**v){int m=atoi(v[1]),n=atoi(v[2]),tries=atoi(v[3]);rs=strtoull(v[4],0,10)|1;
 long P=1;for(int i=0;i<n-1;i++)P*=m;long N=P*m;par=malloc(N*sizeof(long));
 long*ord=malloc(P*sizeof(long));unsigned char*bump=malloc(P);long*roots=malloc(m*sizeof(long));
 for(int t=0;t<tries;t++){
  // initial classes: necklaces (rotation x1 alpha -> alpha x1)
  for(long a=0;a<N;a++)par[a]=a;
  for(long a=0;a<N;a++){long b=(a%P)*m+a/P;long ra=fnd(a),rb=fnd(b);if(ra!=rb)par[ra]=rb;}
  long classes=0;for(long a=0;a<N;a++)if(fnd(a)==a)classes++;
  for(long i=0;i<P;i++)ord[i]=i;for(long i=P-1;i>0;i--){long j=rnd()%(i+1);long q=ord[i];ord[i]=ord[j];ord[j]=q;}
  memset(bump,0,P);long nb=0;
  for(long i=0;i<P&&classes>1;i++){long al=ord[i];int ok=1;
    for(int x=0;x<m&&ok;x++){roots[x]=fnd(x*P+al);for(int y=0;y<x;y++)if(roots[y]==roots[x]){ok=0;break;}}
    if(!ok)continue; bump[al]=1;nb++; for(int x=1;x<m;x++)par[roots[x]]=roots[0]; classes-=m-1;}
  // independent verification by simulation
  long x=0,s=0;do{long x1=x/P,al=x%P;x=al*m+(bump[al]?(x1+1)%m:x1);s++;}while(x&&s<=N);
  int ham=(s==N); // injectivity of the successor makes return-to-0 after N steps a single N-cycle
  if(ham){printf("m=%d n=%d HAM try=%d bumps=%ld\n",m,n,t,nb);
    if(c>5){FILE*f=fopen(v[5],"w");for(long a=0;a<P;a++)if(bump[a]){for(int k=n-2;k>=0;k--){long p=1;for(int q=0;q<k;q++)p*=m;fprintf(f,"%ld",(a/p)%m);}fputc('\n',f);}fclose(f);}
    return 0;}
 }
 printf("m=%d n=%d none-in-%d-tries\n",m,n,tries);return 1;}

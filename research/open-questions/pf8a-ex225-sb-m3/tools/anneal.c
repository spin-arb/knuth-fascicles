// Local search for Hamiltonian cycles of SB(m,n): state = bump set B over (n-1)-tuples;
// energy = number of cycles of the successor x1 alpha -> alpha (x1 + [alpha in B]).
// Toggle one alpha at a time; accept if energy does not rise, else with prob exp(-dE/T).
// usage: anneal m n maxsteps seed [outfile]
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static unsigned long long rs; static double ur(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (rs>>11)*(1.0/9007199254740992.0);}
static long P,N; static int m,n; static unsigned char*B,*seen;
static long cycles(){memset(seen,0,N);long c=0;for(long s=0;s<N;s++)if(!seen[s]){c++;long x=s;do{seen[x]=1;long x1=x/P,al=x%P;x=al*m+(B[al]?(x1+1==m?0:x1+1):x1);}while(!seen[x]);}return c;}
int main(int c,char**v){m=atoi(v[1]);n=atoi(v[2]);long maxs=atol(v[3]);rs=strtoull(v[4],0,10)|1;
 P=1;for(int i=0;i<n-1;i++)P*=m;N=P*m;B=malloc(P);seen=malloc(N);
 for(long a=0;a<P;a++)B[a]=ur()<0.5;long E=cycles();double T=2.0;
 for(long s=0;s<maxs&&E>1;s++){long a=(long)(ur()*P);B[a]^=1;long E2=cycles();
  if(E2<=E||ur()<exp(-(E2-E)/T))E=E2;else B[a]^=1; T=fmax(0.05,T*0.9995);}
 if(E==1){long x=0,s=0;do{long x1=x/P,al=x%P;x=al*m+(B[al]?(x1+1)%m:x1);s++;}while(x&&s<=N);
  printf("m=%d n=%d HAM verified=%d\n",m,n,s==N);
  if(c>5){FILE*f=fopen(v[5],"w");for(long a=0;a<P;a++)if(B[a]){for(int k=n-2;k>=0;k--){long p=1;for(int q=0;q<k;q++)p*=m;fprintf(f,"%ld",(a/p)%m);}fputc('\n',f);}fclose(f);}
  return 0;}
 printf("m=%d n=%d best-energy=%ld\n",m,n,E);return 1;}

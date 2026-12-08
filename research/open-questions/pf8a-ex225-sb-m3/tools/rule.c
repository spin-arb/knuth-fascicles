// Verify the published SB(m,3) successor rule by direct simulation.
// usage: rule M0 M1 [STEP]   prints m, ok(1/0), steps-to-return, distinct-visited
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int save(int m,int y,int z){int k=m/2+1;
  if((m&1)&&m>=7&&z==1&&y>=k+1) return 0;
  return (y>=k&&z<k)||(y==0&&z!=0)||(z==1&&y>=2);}
int main(int c,char**v){int a=atoi(v[1]),b=atoi(v[2]),st=c>3?atoi(v[3]):1;
 for(int m=a;m<=b;m+=st){long P=(long)m*m,N=P*m;
  unsigned char*S=malloc(P);for(int y=0;y<m;y++)for(int z=0;z<m;z++)S[y*m+z]=save(m,y,z);
  unsigned char*seen=calloc((N+7)/8,1);long x=0,steps=0,distinct=0;
  do{ if(!(seen[x>>3]>>(x&7)&1)){seen[x>>3]|=1<<(x&7);distinct++;}
      long x1=x/P,yz=x%P; x=yz*m+(S[yz]?x1:(x1+1==m?0:x1+1)); steps++;}while(x!=0&&steps<=N);
  printf("%d\t%d\t%ld\t%ld\n",m,(steps==N&&distinct==N),steps,distinct);fflush(stdout);free(S);free(seen);}
}

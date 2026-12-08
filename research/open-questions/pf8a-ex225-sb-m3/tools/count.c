// exhaustive count of Hamiltonian cycles of SB(m,3) over all sets S (m<=5)
#include <stdio.h>
#include <stdlib.h>
int main(int c,char**v){int m=atoi(v[1]);int P=m*m,N=m*m*m;long cnt=0;
 for(long s=0;s<(1L<<P);s++){int x=0,steps=0;
  do{int x1=x/P,y=x%P;int nx=y*m+((x1+(((s>>y)&1)?0:1))%m);x=nx;steps++;}while(x!=0&&steps<=N);
  if(steps==N)cnt++;}
 printf("m=%d count=%ld\n",m,cnt);}

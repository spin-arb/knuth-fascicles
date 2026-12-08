#include <stdio.h>
#include <stdlib.h>
static int save(int m,int y,int z){int k=m/2+1;return (y>=k&&z<k)||(y==0&&z!=0)||(z==1&&y>=2);}
int main(){for(int m=2;m<=30;m++){long P=(long)m*m,N=P*m,x=0,s=0;do{long x1=x/P,yz=x%P;int y=yz/m,z=yz%m;x=yz*m+(save(m,y,z)?x1:(x1+1)%m);s++;}while(x&&s<=N);printf("%d:%s ",m,s==N?"ham":"no");}puts("");}

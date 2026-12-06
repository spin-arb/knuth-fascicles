/* Algorithm U of pf0c answer 11 (p.38-39): upper bounds U(f) and footprints phi(f) for all
   normal n-variable functions, n = 4, as our reading of the answer's steps U1-U6 (our code, not
   Knuth's). With argument "canal" the operator x^y is omitted (exercise 20's canalizing chains).
   Writes one line per normal truth table f (pf0c (11) convention): f U(f) phi(f) in hex.
   Usage: footprint full|canal OUT */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define NF (1<<15)
typedef struct { int n, cap; uint16_t *a; } vec;
static void push(vec*v,uint16_t x){ if(v->n==v->cap){ v->cap=v->cap?2*v->cap:64; v->a=realloc(v->a,v->cap*2);} v->a[v->n++]=x; }
static int U[NF]; static uint32_t phi[NF]; static vec list[64];
int main(int argc,char**argv){
  int canal=!strcmp(argv[1],"canal"); int nops=canal?4:5;
  const uint16_t X[4]={0x00FF,0x0F0F,0x3333,0x5555};
  for(int f=0;f<NF;f++){U[f]=1000;phi[f]=0;}
  U[0]=0; phi[0]=0; long c=NF-1;
  for(int k=0;k<4;k++){U[X[k]]=0; phi[X[k]]=0; push(&list[0],X[k]); c--;}
  int bitno=0;
  for(int j=0;j<4;j++)for(int k=j+1;k<4;k++)for(int o=0;o<nops;o++){
    uint16_t a=X[j],b=X[k],f;
    switch(o){case 0:f=a&b;break;case 1:f=a&~b;break;case 2:f=~a&b;break;case 3:f=a|b;break;default:f=a^b;}
    f&=0xFFFF; if(U[f]!=1000){fprintf(stderr,"first step repeats\n");return 1;}
    U[f]=1; phi[f]=1u<<bitno++; push(&list[1],f); c--; }
  for(int r=2;c>0;r++){
    for(int j=(r-1)/2;j>=0;j--){ int k=r-1-j;
      for(int gi=0;gi<list[j].n;gi++){ uint16_t g=list[j].a[gi]; if(U[g]!=j) continue;
        for(int hi=(j==k?gi+1:0);hi<list[k].n;hi++){ uint16_t h=list[k].a[hi]; if(U[h]!=k) continue;
          int u; uint32_t v;
          if(phi[g]&phi[h]){u=r-1;v=phi[g]&phi[h];} else {u=r;v=phi[g]|phi[h];}
          for(int o=0;o<nops;o++){ uint16_t f;
            switch(o){case 0:f=g&h;break;case 1:f=g&~h;break;case 2:f=~g&h;break;case 3:f=g|h;break;default:f=g^h;}
            f&=0xFFFF;
            if(U[f]==1000){c--; phi[f]=v; U[f]=u; push(&list[u],f);}
            else if(U[f]>u){phi[f]=v; U[f]=u; push(&list[u],f);} /* stale entry left in old list */
            else if(U[f]==u){phi[f]|=v;}
          }}}}
  }
  FILE*o=fopen(argv[2],"w");
  for(int f=0;f<NF;f++) fprintf(o,"%04x %d %08x\n",f,U[f],phi[f]);
  fclose(o); return 0;}

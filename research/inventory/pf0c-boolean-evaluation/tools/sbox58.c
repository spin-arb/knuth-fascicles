/* pf0c exercise 58 / answer 58 (p.33, p.48): 4x4-bit S-boxes whose four coordinate functions all
   have cost C = 7. Reads c4exact.bin (exact costs, analyse_n4.py). Counts (a) classes of
   balanced cost-7 functions, (b) S-boxes up to permutation/complementation of the inputs and of
   the outputs: tuples of normalized coordinate functions f1<f2<f3<f4 forming a bijection,
   reduced to a canonical form under the 384 input transformations. Truth tables follow pf0c (11).
   Optional second argument: 'perm' or 'compl' restricts the input transformations to
   permutations only or complementations only (diagnostic variants; outputs always permuted and
   complemented). Usage: sbox58 C4EXACTBIN [perm|compl] */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static uint8_t C[65536]; static uint16_t T[384][65536];
static int cmp16(const void*a,const void*b){return *(uint16_t*)a-*(uint16_t*)b;}
static uint16_t tr(uint16_t f,const int*p,int c){ uint16_t g=0;
  for(int x=0;x<16;x++){ int y=0; for(int i=0;i<4;i++) if((((x>>(3-p[i]))&1)^((c>>(3-i))&1))) y|=1<<(3-i);
    if((f>>(15-y))&1) g|=1<<(15-x);} return g;}
static uint16_t norm(uint16_t f){ return (f&0x8000)?(uint16_t)~f:f; }
int main(int argc,char**argv){
  int mode=argc>2?(!strcmp(argv[2],"perm")?1:2):0;
  FILE*fi=fopen(argv[1],"rb"); if(fread(C,1,65536,fi)!=65536) return 1; fclose(fi);
  int ps[24][4],np=0; for(int a=0;a<4;a++)for(int b=0;b<4;b++)for(int c=0;c<4;c++)for(int d=0;d<4;d++)
    if(a!=b&&a!=c&&a!=d&&b!=c&&b!=d&&c!=d){ps[np][0]=a;ps[np][1]=b;ps[np][2]=c;ps[np][3]=d;np++;}
  for(int q=0;q<24;q++)for(int c=0;c<16;c++)for(int f=0;f<65536;f++) T[q*16+c][f]=tr(f,ps[q],c);
  static uint16_t B[65536]; int nb=0;
  for(int f=0;f<0x8000;f++) if(C[f]==7 && __builtin_popcount(f)==8) B[nb++]=f;
  printf("normalized balanced cost-7 functions: %d (all balanced cost-7 functions: %d)\n",nb,2*nb);
  /* classes of balanced cost-7 functions under the 384 input maps and complementation */
  static uint8_t seen[65536]; int ncl=0;
  for(int i=0;i<nb;i++){ uint16_t f=B[i]; if(seen[f]) continue; ncl++; uint16_t m=0xFFFF;
    for(int g=0;g<384;g++){ uint16_t h=T[g][f]; seen[h]=seen[(uint16_t)~h]=1; if(h<m)m=h; if((uint16_t)~h<m)m=~h; }
    printf("  class with least truth table %04x\n",m); }
  printf("classes: %d\n",ncl);
  long tuples=0, orbits=0, fixsum=0;
  for(int a=0;a<nb;a++)for(int b=a+1;b<nb;b++){ uint16_t f1=B[a],f2=B[b];
    if(__builtin_popcount(f1&f2)!=4) continue;
    for(int c=b+1;c<nb;c++){ uint16_t f3=B[c];
      if(__builtin_popcount(f1&f3)!=4||__builtin_popcount(f2&f3)!=4||__builtin_popcount(f1&f2&f3)!=2) continue;
      for(int d=c+1;d<nb;d++){ uint16_t f4=B[d];
        /* bijection: the 16 output vectors are distinct */
        int used=0, ok=1;
        for(int x=0;x<16&&ok;x++){ int v=(((f1>>x)&1)<<3)|(((f2>>x)&1)<<2)|(((f3>>x)&1)<<1)|((f4>>x)&1);
          if(used&(1<<v)) ok=0; used|=1<<v; }
        if(!ok) continue;
        tuples++;
        uint16_t me[4]={f1,f2,f3,f4}; int least=1;
        for(int g=1;g<384&&least;g++){ if(mode==1&&(g%16)!=0) continue; if(mode==2&&g>=16) continue; uint16_t t[4]; for(int i=0;i<4;i++) t[i]=norm(T[g][me[i]]);
          qsort(t,4,2,cmp16);
          for(int i=0;i<4;i++){ if(t[i]<me[i]){least=0;break;} if(t[i]>me[i]) break; } }
        orbits+=least;
        if(mode==0) for(int g=0;g<384;g++){ uint16_t t[4]; for(int i=0;i<4;i++) t[i]=norm(T[g][me[i]]);
          qsort(t,4,2,cmp16); fixsum+=(t[0]==me[0]&&t[1]==me[1]&&t[2]==me[2]&&t[3]==me[3]); }
      }}}
  printf("S-boxes as sorted normalized coordinate sets: %ld (ordered S-boxes: %ld)\n",tuples,tuples*24*16);
  printf("classes under permutation/complementation of inputs and outputs: %ld\n",orbits);
  if(mode==0) printf("Burnside check: sum of fixed points / 384 = %ld remainder %ld\n",fixsum/384,fixsum%384);
  return 0;}

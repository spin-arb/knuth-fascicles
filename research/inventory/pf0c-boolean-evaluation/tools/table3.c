/* pf0c Table 3 (p.19): number of 4-variable partial functions with d don't-cares and cost c,
   where the cost of a partial function is the least C(f) over its completions (p.18).
   Input: c4exact.bin, one exact cost byte per truth table, written by analyse_n4.py. Patterns are base-3 numbers with 16 digits
   (0, 1, 2 = don't-care); replacing a digit 2 by 0 or 1 gives a smaller index, so one ascending
   pass computes every minimum. Usage: table3 C4EXACTBIN */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){
  static uint8_t C[65536]; FILE*fi=fopen(argv[1],"rb"); if(fread(C,1,65536,fi)!=65536) return 1;
  fclose(fi);
  long P=43046721; uint8_t*cost=malloc(P);
  long pw[16]; pw[0]=1; for(int i=1;i<16;i++) pw[i]=pw[i-1]*3;
  static long cnt[17][8];
  for(long p=0;p<P;p++){
    long q=p; int star=-1, d=0, f=0;
    for(int i=0;i<16;i++){ int dg=q%3; q/=3; if(dg==2){ if(star<0) star=i; d++; } else if(dg==1) f|=1<<i; }
    uint8_t c;
    if(star<0) c=C[f];
    else { uint8_t a=cost[p-2*pw[star]], b=cost[p-pw[star]]; c=a<b?a:b; }
    if(c>7) return 2; cost[p]=c; cnt[d][c]++;
  }
  for(int d=0;d<=16;d++){ printf("d=%d",d); for(int c=0;c<=7;c++) printf(" %ld",cnt[d][c]); printf("\n"); }
  return 0;}

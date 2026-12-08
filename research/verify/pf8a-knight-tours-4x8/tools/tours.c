/* M1: enumerate all directed knight's tours of the 4x8 board.
   Cells row-major 0..31 (r*8+c). For each tour: starting cell, closed?,
   number of cycles of the permutation k -> t_k. Output summary only,
   plus the tours attaining the maximum cycle count. */
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#define R 4
#define C 8
#define N (R*C)
static int adj[N][8], deg[N];
static int path[N];
static long long bystart[N], closed_cnt, cyc_hist[N+1];
static int best = 0; static int bestpaths[64][N]; static int nbest = 0;
static int cycles(void){ int seen[N]; memset(seen,0,sizeof seen); int c=0;
  for(int i=0;i<N;i++) if(!seen[i]){ c++; int j=i; while(!seen[j]){ seen[j]=1; j=path[j]; } } return c; }
static int isadj(int a,int b){ for(int i=0;i<deg[a];i++) if(adj[a][i]==b) return 1; return 0; }
static void dfs(int v,int depth,uint32_t vis){
  path[depth]=v;
  if(depth==N-1){ bystart[path[0]]++; if(isadj(v,path[0])) closed_cnt++;
    int c=cycles(); cyc_hist[c]++;
    if(c>best){best=c;nbest=0;} if(c==best && nbest<64) memcpy(bestpaths[nbest++],path,sizeof path);
    return; }
  for(int i=0;i<deg[v];i++){ int w=adj[v][i]; if(!(vis>>w&1)) dfs(w,depth+1,vis|(1u<<w)); }
}
int main(void){
  int dr[8]={1,2,2,1,-1,-2,-2,-1}, dc[8]={2,1,-1,-2,-2,-1,1,2};
  for(int r=0;r<R;r++)for(int c=0;c<C;c++){int v=r*C+c;deg[v]=0;
    for(int k=0;k<8;k++){int rr=r+dr[k],cc=c+dc[k]; if(rr>=0&&rr<R&&cc>=0&&cc<C) adj[v][deg[v]++]=rr*C+cc;}}
  for(int s=0;s<N;s++) dfs(s,0,1u<<s);
  long long tot=0; for(int s=0;s<N;s++) tot+=bystart[s];
  printf("total\t%lld\nclosed\t%lld\n",tot,closed_cnt);
  for(int r=0;r<R;r++){printf("row%d",r+1);for(int c=0;c<C;c++)printf("\t%lld",bystart[r*C+c]);printf("\n");}
  for(int c=1;c<=N;c++) if(cyc_hist[c]) printf("cycles=%d\t%lld\n",c,cyc_hist[c]);
  printf("max_cycles\t%d\tattained_by\t%d\n",best,nbest);
  for(int i=0;i<nbest;i++){printf("tour");for(int k=0;k<N;k++)printf(" %d",bestpaths[i][k]);printf("\n");}
  return 0;
}

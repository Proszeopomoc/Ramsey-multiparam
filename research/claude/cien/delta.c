// Niezależna kontrola „wzoru cienia”: Δ(G) = min po x ∈ {0,1}^n [ #czerwonych K_{s-1} wśród x=1 + #niebieskich K_{t-1} wśród x=0 ]
// czyli najmniejsza liczba jednokolorowych klik K_s / K_t powstających po dołożeniu jednego wierzchołka.
// Gałęzie i ograniczenia: przy przypisaniu wierzchołka u liczymy nowe kliki zawierające u; obcinamy, gdy koszt przekracza budżet.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; int N,S,T,B,found,BMAX=12; u64 R[64],Bl[64];
static int pc(u64 x){return __builtin_popcountll(x);}
static long cntK(u64 P,int k,const u64*adj,long cap){if(k==0)return 1;if(pc(P)<k)return 0;long c=0;while(P&&c<=cap){int v=__builtin_ctzll(P);P&=P-1;c+=cntK(P&adj[v],k-1,adj,cap-c);}return c;}
static void dfs(int u,u64 red,u64 blue,int cost){
  if(found)return; if(u==N){found=1;return;}
  u64 b=1ULL<<u;
  long cr=cntK(red&R[u],S-2,R,B-cost); if(cost+cr<=B) dfs(u+1,red|b,blue,cost+cr);
  long cb=cntK(blue&Bl[u],T-2,Bl,B-cost); if(!found&&cost+cb<=B) dfs(u+1,red,blue|b,cost+cb);
}
int main(int argc,char**argv){S=atoi(argv[1]);T=atoi(argv[2]);if(argc>3)BMAX=atoi(argv[3]);char s[1000];int hist[16]={0};long ng=0;
 while(fgets(s,1000,stdin)){if(s[0]<63)continue;N=s[0]-63;memset(R,0,sizeof R);memset(Bl,0,sizeof Bl);int k=0,b[2000],nb=0;
  for(char*p=s+1;*p>=63;p++){int v=*p-63;for(int q=5;q>=0;q--)b[nb++]=(v>>q)&1;}
  for(int j=1;j<N;j++)for(int i=0;i<j;i++){if(b[k++]){R[i]|=1ULL<<j;R[j]|=1ULL<<i;}else{Bl[i]|=1ULL<<j;Bl[j]|=1ULL<<i;}}
  int d=-1;for(B=0;B<BMAX;B++){found=0;dfs(0,0,0,0);if(found){d=B;break;}}
  ng++;if(d>=0)hist[d]++;else hist[15]++;printf("graf %ld: Δ=%d\n",ng,d);fflush(stdout);}
 printf("(%d,%d): grafów %ld, rozkład Δ:",S,T,ng);for(int i=0;i<16;i++)if(hist[i])printf(" Δ=%d:%d",i==15?99:i,hist[i]);printf("\n");}

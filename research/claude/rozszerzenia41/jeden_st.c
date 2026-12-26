// „(n+1) × n”: ile dołożeń jednego wierzchołka ma każdy graf z katalogu (s,t,n)? (0 dla wszystkich = brak grafu (s,t,n+1) z podgrafem z katalogu)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; int N,S,T; u64 R[64],Bl[64]; long cnt;
static int pc(u64 x){return __builtin_popcountll(x);}
static int hasK(u64 P,int k,const u64*adj){if(k<=0)return 1;if(pc(P)<k)return 0;while(P){int v=__builtin_ctzll(P);P&=P-1;if(hasK(P&adj[v],k-1,adj))return 1;}return 0;}
static void dfs(int u,u64 red,u64 blue){if(u==N){cnt++;return;}u64 b=1ULL<<u;
 if(!hasK(red&R[u],S-2,R))dfs(u+1,red|b,blue); if(!hasK(blue&Bl[u],T-2,Bl))dfs(u+1,red,blue|b);}
int main(int argc,char**argv){S=atoi(argv[1]);T=atoi(argv[2]);char s[1000];long ng=0,tot=0;
 while(fgets(s,1000,stdin)){if(s[0]<63)continue;N=s[0]-63;memset(R,0,sizeof R);memset(Bl,0,sizeof Bl);int k=0,b[2000],nb=0;
  for(char*p=s+1;*p>=63;p++){int v=*p-63;for(int q=5;q>=0;q--)b[nb++]=(v>>q)&1;}
  for(int j=1;j<N;j++)for(int i=0;i<j;i++){if(b[k++]){R[i]|=1ULL<<j;R[j]|=1ULL<<i;}else{Bl[i]|=1ULL<<j;Bl[j]|=1ULL<<i;}}
  cnt=0;dfs(0,0,0);ng++;tot+=cnt;}
 printf("(%d,%d): grafów %ld na %d w., dołożeń jednego wierzchołka razem: %ld\n",S,T,ng,N,tot);}

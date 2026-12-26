// Uogólnienie dwa.c na (s,t): kalibracja metody „43 × 41” na rodzinach z dokładnie znanym R.
// Wejście: katalog grafów (s,t,n) (czerwone = krawędzie). Dla każdego podgrafu n−1: wszystkie dołożenia jednego wierzchołka,
// wypis masek (E ...) oraz liczba par dających graf (s,t,n+1).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; int N,S,T; u64 R[64],Bl[64]; u64 *ext; long next_,cap=4000000;
static int pc(u64 x){return __builtin_popcountll(x);}
static int hasK(u64 P,int k,const u64*adj){if(k<=0)return 1;if(pc(P)<k)return 0;while(P){int v=__builtin_ctzll(P);P&=P-1;if(hasK(P&adj[v],k-1,adj))return 1;}return 0;}
static void dfs(int u,u64 red,u64 blue){
  if(next_>=cap)return; if(u==N){ext[next_++]=red;return;}
  u64 b=1ULL<<u;
  if(!hasK(red&R[u],S-2,R)) dfs(u+1,red|b,blue);   // brak czerwonej K_{s-1} wśród czerwonych sąsiadów
  if(!hasK(blue&Bl[u],T-2,Bl)) dfs(u+1,red,blue|b);
}
int main(int argc,char**argv){
  S=atoi(argv[1]);T=atoi(argv[2]);char s[1000];long ng=0,tot=0,pairs=0;long long sumE=0;int maxE=0;ext=malloc(sizeof(u64)*cap);
  FILE*eo=fopen(argv[3],"w");
  while(fgets(s,1000,stdin)){
    if(s[0]<63)continue;int n=s[0]-63;static int A[64][64];memset(A,0,sizeof A);int k=0,b[2000],nb=0;
    for(char*p=s+1;*p>=63;p++){int v=*p-63;for(int q=5;q>=0;q--)b[nb++]=(v>>q)&1;}
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){A[i][j]=A[j][i]=b[k++];}
    ng++;
    for(int del=0;del<n;del++){
      N=n-1;int id[64],m=0;for(int i=0;i<n;i++)if(i!=del)id[m++]=i;
      for(int i=0;i<N;i++){R[i]=Bl[i]=0;for(int j=0;j<N;j++)if(i!=j){if(A[id[i]][id[j]])R[i]|=1ULL<<j;else Bl[i]|=1ULL<<j;}}
      next_=0;dfs(0,0,0);tot++;sumE+=next_;if(next_>maxE)maxE=next_;
      for(long a=0;a<next_;a++)fprintf(eo,"E %ld %d %llx\n",ng,del,(unsigned long long)ext[a]);
      u64 full=(1ULL<<N)-1;
      for(long a=0;a<next_;a++)for(long c=a;c<next_;c++){
        int redok=!hasK(ext[a]&ext[c],S-2,R), blueok=!hasK((full&~ext[a])&(full&~ext[c]),T-2,Bl);
        if(redok||blueok)pairs++;
      }
    }
  }
  fclose(eo);
  printf("(%d,%d): grafów %ld, podgrafów n-1: %ld, rozszerzeń %lld (max %d), par dających graf na n+1: %ld\n",S,T,ng,tot,sumE,maxE,pairs);
}

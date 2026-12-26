// „43 × 41”: z każdego grafu (5,5,42) z katalogu usuwamy wierzchołek, dostając graf G na 41 wierzchołkach.
// Wyliczamy WSZYSTKIE sposoby dołożenia jednego wierzchołka do G (bez jednokolorowej K5), czyli zbiór E masek czerwonych sąsiadów.
// Potem sprawdzamy, czy dwa takie wierzchołki x,y (z E, także różne od usuniętego) da się dołożyć RAZEM, z krawędzią xy czerwoną albo niebieską.
// Taka para dałaby graf (5,5,43), czyli kontrprzykład na R(5,5)=43. Nowe wierzchołki mogą dawać grafy (5,5,42) SPOZA katalogu.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; int N; u64 R[64],Bl[64]; u64 *ext; long next_,cap=2000000;
static int pc(u64 x){return __builtin_popcountll(x);}
static int hasK(u64 P,int k,const u64*adj){if(k==0)return 1;if(pc(P)<k)return 0;while(P){int v=__builtin_ctzll(P);P&=P-1;if(hasK(P&adj[v],k-1,adj))return 1;}return 0;}
// dfs po wierzchołkach G: wybór koloru krawędzi do nowego wierzchołka, z obcinaniem: czerwoni sąsiedzi nie mogą zawierać czerwonej K4, niebiescy niebieskiej K4
static void dfs(int u,u64 red,u64 blue){
  if(next_>=cap)return;
  if(u==N){ext[next_++]=red;return;}
  u64 b=1ULL<<u;
  if(!hasK(red&R[u],3,R)) dfs(u+1,red|b,blue);      // dodanie u do czerwonych: czy u z czerwoną K3 wśród czerwonych sąsiadów tworzy K4
  if(!hasK(blue&Bl[u],3,Bl)) dfs(u+1,red,blue|b);
}
static int tri(u64 P,const u64*adj){return hasK(P,3,adj);}
int main(){
  char s[1000];long ng=0,tot41=0,pairs_ok=0;long long sumE=0;int maxE=0;
  ext=malloc(sizeof(u64)*cap);
  while(fgets(s,1000,stdin)){
    if(s[0]<63)continue;int n=s[0]-63;int A[64][64];memset(A,0,sizeof A);int k=0,b[2000],nb=0;
    for(char*p=s+1;*p>=63;p++){int v=*p-63;for(int q=5;q>=0;q--)b[nb++]=(v>>q)&1;}
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){A[i][j]=A[j][i]=b[k++];}
    ng++;
    for(int del=0;del<n;del++){
      N=n-1;int id[64],m=0;for(int i=0;i<n;i++)if(i!=del)id[m++]=i;
      for(int i=0;i<N;i++){R[i]=Bl[i]=0;for(int j=0;j<N;j++)if(i!=j){if(A[id[i]][id[j]])R[i]|=1ULL<<j;else Bl[i]|=1ULL<<j;}}
      next_=0;dfs(0,0,0);tot41++;sumE+=next_;if(next_>maxE)maxE=next_;
      u64 full=(1ULL<<N)-1;
      for(long a=0;a<next_;a++)printf("E %ld %d %llx\n",ng,del,(unsigned long long)ext[a]);
      for(long a=0;a<next_;a++)for(long c=a;c<next_;c++){
        u64 Xa=ext[a],Xc=ext[c];
        int redok=!tri(Xa&Xc,R);           // krawędź xy czerwona: brak czerwonej K3 we wspólnych czerwonych sąsiadach
        int blueok=!tri((full&~Xa)&(full&~Xc),Bl);
        if(redok||blueok){pairs_ok++;printf("ZNALEZIONO! graf %ld, usunięty %d, maski %llx %llx, xy %s\n",ng,del,(unsigned long long)Xa,(unsigned long long)Xc,redok?"czerwona":"niebieska");fflush(stdout);}
      }
    }
    if(ng%20==0){fprintf(stderr,"grafów %ld, podgrafów 41: %ld, średnio rozszerzeń %.1f, max %d\n",ng,tot41,(double)sumE/tot41,maxE);}
  }
  printf("grafów 42: %ld, podgrafów 41: %ld, rozszerzeń razem %lld (max %d), par dających (5,5,43): %ld\n",ng,tot41,sumE,maxE,pairs_ok);
}

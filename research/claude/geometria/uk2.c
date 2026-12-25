// Najlepszy "ukryty okrąg": szukamy numeracji wierzchołków (permutacji), przy której
// kolor krawędzi jak najczęściej zależy tylko od odległości na okręgu (jak w grafie cyklicznym).
// Koszt = liczba krawędzi niezgodnych z kolorem większościowym swojej odległości. Wyżarzanie.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define N 42
int A[N][N],P[N],cnt[N/2+1][2];
int dist(int a,int b){int d=abs(a-b);return d<N-d?d:N-d;}
int cost(){int c=0;for(int d=1;d<=N/2;d++)c+=cnt[d][0]<cnt[d][1]?cnt[d][0]:cnt[d][1];return c;}
void build(){memset(cnt,0,sizeof cnt);for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)cnt[dist(P[i],P[j])][A[i][j]]++;}
void moveswap(int u,int v,int s){for(int w=0;w<N;w++)if(w!=u&&w!=v){cnt[dist(P[u],P[w])][A[u][w]]+=s;cnt[dist(P[v],P[w])][A[v][w]]+=s;}}
int main(int argc,char**argv){
  char line[1000];int seed=atoi(argv[1]);srand(seed);
  while(fgets(line,1000,stdin)){
    int k=0,bits[1000],nb=0;for(char*c=line+1;*c>=63;c++){int v=*c-63;for(int b=5;b>=0;b--)bits[nb++]=(v>>b)&1;}
    for(int j=1;j<N;j++)for(int i=0;i<j;i++){A[i][j]=A[j][i]=bits[k++];}
    int best=1<<30,BP[N];
    for(int r=0;r<4;r++){
      for(int i=0;i<N;i++)P[i]=i; for(int i=N-1;i>0;i--){int j=rand()%(i+1);int t=P[i];P[i]=P[j];P[j]=t;}
      build();int c=cost();double T=6;
      for(long it=0;it<400000;it++){
        int u=rand()%N,v=rand()%N;if(u==v)continue;
        moveswap(u,v,-1);int t=P[u];P[u]=P[v];P[v]=t;moveswap(u,v,1);
        int c2=cost();
        if(c2<=c||exp((c-c2)/T)>rand()/(double)RAND_MAX)c=c2;
        else{moveswap(u,v,-1);t=P[u];P[u]=P[v];P[v]=t;moveswap(u,v,1);}
        T*=0.99998; if(c<best){best=c;memcpy(BP,P,sizeof P);}
      }
    }
    memcpy(P,BP,sizeof P);build();printf("%d\n",cost());
    printf("kolor wiekszosciowy wg odleglosci (1..21):");for(int d=1;d<=N/2;d++)printf(" %d:%c(%d/%d)",d,cnt[d][1]>cnt[d][0]?'C':'n',cnt[d][0]<cnt[d][1]?cnt[d][0]:cnt[d][1],cnt[d][0]+cnt[d][1]);printf("\n");
    int bad[N]={0};for(int i=0;i<N;i++)for(int j=0;j<N;j++)if(i!=j){int d=dist(P[i],P[j]);int maj=cnt[d][1]>cnt[d][0];if(A[i][j]!=maj)bad[P[i]]++;}
    printf("niezgodnosci na pozycji okregu:");for(int i=0;i<N;i++)printf(" %d",bad[i]);printf("\n");
  }
}

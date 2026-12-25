// Dla każdego wierzchołka grafów (5,5,42): czerwony stopień d, krawędzie czerwone w czerwonym sąsiedztwie (graf (4,5,d)).
#include <stdio.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; int n; u64 G[2][64];
static inline int pc(u64 x){return __builtin_popcountll(x);}
int mx[2][64],mn[2][64],cnt[64];
int main(){char s[1000];memset(mn,99,sizeof mn);while(fgets(s,1000,stdin)){if(s[0]<63)continue;n=s[0]-63;memset(G,0,sizeof G);int k=0,b[2000],nb=0;for(char*p=s+1;*p>=63;p++){int v=*p-63;for(int q=5;q>=0;q--)b[nb++]=(v>>q)&1;}
for(int j=1;j<n;j++)for(int i=0;i<j;i++){int c=b[k++];G[c][i]|=1ULL<<j;G[c][j]|=1ULL<<i;}
for(int c=0;c<2;c++)for(int v=0;v<n;v++){u64 N=G[c][v];int d=pc(N);long e=0;for(u64 x=N;x;x&=x-1){int u=__builtin_ctzll(x);e+=pc(G[c][u]&N);}e/=2;cnt[d]++;if(e>mx[0][d])mx[0][d]=e;if(e<mn[0][d])mn[0][d]=e;}}
for(int d=17;d<=24;d++)if(cnt[d])printf("d=%d: wystąpień %d, krawędzi w sąsiedztwie min %d max %d\n",d,cnt[d],mn[0][d],mx[0][d]);}

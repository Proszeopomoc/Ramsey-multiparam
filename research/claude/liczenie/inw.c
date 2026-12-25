// Niezmienniki 328 grafów (5,5,42): stopnie, krawędzie, trójkąty i K4 w obu kolorach.
#include <stdio.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; int n; u64 G[2][64];
static inline int pc(u64 x){return __builtin_popcountll(x);}
long tri(int c){long t=0;for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)if(G[c][a]>>b&1)t+=pc(G[c][a]&G[c][b]&~((2ULL<<b)-1));return t;}
long k4(int c){long t=0;for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)if(G[c][a]>>b&1){u64 C=G[c][a]&G[c][b]&~((2ULL<<b)-1);for(u64 x=C;x;x&=x-1){int d=__builtin_ctzll(x);t+=pc(C&G[c][d]&~((2ULL<<d)-1));}}return t;}
int main(){char s[1000];printf("dmin dmax kraw_cz tr_cz tr_nb K4_cz K4_nb\n");while(fgets(s,1000,stdin)){if(s[0]<63)continue;n=s[0]-63;memset(G,0,sizeof G);int k=0,b[2000],nb=0;for(char*p=s+1;*p>=63;p++){int v=*p-63;for(int q=5;q>=0;q--)b[nb++]=(v>>q)&1;}
for(int j=1;j<n;j++)for(int i=0;i<j;i++){int c=b[k++];G[c][i]|=1ULL<<j;G[c][j]|=1ULL<<i;}
int dmin=99,dmax=0;long e=0;for(int v=0;v<n;v++){int d=pc(G[1][v]);e+=d;if(d<dmin)dmin=d;if(d>dmax)dmax=d;}
printf("%d %d %ld %ld %ld %ld %ld\n",dmin,dmax,e/2,tri(1),tri(0),k4(1),k4(0));}}

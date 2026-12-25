// Dla grafów (5,5,42) z katalogu: czy któryś kolor zawiera K(3,3,2)? (liczba kopii w kolorze 1 i 0)
#include <stdio.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; int n; u64 G[2][64];
static inline int pc(u64 x){return __builtin_popcountll(x);}
long cnt(int c){long tot=0;for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){u64 N=G[c][u]&G[c][v];if(pc(N)<6)continue;int id[64],m=0;for(u64 t=N;t;t&=t-1)id[m++]=__builtin_ctzll(t);
for(int i=0;i<m;i++)for(int j=i+1;j<m;j++)for(int k=j+1;k<m;k++){u64 X=N&G[c][id[i]]&G[c][id[j]]&G[c][id[k]];int x=pc(X);if(x>=3)tot+=(long)x*(x-1)*(x-2)/6;}}return tot;}
int main(){char s[1000];int z=0,lin=0;while(fgets(s,1000,stdin)){if(s[0]<63)continue;n=s[0]-63;memset(G,0,sizeof G);int k=0,b[2000],nb=0;for(char*p=s+1;*p>=63;p++){int v=*p-63;for(int q=5;q>=0;q--)b[nb++]=(v>>q)&1;}
for(int j=1;j<n;j++)for(int i=0;i<j;i++){int c=b[k++];G[c][i]|=1ULL<<j;G[c][j]|=1ULL<<i;}
long a=cnt(1),d=cnt(0);lin++;if(a==0&&d==0)z++;if(lin<=3)printf("graf %d: K(3,3,2) czerwone %ld, niebieskie %ld\n",lin,a,d);}
printf("grafów %d, bez jednokolorowego K(3,3,2): %d\n",lin,z);}

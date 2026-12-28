// Ile krawędzi grafu na granicy można przekolorować bez powstania zakazanej kliki („miękkie krawędzie”)?
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
typedef uint64_t u64; int n,S,T; u64 A[2][64];
static int has(int c,u64 P,int k){if(k==0)return 1;while(P){int v=__builtin_ctzll(P);P&=P-1;if(__builtin_popcountll(P&A[c][v])>=k-1&&has(c,P&A[c][v],k-1))return 1;}return 0;}
int main(int argc,char**argv){S=atoi(argv[1]);T=atoi(argv[2]);char l[2000];long g=0,tot=0,mx=0,mn=1<<30,zer=0;
 while(fgets(l,2000,stdin)){if(l[0]<63)continue;n=l[0]-63;memset(A,0,sizeof A);int b[3000],nb=0,k=0;
  for(char*p=l+1;*p>=63;p++){int v=*p-63;for(int q=5;q>=0;q--)b[nb++]=(v>>q)&1;}
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){int c=b[k++]?0:1;A[c][i]|=1ULL<<j;A[c][j]|=1ULL<<i;}
  long s=0;for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){int c=(A[0][u]>>v&1)?0:1,nc=1-c;int K=nc==0?S:T;
    A[c][u]&=~(1ULL<<v);A[c][v]&=~(1ULL<<u);if(!has(nc,A[nc][u]&A[nc][v],K-2))s++;A[c][u]|=1ULL<<v;A[c][v]|=1ULL<<u;}
  g++;tot+=s;if(s>mx)mx=s;if(s<mn)mn=s;if(s==0)zer++;}
 printf("(%d,%d) n=%d: grafów %ld, miękkich krawędzi na graf: min %ld, średnio %.2f, max %ld (z %d); grafów bez żadnej miękkiej: %ld\n",S,T,n,g,mn,(double)tot/g,mx,n*(n-1)/2,zer);}

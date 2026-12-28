// Skupiska rozwiązań (Claude, 28.12.2026): dla każdego grafu katalogu wypisuje grafy powstałe
// przez zmianę koloru jednej „miękkiej” krawędzi (wynik nadal bez czerwonej K_S i niebieskiej K_T).
// Wejście: graph6 na stdin. Wyjście: plik idx (numer grafu źródłowego) i plik g6 (graf po zmianie).
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
typedef uint64_t u64; int n,S,T; u64 A[2][64];
static int has(int c,u64 P,int k){if(k==0)return 1;while(P){int v=__builtin_ctzll(P);P&=P-1;if(__builtin_popcountll(P&A[c][v])>=k-1&&has(c,P&A[c][v],k-1))return 1;}return 0;}
static void out6(FILE*f){char s[1200];int k=0,bits=0,cnt=0;s[k++]=63+n;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){bits=(bits<<1)|(int)(A[0][i]>>j&1);if(++cnt==6){s[k++]=63+bits;bits=0;cnt=0;}}
 if(cnt){bits<<=(6-cnt);s[k++]=63+bits;}s[k]=0;fprintf(f,"%s\n",s);}
int main(int argc,char**argv){S=atoi(argv[1]);T=atoi(argv[2]);FILE*fi=fopen(argv[3],"w"),*fg=fopen(argv[4],"w");
 char l[2000];long g=0;
 while(fgets(l,2000,stdin)){if(l[0]<63)continue;n=l[0]-63;memset(A,0,sizeof A);int b[3000],nb=0,k=0;
  for(char*p=l+1;*p>=63;p++){int v=*p-63;for(int q=5;q>=0;q--)b[nb++]=(v>>q)&1;}
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){int c=b[k++]?0:1;A[c][i]|=1ULL<<j;A[c][j]|=1ULL<<i;}
  for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){int c=(A[0][u]>>v&1)?0:1,nc=1-c;int K=nc==0?S:T;
    A[c][u]&=~(1ULL<<v);A[c][v]&=~(1ULL<<u);
    if(!has(nc,A[nc][u]&A[nc][v],K-2)){A[nc][u]|=1ULL<<v;A[nc][v]|=1ULL<<u;fprintf(fi,"%ld\n",g);out6(fg);A[nc][u]&=~(1ULL<<v);A[nc][v]&=~(1ULL<<u);}
    A[c][u]|=1ULL<<v;A[c][v]|=1ULL<<u;}
  g++;}
 fclose(fi);fclose(fg);fprintf(stderr,"grafów %ld\n",g);}

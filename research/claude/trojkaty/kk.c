// Dla każdego grafu: liczby jednokolorowych K1..K5 (czerwonych i niebieskich) oraz dla każdego wierzchołka
// liczba krawędzi i trójkątów w jego czerwonym i niebieskim sąsiedztwie. Wyjście: jedna linia na graf.
#include <stdio.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; int N; u64 A[2][64];
static long cnt(int c,u64 P,int k){if(k==0)return 1;long s=0;while(P){int v=__builtin_ctzll(P);P&=P-1;s+=cnt(c,P&A[c][v],k-1);}return s;}
int main(){char l[2000];while(fgets(l,2000,stdin)){if(l[0]<63)continue;N=l[0]-63;memset(A,0,sizeof A);int b[3000],nb=0,k=0;
 for(char*p=l+1;*p>=63;p++){int v=*p-63;for(int q=5;q>=0;q--)b[nb++]=(v>>q)&1;}
 for(int j=1;j<N;j++)for(int i=0;i<j;i++){int c=b[k++]?0:1;A[c][i]|=1ULL<<j;A[c][j]|=1ULL<<i;}
 u64 all=(N==64)?~0ULL:((1ULL<<N)-1);
 for(int c=0;c<2;c++)for(int kk=1;kk<=5;kk++)printf("%ld ",cnt(c,all,kk));
 printf("|");
 for(int v=0;v<N;v++)for(int c=0;c<2;c++){u64 P=A[c][v];printf(" %d,%ld,%ld",__builtin_popcountll(P),cnt(c,P,2),cnt(c,P,3));}
 printf("\n");}}

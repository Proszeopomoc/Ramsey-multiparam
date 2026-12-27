// Dolne oszacowania T(4,5,23) i T(4,5,22): usuwamy z grafów (4,5,24) 1 lub 2 wierzchołki o najmniejszej liczbie trójkątów.
// Usunięcie wierzchołka zachowuje brak K4 i brak niezależnego 5-zbioru, więc wynik to prawdziwy graf (4,5,23) / (4,5,22).
#include <stdio.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; int N; u64 A[64];
static long tri(u64 S){long s=0;u64 P=S;while(P){int a=__builtin_ctzll(P);P&=P-1;u64 Q=A[a]&P;while(Q){int b=__builtin_ctzll(Q);Q&=Q-1;s+=__builtin_popcountll(A[a]&A[b]&Q);}}return s;}
int main(){char l[200];long b23=0,b22=0;while(fgets(l,200,stdin)){if(l[0]<63)continue;N=l[0]-63;memset(A,0,sizeof A);int b[400],nb=0,k=0;
 for(char*p=l+1;*p>=63;p++){int v=*p-63;for(int q=5;q>=0;q--)b[nb++]=(v>>q)&1;}
 for(int j=1;j<N;j++)for(int i=0;i<j;i++)if(b[k++]){A[i]|=1ULL<<j;A[j]|=1ULL<<i;}
 u64 all=(1ULL<<N)-1;
 for(int v=0;v<N;v++){long t=tri(all&~(1ULL<<v));if(t>b23)b23=t;
  for(int w=v+1;w<N;w++){long t2=tri(all&~(1ULL<<v)&~(1ULL<<w));if(t2>b22)b22=t2;}}}
 printf("T(4,5,23) >= %ld, T(4,5,22) >= %ld\n",b23,b22);}

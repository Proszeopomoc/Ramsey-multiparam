/* Claude, 1.01.2027. rozsz s t T < grafy_n.g6 > grafy_(n+1).g6
   Wszystkie rozszerzenia o jeden wierzchołek, w których #czerwonych K_s + #niebieskich K_t <= T (krawędź g6 = czerwona).
   Zupełność łańcucha: suma po v liczby zakazanych klik w G-v to <= (n-min(s,t))*f(G), więc któryś G-v ma
   <= floor(f(G)(n-min)/n); dlatego lista dla (n,T) powstaje z listy dla (n-1, floor(T(n-min)/n)). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned u32;
static int *tab[2][8];
static void licz(int c,int k,int n,u32*adj){ /* tab[c][j][X] = liczba K_j koloru c w X, j=1..k */
  u32 N=1u<<n;
  for(u32 X=0;X<N;X++) tab[c][1][X]=__builtin_popcount(X);
  for(int j=2;j<=k;j++){ tab[c][j][0]=0;
    for(u32 X=1;X<N;X++){u32 l=X&-X; int i=__builtin_ctz(X); tab[c][j][X]=tab[c][j][X^l]+tab[c][j-1][(X^l)&adj[i]];}}
}
int main(int ac,char**av){
  int s=atoi(av[1]),t=atoi(av[2]),T=atoi(av[3]); char L[256];
  for(int c=0;c<2;c++)for(int j=1;j<8;j++)tab[c][j]=malloc(sizeof(int)<<18);
  while(fgets(L,sizeof L,stdin)){
    int n=L[0]-63; u32 a[32]={0},b[32]; int bit=0;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++,bit++) if(((L[1+bit/6]-63)>>(5-bit%6))&1){a[i]|=1u<<j;a[j]|=1u<<i;}
    u32 F=(1u<<n)-1; for(int i=0;i<n;i++) b[i]=F&~a[i]&~(1u<<i);
    licz(0,s,n,a); licz(1,t,n,b);
    int baza=tab[0][s][F]+tab[1][t][F]; if(baza>T) continue;
    for(u32 X=0;X<=F;X++) if(baza+tab[0][s-1][X]+tab[1][t-1][F^X]<=T){
      int m=n+1; char o[64]; int p=0,ac6=0,nb=0; o[p++]=63+m;
      for(int j=1;j<m;j++)for(int i=0;i<j;i++){int e=(j<n)?(a[i]>>j)&1:(X>>i)&1; ac6=ac6*2+e; if(++nb==6){o[p++]=63+ac6;ac6=nb=0;}}
      if(nb){o[p++]=63+(ac6<<(6-nb));} o[p++]='\n'; fwrite(o,1,p,stdout);
    }
  }
}

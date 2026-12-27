// Wyżarzanie: kolorowanie K_n z minimalną liczbą jednokolorowych K5. Zmiana krawędzi uv: ubywa K5 starego koloru
// (= trójkąty starego koloru w części wspólnej sąsiedztw), przybywa K5 nowego koloru. Wypisuje graph6 czerwonego grafu, gdy osiągnie 0.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef uint64_t u64; int n; u64 A[2][64];
static unsigned long long r=88172645463325252ULL; static u64 X(){r^=r<<13;r^=r>>7;r^=r<<17;return r;}
static int tri(int c,u64 S){int t=0;while(S){int a=__builtin_ctzll(S);S&=S-1;u64 T=S&A[c][a];while(T){int b=__builtin_ctzll(T);T&=T-1;t+=__builtin_popcountll(T&A[c][b]);}}return t;}
static long k5(int c){long s=0;for(int a=0;a<n;a++){u64 P=A[c][a]&(~0ULL<<(a+1));while(P){int b=__builtin_ctzll(P);P&=P-1;s+=tri(c,A[c][a]&A[c][b]&(~0ULL<<(b+1)));}}return s;}
int main(int argc,char**argv){n=atoi(argv[1]);long it=atol(argv[2]);int runs=atoi(argv[3]);r+=atoi(argv[4])*1000003ULL;
 for(int run=0;run<runs;run++){for(int c=0;c<2;c++)for(int i=0;i<n;i++)A[c][i]=0;
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){int c=X()&1;A[c][i]|=1ULL<<j;A[c][j]|=1ULL<<i;}
  long cur=k5(0)+k5(1);
  for(long t=0;t<it&&cur>0;t++){double T=2.0*(1-(double)t/it)+0.05;int u=X()%n,v=X()%n;if(u==v)continue;int c=(A[0][u]>>v&1)?0:1;
   int d=tri(1-c,A[1-c][u]&A[1-c][v])-tri(c,A[c][u]&A[c][v]);
   if(d<=0||exp(-d/T)*4294967296.0>(X()&0xffffffff)){A[c][u]&=~(1ULL<<v);A[c][v]&=~(1ULL<<u);A[1-c][u]|=1ULL<<v;A[1-c][v]|=1ULL<<u;cur+=d;}}
  // graph6
  fprintf(stderr,"n=%d run=%d zostało K5: %ld\n",n,run,cur);
  if(cur==0){putchar(63+n);int bits=0,acc=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++){acc=(acc<<1)|((A[0][i]>>j)&1);if(++bits==6){putchar(63+acc);bits=0;acc=0;}}
   if(bits){acc<<=(6-bits);putchar(63+acc);}putchar('\n');fflush(stdout);}}}

// Wyżarzanie: kolorowanie K_n z jak najmniejszą liczbą jednokolorowych K4. Zmiana koloru krawędzi uv:
// ubywa K4 w starym kolorze = krawędzie starego koloru w części wspólnej sąsiedztw; przybywa analogicznie w nowym.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef uint64_t u64; int n; u64 A[2][64];
static unsigned long long r=0x9E3779B97F4A7C15ULL; static u64 X(){r^=r<<13;r^=r>>7;r^=r<<17;return r;}
static int ein(int c,u64 S){int e=0;while(S){int v=__builtin_ctzll(S);S&=S-1;e+=__builtin_popcountll(A[c][v]&S);}return e;}
static long k4(int c){long s=0;for(int a=0;a<n;a++){u64 P=A[c][a]&(~0ULL<<(a+1));while(P){int b=__builtin_ctzll(P);P&=P-1;u64 Q=A[c][a]&A[c][b]&(~0ULL<<(b+1));while(Q){int d=__builtin_ctzll(Q);Q&=Q-1;s+=__builtin_popcountll(A[c][a]&A[c][b]&A[c][d]&(~0ULL<<(d+1)));}}}return s;}
int main(int argc,char**argv){n=atoi(argv[1]);long it=atol(argv[2]);int seed=atoi(argv[3]);r+=seed*7919;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){int c=X()&1;A[c][i]|=1ULL<<j;A[c][j]|=1ULL<<i;}
 long cur=k4(0)+k4(1),best=cur;
 for(long t=0;t<it;t++){double T=3.0*(1-(double)t/it)+0.02;int u=X()%n,v=X()%n;if(u==v)continue;int c=(A[0][u]>>v&1)?0:1;
  int d=ein(1-c,A[1-c][u]&A[1-c][v])-ein(c,A[c][u]&A[c][v]);
  if(d<=0||exp(-d/T)*4294967296.0>(X()&0xffffffff)){A[c][u]&=~(1ULL<<v);A[c][v]&=~(1ULL<<u);A[1-c][u]|=1ULL<<v;A[1-c][v]|=1ULL<<u;cur+=d;if(cur<best)best=cur;}}
 printf("n=%d najmniej jednokolorowych K4: %ld (sprawdzenie końcowe %ld)\n",n,best,k4(0)+k4(1));}

// Wyżarzanie dla (s,t): minimalizuje #czerwonych K_s + #niebieskich K_t. Kończy, gdy koszt ≤ cel; wypisuje „koszt graph6”.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef uint64_t u64; int n,S,T; u64 A[2][64];
static unsigned long long r=88172645463325252ULL; static u64 X(){r^=r<<13;r^=r>>7;r^=r<<17;return r;}
static long kk(int c,u64 P,int k){if(k==0)return 1;long s=0;while(P){int v=__builtin_ctzll(P);P&=P-1;s+=kk(c,P&A[c][v],k-1);}return s;}
int main(int argc,char**argv){n=atoi(argv[1]);S=atoi(argv[2]);T=atoi(argv[3]);long it=atol(argv[4]);int runs=atoi(argv[5]);long goal=atol(argv[6]);r+=atoi(argv[7])*1000003ULL;
 u64 all=(n==64)?~0ULL:((1ULL<<n)-1);int K[2]={S,T};
 for(int run=0;run<runs;run++){for(int c=0;c<2;c++)for(int i=0;i<n;i++)A[c][i]=0;
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){int c=X()&1;A[c][i]|=1ULL<<j;A[c][j]|=1ULL<<i;}
  long cur=kk(0,all,S)+kk(1,all,T);
  for(long t=0;t<it&&cur>goal;t++){double Tm=2.0*(1-(double)t/it)+0.05;int u=X()%n,v=X()%n;if(u==v)continue;int c=(A[0][u]>>v&1)?0:1;
   long d=kk(1-c,A[1-c][u]&A[1-c][v],K[1-c]-2)-kk(c,A[c][u]&A[c][v],K[c]-2);
   if(d<=0||exp(-d/Tm)*4294967296.0>(X()&0xffffffff)){A[c][u]&=~(1ULL<<v);A[c][v]&=~(1ULL<<u);A[1-c][u]|=1ULL<<v;A[1-c][v]|=1ULL<<u;cur+=d;}}
  printf("%ld ",cur);putchar(63+n);int bits=0,acc=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++){acc=(acc<<1)|((A[0][i]>>j)&1);if(++bits==6){putchar(63+acc);bits=0;acc=0;}}
  if(bits){acc<<=(6-bits);putchar(63+acc);}putchar('\n');fflush(stdout);}}

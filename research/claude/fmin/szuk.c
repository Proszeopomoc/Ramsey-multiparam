/* Claude, 1.01.2027. szuk s t n ziarno proby : wyżarzanie, górne oszacowanie f(s,t,n) (najmniej zakazanych klik). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned u32; static u32 A[2][32]; static int n;
static int kl(int c,u32 X,int k){ if(k==0)return 1; if(k==1)return __builtin_popcount(X); int r=0; while(X){int i=__builtin_ctz(X);X&=X-1;r+=kl(c,X&A[c][i],k-1);} return r;}
static unsigned long long z; static double R(void){z^=z<<13;z^=z>>7;z^=z<<17;return (z>>11)*(1.0/9007199254740992.0);}
int main(int ac,char**av){int k[2]={atoi(av[1]),atoi(av[2])};n=atoi(av[3]);z=atoi(av[4])*7919ULL+12345;int P=atoi(av[5]);int best=1<<30;u32 F=(1u<<n)-1;
 for(int p=0;p<P;p++){for(int i=0;i<n;i++)A[0][i]=A[1][i]=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++){int c=R()<(double)k[0]/(k[0]+k[1])?1:0;A[c][i]|=1u<<j;A[c][j]|=1u<<i;}
  int f=kl(0,F,k[0])+kl(1,F,k[1]); int M=200000;
  for(int q=0;q<M;q++){double T=2.0*pow(0.05,(double)q/M);int i=R()*n,j=R()*n;if(i==j)continue;int c=(A[1][i]>>j)&1;
   int d=kl(1-c,A[1-c][i]&A[1-c][j],k[1-c]-2)-kl(c,A[c][i]&A[c][j],k[c]-2);
   if(d<=0||R()<exp(-d/T)){A[c][i]^=1u<<j;A[c][j]^=1u<<i;A[1-c][i]^=1u<<j;A[1-c][j]^=1u<<i;f+=d;if(f<best)best=f;}}}
 printf("%d\n",best);}

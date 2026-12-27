// Centrala telefoniczna: łączymy rozmowy (krawędzie) po kolei, każda idzie linią czerwoną albo niebieską.
// Po każdym połączeniu patrzymy na wszystkie jeszcze niepołączone: która linia jest zakazana
// (dałaby jednokolorową K5 z już połączonymi), które mają tylko jedną możliwość (wymuszone), a które żadnej (zablokowane).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64; int n; u64 A[2][64]; char col[64][64];
static unsigned long long r=1; static u64 X(){r^=r<<13;r^=r>>7;r^=r<<17;return r;}
static int zak(int c,int u,int v){u64 S=A[c][u]&A[c][v];while(S){int a=__builtin_ctzll(S);S&=S-1;u64 T=S&A[c][a];while(T){int b=__builtin_ctzll(T);T&=T-1;if(T&A[c][b])return 1;}}return 0;}
int main(int argc,char**argv){n=atoi(argv[1]);int runs=atoi(argv[2]);int trace=argc>3;r=12345+n;
 int E=n*(n-1)/2;double sum=0,sf=0;int best=0;
 for(int run=0;run<runs;run++){for(int c=0;c<2;c++)for(int i=0;i<n;i++)A[c][i]=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)col[i][j]=-1;
  int done=0,forced=0,step=0;
  while(1){int nf=0,nw=0,nz=0,fu=-1,fv=-1,fc=0;
   for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(col[i][j]<0){int zr=zak(0,i,j),zb=zak(1,i,j);
     if(zr&&zb)nz++;else if(zr||zb){nw++;if(fu<0){fu=i;fv=j;fc=zr?1:0;}}else nf++;}
   if(trace&&run==0&&(step%20==0||nz))printf("połączonych %4d | wolnych %4d | wymuszonych %4d | zablokowanych %d\n",done,nf,nw,nz);
   if(nz||done==E)break;
   int u,v,c;
   if(fu>=0){u=fu;v=fv;c=fc;forced++;}
   else{do{u=X()%n;v=X()%n;}while(u==v||col[u<v?u:v][u<v?v:u]>=0);if(u>v){int t=u;u=v;v=t;}c=X()&1;}
   col[u][v]=c;A[c][u]|=1ULL<<v;A[c][v]|=1ULL<<u;done++;step++;}
  sum+=done;sf+=forced;if(done>best)best=done;}
 printf("n=%d rozmów %d | średnio połączono przed blokadą %.1f (%.1f%%) | najlepiej %d | wymuszonych średnio %.1f\n",n,E,sum/runs,100*sum/runs/E,best,sf/runs);}

// „Kryterium Lindemanna dla Ramseya”: z grafu na granicy zmieniamy losowo kolory krawędzi (bez powtórzeń), aż pojawi się
// pierwsza czerwona K_s albo niebieska K_t. Wynik: ile zmian (i jaki odsetek krawędzi) struktura wytrzymała.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; int n,S,T; u64 A[2][64];
static unsigned long long r=1; static u64 X(){r^=r<<13;r^=r>>7;r^=r<<17;return r;}
static int has(int c,u64 P,int k){if(k==0)return 1;while(P){int v=__builtin_ctzll(P);P&=P-1;if(__builtin_popcountll(P&A[c][v])>=k-1&&has(c,P&A[c][v],k-1))return 1;}return 0;}
int main(int argc,char**argv){S=atoi(argv[1]);T=atoi(argv[2]);int trials=atoi(argv[3]);char l[2000];double sum=0,sumsq=0;long cnt=0,zero=0;
 while(fgets(l,2000,stdin)){if(l[0]<63)continue;n=l[0]-63;u64 A0[2][64];memset(A0,0,sizeof A0);int b[3000],nb=0,k=0;
  for(char*p=l+1;*p>=63;p++){int v=*p-63;for(int q=5;q>=0;q--)b[nb++]=(v>>q)&1;}
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){int c=b[k++]?0:1;A0[c][i]|=1ULL<<j;A0[c][j]|=1ULL<<i;}
  int E=n*(n-1)/2,eu[2000],ev[2000],m=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){eu[m]=i;ev[m]=j;m++;}
  for(int tr=0;tr<trials;tr++){memcpy(A,A0,sizeof A);
   for(int i=E-1;i>0;i--){int j=X()%(i+1);int t=eu[i];eu[i]=eu[j];eu[j]=t;t=ev[i];ev[i]=ev[j];ev[j]=t;}
   int f=0;for(;f<E;f++){int u=eu[f],v=ev[f];int c=(A[0][u]>>v&1)?0:1;A[c][u]&=~(1ULL<<v);A[c][v]&=~(1ULL<<u);int nc=1-c;A[nc][u]|=1ULL<<v;A[nc][v]|=1ULL<<u;
     int K=nc==0?S:T; if(has(nc,A[nc][u]&A[nc][v],K-2))break;}
   double fr=(double)f/E;sum+=fr;sumsq+=fr*fr;cnt++;if(f==0)zero++;}}
 double mu=sum/cnt;printf("(%d,%d): prób %ld, struktura wytrzymuje średnio %.4f krawędzi (odchylenie %.4f), od razu pęka w %.0f%% prób\n",S,T,cnt,mu,__builtin_sqrt(sumsq/cnt-mu*mu),100.0*zero/cnt);}

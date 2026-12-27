// „Łańcuch”: ustawiamy 42 wierzchołki w jednej linii tak, by kolor krawędzi jak najlepiej zależał
// tylko od odległości w linii |i-j|. Wyżarzanie (zamiany par). Wynik: zgodność i łańcuch znaków d=1..41.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
int n,M[64][64],p[64],s[64],CIRC=0;
static unsigned long long r=88172645463325252ULL; static unsigned long long X(){r^=r<<13;r^=r>>7;r^=r<<17;return r;}
static double U(){return (X()>>11)*(1.0/9007199254740992.0);}
static int score(){memset(s,0,sizeof s);for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){int d=j-i;if(CIRC&&d>n-d)d=n-d;s[d]+=M[p[i]][p[j]];}int t=0;for(int d=1;d<n;d++)t+=abs(s[d]);return t;}
int main(int argc,char**argv){char l[1000];int it=argc>1?atoi(argv[1]):200000;CIRC=argc>2;
 while(fgets(l,1000,stdin)){if(l[0]<63)continue;n=l[0]-63;int b[2000],nb=0,k=0;for(char*c=l+1;*c>=63;c++){int v=*c-63;for(int q=5;q>=0;q--)b[nb++]=(v>>q)&1;}
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){M[i][j]=M[j][i]=b[k++]?1:-1;}
  int best=-1,bp[64];
  for(int rs=0;rs<4;rs++){for(int i=0;i<n;i++)p[i]=i;for(int i=n-1;i>0;i--){int j=X()%(i+1),t=p[i];p[i]=p[j];p[j]=t;}
   int cur=score();for(int t=0;t<it;t++){double T=6.0*(1-(double)t/it)+0.05;int a=X()%n,c=X()%n;if(a==c)continue;int q=p[a];p[a]=p[c];p[c]=q;int ns=score();
    if(ns>=cur||U()<exp((ns-cur)/T))cur=ns;else{q=p[a];p[a]=p[c];p[c]=q;}
    if(cur>best){best=cur;memcpy(bp,p,sizeof p);}}}
  memcpy(p,bp,sizeof p);score();int E=n*(n-1)/2;printf("%.4f ",(best+E)/(2.0*E));for(int d=1;d<n;d++)putchar(s[d]>0?'R':s[d]<0?'B':'.');printf(" |");for(int i=0;i<n;i++)printf(" %d",bp[i]);putchar(10);fflush(stdout);}}

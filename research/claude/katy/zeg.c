// Zegar dokładnie: wierzchołek i stoi pod kątem 360°·i/n, kolor cięciwy zależy tylko od kąta (odległości d).
// Pięć punktów dzieli okrąg na 5 łuków; 10 cięciw to sumy kolejnych łuków. K5 jest jednokolorowa, gdy wszystkie 10 kątów ma ten sam kolor.
// Dla każdego n szukamy zegara S z najmniejszą liczbą jednokolorowych K5 (m), i liczymy μ = najwięcej takich K5 przez jedną krawędź.
// Każda jednokolorowa K5 musi zawierać poprawioną krawędź, więc poprawek potrzeba ≥ m/μ.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int n,h,nq,(*Q)[10];
static unsigned long long r=88172645463325252ULL; static unsigned long long X(){r^=r<<13;r^=r>>7;r^=r<<17;return r;}
int dd(int a,int b){int d=abs(a-b);return d<n-d?d:n-d;}
long mono(unsigned long long S){long c=0;for(int q=0;q<nq;q++){int k=0;for(int e=0;e<10;e++)k+=(S>>Q[q][e])&1;if(k==0||k==10)c++;}return c;}
int main(int argc,char**argv){n=atoi(argv[1]);h=n/2;Q=malloc(sizeof(int[10])*200000);nq=0;
 for(int a=1;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++)for(int d=c+1;d<n;d++){int p[5]={0,a,b,c,d},e=0;for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)Q[nq][e++]=dd(p[i],p[j]);nq++;}
 unsigned long long best=0;long bm=1L<<60;
 for(int rs=0;rs<6;rs++){unsigned long long S=0;for(int d=1;d<=h;d++)if(X()&1)S|=1ULL<<d;long cur=mono(S);
  for(int t=0;t<4000;t++){double T=40.0*(1-t/4000.0)+0.5;int d=1+X()%h;unsigned long long S2=S^(1ULL<<d);long c2=mono(S2);
   if(c2<=cur||exp((cur-c2)/T)*1e9>(X()%1000000000)){S=S2;cur=c2;} if(cur<bm){bm=cur;best=S;}}}
 long m=bm*n/5; // każda K5 zawiera 5 wierzchołków; liczone były K5 przez wierzchołek 0
 // μ: najwięcej jednokolorowych K5 przez krawędź (0,d)
 long mu=0;for(int d=1;d<=h;d++){long c=0;for(int q=0;q<nq;q++){int k=0,has=0;for(int e=0;e<10;e++)k+=(best>>Q[q][e])&1;
   if(k==0||k==10){/* czy zawiera krawędź od 0 o długości d: pierwsze 4 pozycje to cięciwy od 0 */for(int e=0;e<4;e++)if(Q[q][e]==d)has++;c+=has;}}
  /* K5 przez 0 z krawędzią 0-x: każda krawędź długości d leży w c·... z symetrii: K5 przez daną krawędź (0,d) = c / (liczba krawędzi długości d przez 0) */
  long per=c/((2*d==n)?1:2); if(per>mu)mu=per;}
 printf("n=%d kąt jednostkowy %.3f° | najlepszy zegar: jednokolorowych K5 = %ld | najwięcej przez jedną krawędź μ = %ld | poprawek potrzeba ≥ %ld | czerwone d:",n,360.0/n,m,mu,mu?(m+mu-1)/mu:0);
 for(int d=1;d<=h;d++)if(best>>d&1)printf(" %d",d);printf("\n");fflush(stdout);}

// Wiele dobrych zegarów S na Z_n: wyżarzanie po S z różnymi ziarnami; wypisuje liczbę złych K5 (przez wierzchołek 0 · n/5) i S.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int n,h,nq,(*Q)[10];
static unsigned long long r=88172645463325252ULL; static unsigned long long X(){r^=r<<13;r^=r>>7;r^=r<<17;return r;}
int dd(int a,int b){int d=abs(a-b);return d<n-d?d:n-d;}
long mono(unsigned long long S){long c=0;for(int q=0;q<nq;q++){int k=0;for(int e=0;e<10;e++)k+=(S>>Q[q][e])&1;if(k==0||k==10)c++;}return c;}
int main(int argc,char**argv){n=atoi(argv[1]);int runs=atoi(argv[2]);r+=atoi(argv[3]);h=n/2;Q=malloc(sizeof(int[10])*200000);nq=0;
 for(int a=1;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++)for(int d=c+1;d<n;d++){int p[5]={0,a,b,c,d},e=0;for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)Q[nq][e++]=dd(p[i],p[j]);nq++;}
 for(int rs=0;rs<runs;rs++){unsigned long long S=0,B=0;for(int d=1;d<=h;d++)if(X()&1)S|=1ULL<<d;long cur=mono(S),bm=cur;B=S;
  for(int t=0;t<1500;t++){double T=40.0*(1-t/1500.0)+0.5;int d=1+X()%h;unsigned long long S2=S^(1ULL<<d);long c2=mono(S2);
   if(c2<=cur||exp((cur-c2)/T)*1e9>(X()%1000000000)){S=S2;cur=c2;} if(cur<bm){bm=cur;B=S;}}
  printf("%ld",bm*n/5);for(int d=1;d<=h;d++)if(B>>d&1)printf(" %d",d);printf("\n");fflush(stdout);}}

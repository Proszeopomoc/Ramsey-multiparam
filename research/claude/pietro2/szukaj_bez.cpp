// Claude, 2.01.2027: wyzarzanie: graf (4,5,m) bez pelnej krawedzi z jak najwieksza liczba krawedzi. koszt = W*(czerw.K4 + nieb.K5 + sum max(0,wspolni-3)) - krawedzie
#include <bits/stdc++.h>
using namespace std;typedef unsigned U;int n;U a[24];U F;
#define PC __builtin_popcount
int k4(int i,int j){U c=a[i]&a[j];int r=0;for(U w=c;w;w&=w-1)r+=PC(c&a[__builtin_ctz(w)]);return r/2;}
U nb(int i){return F&~a[i]&~(1u<<i);}
int k5(int i,int j){U c=nb(i)&nb(j);int r=0;for(U w=c;w;w&=w-1){int x=__builtin_ctz(w);U d=c&nb(x)&~((2u<<x)-1);for(U y=d;y;y&=y-1){int q=__builtin_ctz(y);r+=PC(d&nb(q)&~((2u<<q)-1));}}return r;}
int ks(int i,int j){return max(0,PC(a[i]&a[j])-3);}
// kary zalezne od pary ij, gdy czerwona
int loc(int i,int j){U c=a[i]&a[j];int r=k4(i,j)+ks(i,j);for(U w=c;w;w&=w-1){int x=__builtin_ctz(w);r+=ks(i,x)+ks(j,x);}return r;}
int main(int c,char**v){n=atoi(v[1]);double T0=atof(v[2]);mt19937 g(atoi(v[3]));F=(1u<<n)-1;int best=0;auto t0=time(0);uniform_real_distribution<double>u(0,1);string bs;
 while(time(0)-t0<T0){for(int i=0;i<n;i++)a[i]=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(u(g)<.42){a[i]|=1u<<j;a[j]|=1u<<i;}
  long kar=0;auto pelny=[&](){long s=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(a[i]>>j&1)s+=6*ks(i,j)+k4(i,j);long b=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(!(a[i]>>j&1))b+=k5(i,j);return pair<long,long>(s,b);};
  const int IT=3000000;int e=0;for(int i=0;i<n;i++)e+=PC(a[i]);e/=2;kar=0;{auto p=pelny();kar=(p.first+p.second);}
  for(int it=0;it<IT;it++){double T=1.2*pow(.12/1.2,(double)it/IT);int i=g()%n,j=g()%(n-1);if(j>=i)j++;double d;
   if(a[i]>>j&1){U c0=a[i]&a[j];int z=k4(i,j)+ks(i,j);for(U w=c0;w;w&=w-1){int x=__builtin_ctz(w);z+=(PC(a[i]&a[x])>3)+(PC(a[j]&a[x])>3);}a[i]^=1u<<j;a[j]^=1u<<i;int p=k5(i,j);d=2.2*(p-z)+1;if(d>0&&u(g)>exp(-d/T)){a[i]^=1u<<j;a[j]^=1u<<i;}else e--;}
   else{int p=k5(i,j);a[i]^=1u<<j;a[j]^=1u<<i;U c0=a[i]&a[j];int z=k4(i,j)+ks(i,j);for(U w=c0;w;w&=w-1){int x=__builtin_ctz(w);z+=(PC(a[i]&a[x])>3)+(PC(a[j]&a[x])>3);}d=2.2*(z-p)-1;if(d>0&&u(g)>exp(-d/T)){a[i]^=1u<<j;a[j]^=1u<<i;}else e++;}
   if(e>best&&it>IT/3){auto p=pelny();if(!p.first&&!p.second){best=e;bs="";for(int x=0;x<n;x++)for(int y=x+1;y<n;y++)bs+=char('0'+(a[x]>>y&1));}}}}
 printf("m=%d najlepszy %d %s\n",n,best,bs.c_str());}

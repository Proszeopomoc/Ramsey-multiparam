// chaotyczna budowa grafu (5,5,n): start losowy, wyzarzanie po liczbie jednobarwnych K5
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long L;int n;L a[2][64];
#define P __builtin_popcountll
#define T __builtin_ctzll
int k3(int c,int i,int j){L s=a[c][i]&a[c][j];int r=0;for(L w=s;w;w&=w-1){int x=T(w);L d=s&a[c][x]&~((2ull<<x)-1);for(L y=d;y;y&=y-1)r+=P(d&a[c][T(y)]&~((2ull<<T(y))-1));}return r;}
int main(int c,char**v){n=atoi(v[1]);double lim=atof(v[2]);mt19937 g(atoi(v[3]));uniform_real_distribution<double>u(0,1);auto t0=clock();while((clock()-t0)/1e6<lim){memset(a,0,sizeof a);for(int i=0;i<n;i++)for(int j=0;j<i;j++){int k=g()&1;a[k][i]|=1ull<<j;a[k][j]|=1ull<<i;}
 long e=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++)e+=k3(a[1][i]>>j&1,i,j);e/=10;double Tm=1.0;for(long it=0;it<6000000&&e;it++){if(it%20000==0){Tm*=.985;if((clock()-t0)/1e6>lim)break;}int i=g()%n,j=g()%(n-1);if(j>=i)j++;int k=a[1][i]>>j&1;int z=k3(k,i,j);if(!z&&u(g)>.3)continue;int d=k3(1-k,i,j)-z;if(d<=0||u(g)<exp(-d/max(Tm,.15))){a[k][i]^=1ull<<j;a[k][j]^=1ull<<i;a[1-k][i]^=1ull<<j;a[1-k][j]^=1ull<<i;e+=d;}}
 if(!e){for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)putchar('0'+(a[1][i]>>j&1));puts("");fflush(stdout);}}}

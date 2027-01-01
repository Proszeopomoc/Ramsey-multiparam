// Claude, 1.01.2027: kappa(d,m) = (max czerwonych krawedzi w typie (s-1,t) na d) + (max niebieskich w typie (s,t-1) na m) - (rzeczywiste) ; minimum po wszystkich grafach i wierzcholkach.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; int n; U A[2][64];
bool kl(U*M,U c,int k){if(!k)return true;while(c){int x=63-__builtin_clzll(c);c^=1ULL<<x;if(kl(M,c&M[x],k-1))return true;}return false;}
int kr(U*M,U W){int s=0;for(U w=W;w;w&=w-1)s+=__builtin_popcountll(M[__builtin_ctzll(w)]&W);return s/2;}
int main(int c,char**v){int s=atoi(v[1]),t=atoi(v[2]);ifstream f(v[3]);map<int,int> EA,EB;string q;int a,b;while(f>>q>>a>>b)(q=="A"?EA:EB)[a]=b;string l;map<pair<int,int>,map<int,long long>> h;map<int,long long> g;
 while(getline(cin,l)){if(l.empty())continue;n=l[0]-63;for(int i=0;i<n;i++)A[0][i]=A[1][i]=0;int k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++){int z=(l[1+k/6]-63)>>(5-k%6)&1;A[z][i]|=1ULL<<j;A[z][j]|=1ULL<<i;}U F=(1ULL<<n)-1;
  if(s!=t&&(kl(A[1],F,s)||kl(A[0],F,t)))swap_ranges(A[0],A[0]+n,A[1]); g[n]++;
  for(int x=0;x<n;x++){int d=__builtin_popcountll(A[1][x]),m=n-1-d;if(!EA.count(d)||!EB.count(m))continue;h[{n,d}][EA[d]+EB[m]-kr(A[1],A[1][x])-kr(A[0],A[0][x])]++;}}
 for(auto&p:h){int nn=p.first.first,d=p.first.second,m=nn-1-d;double z=EA[d]+EB[m]-((nn-1)*(nn-2)/2.-1.5*d*m);long long w=0;double sr=0;for(auto&x:p.second){w+=x.second;sr+=x.first*(double)x.second;}printf("%d %d %d %.1f %d %.2f %d %lld\n",nn,d,m,z,p.second.begin()->first,sr/w,p.second.rbegin()->first,g[nn]);}}

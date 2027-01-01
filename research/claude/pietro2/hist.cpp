// rozklady grafu: histogram czerwonych stopni (0..8) i laczny histogram (stopien, czerwone krawedzie w czerwonym sasiedztwie, czerwone krawedzie w niebieskim sasiedztwie)? tu: dla kazdego stopnia i: liczba wierzcholkow, suma trojkatow czerwonych, suma niebieskich trojkatow przy nich. duplikaty usuniete
#include <bits/stdc++.h>
using namespace std;int main(int c,char**v){int s=atoi(v[1]);map<int,set<vector<int>>> W;string l;while(getline(cin,l)){if(l.empty())continue;int n=l[0]-63;unsigned a[20]={};int k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++)if((l[1+k/6]-63)>>(5-k%6)&1){a[i]|=1u<<j;a[j]|=1u<<i;}unsigned F=(1u<<n)-1;
 if(s==3){bool t=false;for(int i=0;i<n;i++)for(unsigned w=a[i];w;w&=w-1)t|=(a[i]&a[__builtin_ctz(w)])!=0;if(t)for(int i=0;i<n;i++)a[i]=F&~a[i]&~(1u<<i);}
 vector<int> h(27,0);for(int i=0;i<n;i++){int d=__builtin_popcount(a[i]);unsigned b=F&~a[i]&~(1u<<i);int t=0,u=0;for(unsigned w=a[i];w;w&=w-1)t+=__builtin_popcount(a[__builtin_ctz(w)]&a[i]);for(unsigned w=b;w;w&=w-1)u+=__builtin_popcount(a[__builtin_ctz(w)]&b);h[d]++;h[9+d]+=t/2;h[18+d]+=u/2;}W[n].insert(h);}
 for(auto&p:W)for(auto&h:p.second){printf("%d",p.first);for(int x:h)printf(" %d",x);puts("");}}

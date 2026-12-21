#include <cstdio>
#include <vector>
#include <array>
#include <algorithm>
#include <random>
#include <cassert>
using namespace std;
using U=unsigned long long;
struct C{U mask;bool red;array<int,6> edges;};
bool sat(const vector<C>& cs,U r,U b){
 while(true){U R=0,B=0,var=0;int best=8;
 for(auto &c:cs){if(c.mask&(c.red?b:r))continue;
 U free=c.mask&~(r|b);int n=__builtin_popcountll(free);if(!n)return false;
 if(n==1)(c.red?B:R)|=free;
 if(n<best){best=n;var=free&-free;}}
 if(R&B)return false;
 if(R||B){r|=R;b|=B;continue;}
 if(!var)return true;
 return sat(cs,r|var,b)||sat(cs,r,b|var);
 }}
int main(){char s[200];scanf("%199s",s);int a[42][42]={},edge[42][42]={};for(int j=1,k=0;j<42;j++)for(int i=0;i<j;i++,k++){edge[i][j]=k;a[i][j]=((s[1+k/6]-63)>>(5-k%6))&1;}
 vector<C> all;for(int i=0;i<42;i++)for(int j=i+1;j<42;j++)for(int k=j+1;k<42;k++)for(int l=k+1;l<42;l++){int v[]={i,j,k,l};C c{};c.red=a[i][j];bool ok=true;int t=0;for(int x=0;x<4;x++){c.mask|=1ULL<<v[x];for(int y=x+1;y<4;y++){ok &= a[v[x]][v[y]]==c.red;c.edges[t++]=edge[v[x]][v[y]];}}if(ok)all.push_back(c);}
 assert(all.size()==2318&&!sat(all,0,0));vector<int> order;for(int e=0;e<861;e++)order.push_back(e);mt19937 gen(42);shuffle(order.begin(),order.end(),gen);
 auto cs=all;vector<int> removed;for(int e:order){vector<C>d;for(auto &c:cs)if(find(c.edges.begin(),c.edges.end(),e)==c.edges.end())d.push_back(c);if(!sat(d,0,0)){cs.swap(d);removed.push_back(e);}}
 printf("%zu free %zu constraints\n",removed.size(),cs.size());sort(removed.begin(),removed.end());for(int e:removed)printf("%d ",e);puts("");}

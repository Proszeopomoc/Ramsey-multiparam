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
void solve(const char* s,int line){int a[42][42]={},edge[42][42]={};for(int j=1,k=0;j<42;j++)for(int i=0;i<j;i++,k++){edge[i][j]=k;a[i][j]=((s[1+k/6]-63)>>(5-k%6))&1;}
 vector<C> all;for(int i=0;i<42;i++)for(int j=i+1;j<42;j++)for(int k=j+1;k<42;k++)for(int l=k+1;l<42;l++){int v[]={i,j,k,l};C c{};c.red=a[i][j];bool ok=true;int t=0;for(int x=0;x<4;x++){c.mask|=1ULL<<v[x];for(int y=x+1;y<4;y++){ok &= a[v[x]][v[y]]==c.red;c.edges[t++]=edge[v[x]][v[y]];}}if(ok)all.push_back(c);}

 vector<int> order(861);
 for(int e=0;e<861;e++) order[e]=e;
 mt19937 gen(line);
 shuffle(order.begin(),order.end(),gen);
 auto cs=all;
 vector<int> removed;
 for(int start=0;start<861;start+=12){
     array<bool,861> block{};
     int stop=min(start+12,861);
     for(int i=start;i<stop;i++) block[order[i]]=true;
     vector<C> next;
     for(const C& c:cs){
         bool keep=true;
         for(int e:c.edges) if(block[e]) keep=false;
         if(keep) next.push_back(c);
     }
     if(!sat(next,0,0)){
         cs.swap(next);
         removed.insert(removed.end(),order.begin()+start,order.begin()+stop);
     }
 }
 if(removed.empty() || sat(cs,0,0)) abort();
 sort(removed.begin(),removed.end());
 printf("%d %zu %zu",line,removed.size(),cs.size());
 for(int e:removed) printf(" %d",e);
 puts("");
 fflush(stdout);
}
int main(){
 char line[200];
 for(int i=1;scanf("%199s",line)==1;i++){
     if(i!=42 && i!=255) solve(line,i);
 }
}

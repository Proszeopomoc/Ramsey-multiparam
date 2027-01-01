// Claude, 1.01.2027: zbiory >=21 wierzcholkow bez czworki danego koloru w grafie [5-5-42-1] i minimum przeciwnych czworek w dopelnieniu.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; U ad[42]; vector<U> K[2]; vector<U> at[42]; int mx[43]; map<int,pair<long long,int>> wy; int kol; int best;
void maks(int i,int n,U S,int k){ if(k+mx[i]<=best) return; if(i==n){best=k;return;} bool z=false;for(U q:at[i]) if((q&~S)==0){z=true;break;} if(!z) maks(i+1,n,S|1ULL<<i,k+1); maks(i+1,n,S,k);}
void licz(int i,U S,int k){ if(k+mx[i]<21) return; if(i==42){U T=((1ULL<<42)-1)&~S;int c=0;for(U q:K[1-kol]) c+=(q&~T)==0; auto&p=wy[k]; if(!p.first) p.second=1e9; p.first++; p.second=min(p.second,c); return;} bool z=false;for(U q:at[i]) if((q&~S)==0){z=true;break;} if(!z) licz(i+1,S|1ULL<<i,k+1); licz(i+1,S,k);}
int main(){ifstream f("/tmp/H42.txt");int r,b;f>>r>>b;for(int i=0;i<r+b;i++){U q=0;for(int j=0;j<4;j++){int v;f>>v;q|=1ULL<<v;}K[i>=r].push_back(q);}
 for(kol=0;kol<2;kol++){ wy.clear(); mx[42]=0;
  for(int i=41;i>=0;i--){ // najwiekszy w {i..41}; czworka przypisana do najwiekszego wierzcholka
   for(auto&a:at)a.clear(); U m=((1ULL<<42)-1)&~((1ULL<<i)-1); for(U q:K[kol]) if((q&~m)==0){int h=63-__builtin_clzll(q);at[h].push_back(q&~(1ULL<<h));}
   best=mx[i+1]; int sv=mx[i]; (void)sv; mx[i]=mx[i+1]+1; best=mx[i+1]; maks(i,42,0,0); mx[i]=best; }
  for(auto&a:at)a.clear(); for(U q:K[kol]){int h=63-__builtin_clzll(q);at[h].push_back(q&~(1ULL<<h));}
  licz(0,0,0); printf("%s: maks %d;",kol?"niebieska":"czerwona",mx[0]); for(auto&x:wy) printf(" rozmiar %d: %lld kandydatow, min przeciwnych %d;",x.first,x.second.first,x.second.second); puts(""); fflush(stdout);}
}

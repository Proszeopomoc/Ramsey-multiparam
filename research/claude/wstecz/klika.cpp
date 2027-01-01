// Claude, 1.01.2027: regula "wymuszonej kliki" (GPT, M. Machura) sprawdzona osobnym programem, dla dowolnego typu (s,t).
// v blokuje kolor c, gdy sasiedztwo N_c(v) nie da sie rozszerzyc. Wejscie: graph6 na stdin; argumenty s t.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; int n; U A[2][64];
void kl(U*M,U cand,int k,U s,vector<U>&o){if(!k){o.push_back(s);return;}while(cand){int x=63-__builtin_clzll(cand);cand^=1ULL<<x;kl(M,cand&M[x],k-1,s|1ULL<<x,o);}}
bool sat(const vector<U>&P,const vector<U>&Q,U T,U Z){ // P: nie cale w T; Q: nie cale w Z
 bool zm=true;while(zm){zm=false;for(U p:P){if(p&Z)continue;U f=p&~T;if(!f)return false;if(!(f&(f-1))){Z|=f;zm=true;}}for(U q:Q){if(q&T)continue;U f=q&~Z;if(!f)return false;if(!(f&(f-1))){T|=f;zm=true;}}}
 U b=0;int bs=99;for(U q:Q)if(!(q&T)){U f=q&~Z;int c=__builtin_popcountll(f);if(c<bs){bs=c;b=f;}} if(!b)return true; U x=b&-b; return sat(P,Q,T|x,Z)||sat(P,Q,T,Z|x);}
bool klika(U*M,U c,int k){if(!k)return true;while(c){int x=63-__builtin_clzll(c);c^=1ULL<<x;if(klika(M,c&M[x],k-1))return true;}return false;}
int main(int c,char**v){int s=atoi(v[1]),t=atoi(v[2]);string l;long long g=0,jed=0,wym=0,obie=0;map<int,array<long long,2>> luz[2];map<int,long long> minF;vector<long long> wyj;
 while(getline(cin,l)){if(l.empty())continue;n=l[0]-63;for(int i=0;i<n;i++)A[0][i]=A[1][i]=0;int k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++){int b=(l[1+k/6]-63)>>(5-k%6)&1;A[b][i]|=1ULL<<j;A[b][j]|=1ULL<<i;}
  U F=(1ULL<<n)-1; if(klika(A[1],F,s)||klika(A[0],F,t)){swap_ranges(A[0],A[0]+n,A[1]);if(klika(A[1],F,s)||klika(A[0],F,t)){puts("ZLY GRAF");return 1;}}
  U blok[2]={0,0}; int w[2]={t,s}; // kolor 1 czerwony rozmiar s
  for(int q=0;q<2;q++)for(int x=0;x<n;x++){vector<U> P,Q;U N=A[q][x];kl(A[q],N,w[q]-2,0,P);kl(A[1-q],N,w[1-q]-1,0,Q);bool b=!sat(P,Q,0,0);if(b)blok[q]|=1ULL<<x;auto&z=luz[q][__builtin_popcountll(N)];z[0]++;z[1]+=b;}
  bool a=blok[0]&blok[1]; bool d=klika(A[1],blok[0],s-1)||klika(A[0],blok[1],t-1); g++;jed+=a;wym+=d;obie+=a||d;if(!(a||d))wyj.push_back(g);minF[__builtin_popcountll(blok[0]|blok[1])]++;}
 printf("(%d,%d) na %d: grafow %lld | jeden wierzcholek blokuje oba kolory: %lld | wymuszona klika: %lld | jedno lub drugie: %lld | najmniej wierzcholkow z wymuszonym kolorem: %d\n",s,t,n,g,jed,wym,obie,minF.begin()->first);
 for(int q=1;q>=0;q--){printf("  strona %s, rozmiar sasiedztwa: odsetek nierozszerzalnych:",q?"czerwona":"niebieska");for(auto&p:luz[q])printf(" %d:%.3f(%lld)",p.first,double(p.second[1])/p.second[0],p.second[0]);puts("");} printf("  wyjatki:");for(size_t i=0;i<wyj.size()&&i<5;i++)printf(" %lld",wyj[i]);puts("");}

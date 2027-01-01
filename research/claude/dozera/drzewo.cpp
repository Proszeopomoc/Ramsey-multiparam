// Claude, 1.01.2027: jak maly jest dowod braku 43. wierzcholka: drzewo decyzji (wybierz krawedz do nowego wierzcholka, 2 kolory) z propagacja; wybor przez patrzenie w przod.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; const int n=42; const U FU=(1ULL<<42)-1; U A[42],B[42]; struct K{U p,q;}; // zakaz: cale p czerwone i cale q niebieskie
vector<K> C; vector<int> at[42];
bool prop(U&r,U&b){ bool zm=true; while(zm){zm=false; for(auto&c:C){ if((c.p&b)||(c.q&r)) continue; U f=(c.p&~r)|(c.q&~b); if(!f) return false; if(!(f&(f-1))){ if(f&c.p) b|=f; else r|=f; zm=true; } } } return true; }
long long li; int gl; int szer;
void drz(U r,U b,int d){ U wol=FU&~r&~b; if(!wol){puts("ROZSZERZENIE!");exit(1);} vector<pair<int,int>> w; double bs=-1;int bv=-1;U R1=0,B1=0,R2=0,B2=0;bool o1=0,o2=0;
 for(U s=wol;s;s&=s-1){int v=__builtin_ctzll(s);U a=r|1ULL<<v,c=b,e=r,g=b|1ULL<<v;bool x=prop(a,c),y=prop(e,g);int u=x?__builtin_popcountll(a|c)-__builtin_popcountll(r|b):60,z=y?__builtin_popcountll(e|g)-__builtin_popcountll(r|b):60;double sc=(double)u*z+u+z;if(sc>bs){bs=sc;bv=v;R1=a;B1=c;R2=e;B2=g;o1=x;o2=y;}}
 if(o1)drz(R1,B1,d+1);else{li++;gl=max(gl,d+1);} if(o2)drz(R2,B2,d+1);else{li++;gl=max(gl,d+1);} }
int main(int c,char**v){int g;cin>>g;vector<array<U,42>> G(g);for(auto&a:G)for(auto&x:a)cin>>x; int R[6][6]={};for(int i=1;i<6;i++)R[1][i]=R[i][1]=1;for(int i=2;i<6;i++)R[2][i]=R[i][2]=i;R[3][3]=6;R[3][4]=R[4][3]=9;R[3][5]=R[5][3]=14;R[4][4]=18;R[4][5]=R[5][4]=25;
 for(int tr=0;tr<3;tr++){ vector<long long> L;int mg=0; for(int q=0;q<g;q+=atoi(v[1])){ for(int i=0;i<n;i++){A[i]=G[q][i];B[i]=FU&~A[i]&~(1ULL<<i);}
   auto kl=[&](U*M,int k){vector<pair<U,U>> o;function<void(U,U,U,int)> go=[&](U s,U cand,U w,int z){if(!z){o.push_back({s,w});return;}while(cand){int x=63-__builtin_clzll(cand);cand^=1ULL<<x;go(s|1ULL<<x,cand&M[x],w&M[x],z-1);}};go(0,FU,FU,k);return o;};
   C.clear(); if(tr==0){for(auto&p:kl(A,4))C.push_back({p.first,0});for(auto&p:kl(B,4))C.push_back({0,p.first});}
   else{ for(auto&p:kl(A,3))if(__builtin_popcountll(p.second)==4)C.push_back({p.first,0});for(auto&p:kl(B,3))if(__builtin_popcountll(p.second)==4)C.push_back({0,p.first});
     if(tr==2){for(auto&p:kl(A,4))C.push_back({p.first,0});for(auto&p:kl(B,4))C.push_back({0,p.first}); for(int a=0;a<3;a++)for(int b=0;b<3;b++)if(a+b>1)for(auto&x:kl(A,a))for(auto&y:kl(B,b))if(!(x.first&y.first)&&__builtin_popcountll(x.second&y.second)==R[5-a][5-b]-1)C.push_back({x.first,y.first});}}
   li=0;gl=0;drz(0,0,0);L.push_back(li);mg=max(mg,gl);} sort(L.begin(),L.end()); printf("%s: grafow %zu, lisci drzewa min %lld mediana %lld max %lld, glebokosc max %d\n",tr==0?"same czworki":tr==1?"same pelne trojkaty":"wszystkie zamkniete pola",L.size(),L[0],L[L.size()/2],L.back(),mg);fflush(stdout);} }

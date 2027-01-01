// Claude, 1.01.2027: luz w polach tabeli. Komorka (X czerwona klika a, Y niebieska klika b): W = {w czerwone do X, niebieskie do Y}.
// |W| <= R(5-a,5-b)-1; luz f = R-1-|W|. Prawo: dla u w W: f(czerwona strona)+f(niebieska strona) = f + c(5-a,5-b).
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; int n=42; int R[6][6]; U A[42],B[42]; const U FU=(1ULL<<42)-1;
int main(int c,char**v){ auto s=[&](int i,int j,int w){R[i][j]=R[j][i]=w;}; for(int t=1;t<6;t++){s(1,t,1);} for(int t=2;t<6;t++) s(2,t,t); s(3,3,6);s(3,4,9);s(3,5,14);s(4,4,18);s(4,5,25);
 s(5,5,43); int g; cin>>g; map<pair<int,int>,array<long long,8>> st; long long zle=0,spr=0; ofstream o("/tmp/zamki.txt");
 for(int q=0;q<g;q++){ for(int i=0;i<n;i++){cin>>A[i];B[i]=FU&~A[i]&~(1ULL<<i);} vector<vector<pair<U,U>>> KA(4),KB(4); // (zbior, wspolne)
  auto gen=[&](U*M,vector<vector<pair<U,U>>>&K){K[0]={{0,FU}};for(int k=1;k<4;k++)for(auto&p:K[k-1]){U w=p.second; if(p.first) w&=~((2ULL<<(63-__builtin_clzll(p.first)))-1); while(w){int x=__builtin_ctzll(w);w&=w-1;K[k].push_back({p.first|1ULL<<x,p.second&M[x]});}}}; gen(A,KA);gen(B,KB);
  ostringstream zo; long long lz=0;
  for(int a=0;a<4;a++)for(int b=0;b<4;b++){ auto&t=st[{5-a,5-b}]; if(!t[0]) t[3]=99;
   for(auto&x:KA[a])for(auto&y:KB[b]){ if(x.first&y.first) continue; U W=x.second&y.second; int m=__builtin_popcountll(W),f=R[5-a][5-b]-1-m; t[0]++; t[1]+=m; t[2]=max<long long>(t[2],m); t[3]=min<long long>(t[3],f); t[4]+=f==0; if(f<0) zle++;
     if(a+b<5||(q%41==0)) for(U w=W;w;w&=w-1){int u=__builtin_ctzll(w); int fr=R[4-a][5-b]-1-__builtin_popcountll(W&A[u]),fb=R[5-a][4-b]-1-__builtin_popcountll(W&B[u]); spr++; if(fr+fb!=f+R[4-a][5-b]+R[5-a][4-b]-R[5-a][5-b]) zle++; }
     if(f==0&&a+b>0&&a+b<6){ zo<<a<<' '<<b; for(U w=x.first;w;w&=w-1) zo<<' '<<__builtin_ctzll(w); for(U w=y.first;w;w&=w-1) zo<<' '<<__builtin_ctzll(w); zo<<'\n'; lz++; } } }
  o<<"G "<<lz<<'\n'<<zo.str(); }
 printf("sprawdzen prawa %lld, bledow %lld\n",spr,zle); puts("pole | kara | limit | sredni rozmiar | najwiekszy | najmn. luz | zamkniete komorki (luz 0) | na graf | odsetek");
 for(auto&p:st){int i=p.first.first,j=p.first.second;auto&t=p.second; printf("(%d,%d) | %d | %d | %.3f | %lld | %lld | %lld | %.1f | %.4f%%\n",i,j,R[i-1][j]+R[i][j-1]-R[i][j],R[i][j]-1,double(t[1])/t[0],t[2],t[3],t[4],double(t[4])/g,100.*t[4]/t[0]);}
}

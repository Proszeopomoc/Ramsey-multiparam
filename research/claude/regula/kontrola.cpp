// Claude, 1.01.2027. Regula na KARE z samych pol planszy, bez wpisywania znanych wynikow.
// Skladniki: p<=q sasiedzi, d pole po skosie, a<=b numery, u,v kary sasiadow p i q, w kara pola po skosie, S suma kar na planszy, e = 1 gdy p,q parzyste, 1,2,3.
// Warunek 1: wszystkie 9 znanych kar. Warunek 2: cala plansza do 20x20 liczona sama zgodna ze znanymi granicami, R rosnace, kara>=0.
// Reguly do L skladnikow i zlozenia dwoch takich przez + - *. Kontrola: zmyslone kary (ten sam zestaw liczb w innej kolejnosci).
#include <bits/stdc++.h>
using namespace std; typedef long long ll; const int F=10,Q=13,K=9,X=5,N=K+X; typedef array<int,N> V; typedef array<ll,F> A;
struct E{int o,a,b;}; vector<V> v; vector<E> ex; vector<int> sz; ll lo[21][21],hi[21][21]; int KS[K]={3,3,3,3,3,3,3,4,4},KT[K]={3,4,5,6,7,8,9,4,5};
struct B{ll R[21][21],P[21][21];ll r(int i,int j){if(i>j)swap(i,j);return i==1?1:i==2?j:R[i][j];}ll k(int i,int j){if(i>j)swap(i,j);return i<3?0:P[i][j];}
 A f(int s,int t){ll x=r(s-1,t),y=r(s,t-1),kx=k(s-1,t),ky=k(s,t-1);if(x>y){swap(x,y);swap(kx,ky);}ll S=0;for(int i=3;i<=s;i++)for(int j=3;j<=t;j++)if(i!=s||j!=t)if(!(i==t&&j==s))S+=k(i,j);return {x,y,r(s-1,t-1),s,t,kx,ky,k(s-1,t-1),S,(x%2==0&&y%2==0)};}};
bool zle;ll ap(int o,ll u,ll w){if(o==0)return u+w;if(o==1)return u-w;if(o==2){if(llabs(u)>2000000000LL||llabs(w)>2000000000LL){zle=true;return 0;}return u*w;}if(!w){zle=true;return 0;}ll r=u/w;if(u%w&&((u<0)!=(w<0)))r--;return r;}
ll ev(int i,const A&x){const E&e=ex[i];if(e.o<0)return e.a<F?x[e.a]:e.a-F+1;ll p=ev(e.a,x);if(zle)return 0;ll q=ev(e.b,x);if(zle)return 0;return ap(e.o,p,q);}
string s(int i){static const char*L[]={"p","q","d","a","b","u","v","w","S","e","1","2","3"};const E&e=ex[i];if(e.o<0)return L[e.a];string t=s(e.a)+"+-*/"[e.o]+s(e.b);return e.o==3?"["+t+"]":"("+t+")";}
size_t h9(const int*x){size_t h=7;for(int i=0;i<K;i++){h^=(unsigned)x[i]+0x9e3779b97f4a7c15ULL+(h<<6)+(h>>2);h*=0xff51afd7ed558ccdULL;h^=h>>32;}return h;}
struct HV{size_t operator()(const V&x)const{size_t h=h9(x.data());for(int i=K;i<N;i++){h^=(unsigned)x[i]+(h<<6)+(h>>2);h*=0x9ddfea08eb382d69ULL;}return h^h>>29;}};
int main(int c,char**av){int L=atoi(av[1]);for(auto&r:lo)for(ll&x:r)x=0;for(auto&r:hi)for(ll&x:r)x=LLONG_MAX/8;{ifstream f("granice.txt");ll a,b,l,h;while(f>>a>>b>>l>>h)lo[a][b]=l,hi[a][b]=h;}
 int KR[K]={6,9,14,18,23,28,36,18,25};B T;memset(&T,0,sizeof T);vector<A> pt;int kp[K];for(int i=0;i<K;i++){int a=KS[i],b=KT[i];A x=T.f(a,b);pt.push_back(x);T.R[a][b]=KR[i];T.P[a][b]=x[0]+x[1]-KR[i];kp[i]=T.P[a][b];if(a==3&&b==9)for(int j=3;j<10;j++);}
 mt19937 g(11);for(int i=0;i<X;i++){ll p=20+g()%300,q=p+g()%300;ll a=4+g()%6;pt.push_back({p,q,p/2+(ll)(g()%20),a,a+(ll)(g()%7),(ll)(g()%30),(ll)(g()%40),(ll)(g()%20),(ll)(g()%200),(ll)(p%2==0&&q%2==0)});}
 static vector<uint64_t> se(1u<<27,0);auto nowy=[&](const V&x){uint64_t h=HV()(x)|1;for(size_t i=(h*0x9E3779B97F4A7C15ULL)>>37;;i=(i+1)&((1u<<27)-1)){if(se[i]==h)return false;if(!se[i]){se[i]=h;return true;}}};v.reserve(36000000);ex.reserve(36000000);sz.reserve(36000000);vector<vector<int>> lv(L+1);auto add=[&](const V&x,int z,E e){if(nowy(x)){lv[z].push_back(v.size());v.push_back(x);ex.push_back(e);sz.push_back(z);}};
 for(int l=0;l<Q;l++){V x;for(int i=0;i<N;i++)x[i]=l<F?(int)pt[i][l]:l-F+1;add(x,1,{-1,l,0});}
 for(int z=2;z<=L;z++){for(int p=1;p<z;p++)for(size_t i=0;i<lv[p].size();i++)for(size_t j=0;j<lv[z-p].size();j++)for(int o=0;o<4;o++){int a=lv[p][i],b=lv[z-p][j];if((o==0||o==2)&&(p>z-p||(p==z-p&&a>b)))continue;V r;bool g1=true;for(int n=0;n<N&&g1;n++){zle=false;ll q=ap(o,v[a][n],v[b][n]);if(zle||llabs(q)>5000000)g1=false;else r[n]=q;}if(g1)add(r,z,{o,a,b});}fprintf(stderr,"%d skladn.: %zu\n",z,v.size());}
 int M=v.size();vector<pair<size_t,int>> ix(M);for(int i=0;i<M;i++)ix[i]={h9(v[i].data()),i};sort(ix.begin(),ix.end());
 for(int pr=0;pr<8;pr++){int C[K];copy(kp,kp+K,C);static const int FK[8]={0,8,8,8,8,6,6,6},FV[8]={0,5,6,8,9,0,2,3};
  ll l45=lo[4][5],h45=hi[4][5],l39=lo[3][9],h39=hi[3][9];if(pr){C[FK[pr]]=FV[pr];if(FK[pr]==8)lo[4][5]=hi[4][5]=32-FV[pr];else lo[3][9]=hi[3][9]=37-FV[pr];}
  printf("\n%s kary:",pr?"FALSZYWA JEDNA LICZBA,":"PRAWDZIWE");for(int x:C)printf(" %d",x);puts("");
  ll ile=0;set<V> wid;vector<tuple<int,ll,string,ll>> dobre;map<ll,int> r5;int mnz=99;
  auto spr=[&](int A1,int o,int B1,int z){V r;for(int n=0;n<N;n++){zle=false;ll q=B1<0?v[A1][n]:ap(o,v[A1][n],v[B1][n]);r[n]=(int)max(-2000000000LL,min(2000000000LL,q));}if(wid.size()<4000000&&!wid.insert(r).second)return;ile++;mnz=min(mnz,z);
   B W;memset(&W,0,sizeof W);for(int a=3;a<=20;a++)for(int b=a;b<=20;b++){A x=W.f(a,b);zle=false;ll k=ev(A1,x);if(!zle&&B1>=0){ll y=ev(B1,x);if(!zle)k=ap(o,k,y);}if(zle||k<0)return;ll t=x[0]+x[1]-k;if(t<=x[1]||t<lo[a][b]||t>hi[a][b])return;W.R[a][b]=t;W.P[a][b]=k;}
   r5[W.R[5][5]]++;dobre.push_back({z,W.R[5][5],B1<0?s(A1):"("+s(A1)+"+-*"[o]+s(B1)+")",W.R[20][20]});};
  for(int a=0;a<M;a++){bool e=true;for(int n=0;n<K&&e;n++)e=v[a][n]==C[n];if(e)spr(a,0,-1,sz[a]);
   for(int o=0;o<3;o++){int w[K];bool g1=true;for(int n=0;n<K&&g1;n++){int x=v[a][n];if(o==0)w[n]=C[n]-x;else if(o==1)w[n]=x-C[n];else{if(!x){if(C[n])g1=false;else g1=false;}else if(C[n]%x)g1=false;else w[n]=C[n]/x;}}if(!g1)continue;size_t H=h9(w);
    for(auto it=lower_bound(ix.begin(),ix.end(),make_pair(H,-1));it!=ix.end()&&it->first==H;++it){int b=it->second;if(o==0&&b<a)continue;bool e2=true;for(int n=0;n<K&&e2;n++)e2=v[b][n]==w[n];if(e2)spr(a,o,b,sz[a]+sz[b]);}}}
  printf("  regul trafiajacych 9 z 9: %lld, najkrotsza %d skladn.\n",ile,mnz);{printf("  z nich bez czerwonych pol: %zu; R(5,5):",dobre.size());for(auto&x:r5)printf(" %lld:%d",x.first,x.second);puts("");sort(dobre.begin(),dobre.end());for(size_t i=0;i<dobre.size()&&i<25;i++)printf("   %d skladn. R55=%lld R20,20=%lld  %s\n",get<0>(dobre[i]),get<1>(dobre[i]),get<3>(dobre[i]),get<2>(dobre[i]).c_str());}fflush(stdout);lo[4][5]=l45;hi[4][5]=h45;lo[3][9]=l39;hi[3][9]=h39;}
}

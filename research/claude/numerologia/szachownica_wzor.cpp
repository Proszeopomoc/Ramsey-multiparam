// Claude, 1.01.2027. Hipoteza M. Machury: działania + - * / na małej planszy a x b dają R(a,b).
// Przeszukujemy WSZYSTKIE wyrażenia z liści a=min(s,t), b=max(s,t), 1, 2, 3 i działań + - * oraz dzielenia z zaokrągleniem w dół.
// Do L liści wyliczamy wszystko; dłuższe (do 2L liści) metodą spotkania w środku: T = A op B dla + - *.
// Cel: dokładnie wszystkie 9 znanych wartości. Kontrola: te same poszukiwania dla celów zmyślonych (kilka wartości przesuniętych o 1-2).
#include <bits/stdc++.h>
using namespace std; typedef long long ll;
const int K=9,E=7,N=K+E;
int pa[N]={3,3,3,3,3,3,3,4,4, 2,2,5,3,4,3,6}, pb[N]={3,4,5,6,7,8,9,4,5, 5,9,5,10,6,11,6};
int lo[E]={5,9,43,40,36,47,102}, hi[E]={5,9,46,41,40,50,160};
int R[K]={6,9,14,18,23,28,36,18,25};
typedef array<int,N> V; struct H{size_t operator()(const V&v)const{size_t h=1469598103934665603ULL;for(int x:v){h^=(unsigned)x;h*=1099511628211ULL;h^=h>>29;}return h;}};
vector<V> v; vector<int> sz; vector<array<int,3>> par; unordered_map<V,int,H> id;
ll key(const int*x){size_t h=88172645463325252ULL;for(int i=0;i<K;i++){h^=(unsigned)x[i]+0x9e3779b97f4a7c15ULL+(h<<6)+(h>>2);h*=0xff51afd7ed558ccdULL;h^=h>>32;}return (ll)h;}
bool op(int o,const V&x,const V&y,V&r){for(int i=0;i<N;i++){ll a=x[i],b=y[i],c;if(o==0)c=a+b;else if(o==1)c=a-b;else if(o==2)c=a*b;else{if(b==0)return false;c=a/b;if((a%b)&&((a<0)!=(b<0)))c--;}if(c>1000000||c<-1000000)return false;r[i]=(int)c;}return true;}
string s(int i){static const char*L[]={"a","b","1","2","3"};static const char O[]="+-*/";if(par[i][0]<0)return L[par[i][1]];string t="("+s(par[i][1])+O[par[i][0]]+s(par[i][2])+")";return par[i][0]==3?"["+t.substr(1,t.size()-2)+"]":t;}
int main(int c,char**av){int L=atoi(av[1]);vector<vector<int>> lv(L+1);
 auto add=[&](const V&x,int z,array<int,3>p){if(id.emplace(x,(int)v.size()).second){lv[z].push_back(v.size());v.push_back(x);sz.push_back(z);par.push_back(p);}};
 for(int l=0;l<5;l++){V x;for(int i=0;i<N;i++)x[i]=l==0?pa[i]:l==1?pb[i]:l-1;add(x,1,{-1,l,0});}
 for(int z=2;z<=L;z++){for(int p=1;p<z;p++)for(size_t i=0;i<lv[p].size();i++)for(size_t j=0;j<lv[z-p].size();j++)for(int o=0;o<4;o++){int A=lv[p][i],B=lv[z-p][j];if((o==0||o==2)&&A>B&&p==z-p)continue;V r;if(op(o,v[A],v[B],r))add(r,z,{o,A,B});}fprintf(stderr,"liści %d: nowych %zu, razem %zu\n",z,lv[z].size(),v.size());}
 int M=v.size();vector<pair<ll,int>> ix(M);for(int i=0;i<M;i++)ix[i]={key(v[i].data()),i};sort(ix.begin(),ix.end());
 // najlepsze trafienia pojedynczych wyrażeń
 {map<int,array<int,3>> b;for(int i=0;i<M;i++){int h=0;for(int k=0;k<K;k++)h+=v[i][k]==R[k];auto&q=b[sz[i]];if(h>q[0]||q[2]==0){q={h,i,1};}}for(auto&q:b)printf("liści %d: najwięcej trafionych z 9: %d   %s\n",q.first,q.second[0],s(q.second[1]).c_str());}
 mt19937 g(5);
 for(int pr=0;pr<9;pr++){int T[K];copy(R,R+K,T);if(pr)for(int k=0;k<4;k++){int q=g()%K,d=(int)(g()%2)+1;T[q]+=(g()&1)?d:-d;}
  set<V> u;map<int,int> byl;map<int,ll> p55;map<int,string> prz;int okz=0;map<int,ll> okp;map<int,string> okprz;int mn=99;string mns;
  auto fit=[&](const V&r,int z,function<string()> f){if(!u.insert(r).second)return;byl[z]++;if(z<mn){mn=z;mns=f();}p55[r[K+2]]++;bool ok=true;for(int e=0;e<E;e++)ok&=r[K+e]>=lo[e]&&r[K+e]<=hi[e];if(ok){okz++;okp[r[K+2]]++;if(!okprz.count(r[K+2])){char t[200];snprintf(t,200,"   [R(3,10)=%d R(4,6)=%d R(3,11)=%d R(6,6)=%d]",r[K+3],r[K+4],r[K+5],r[K+6]);okprz[r[K+2]]=f()+t;}}};
  // kolejność: od krótkich sum liści
  vector<array<int,4>> hit;for(int A=0;A<M;A++)for(int o=0;o<4;o++){int w[K];bool g1=true;for(int k=0;k<K&&g1;k++){int a=v[A][k];if(o==0)w[k]=T[k]-a;else if(o==1)w[k]=a-T[k];else if(o==2){if(a==0||T[k]%a)g1=false;else w[k]=T[k]/a;}else w[k]=T[k];}if(!g1)continue;if(o==3){bool e=true;for(int k=0;k<K;k++)e&=v[A][k]==T[k];if(e)hit.push_back({sz[A],A,-1,3});continue;}
   ll h=key(w);for(auto it=lower_bound(ix.begin(),ix.end(),make_pair(h,-1));it!=ix.end()&&it->first==h;++it){int B=it->second;bool e=true;for(int k=0;k<K;k++)e&=v[B][k]==w[k];if(e)hit.push_back({sz[A]+sz[B],A,B,o});}}
  sort(hit.begin(),hit.end());
  for(auto&q:hit){V r;if(q[2]<0)fit(v[q[1]],q[0],[&]{return s(q[1]);});else if(op(q[3],v[q[1]],v[q[2]],r))fit(r,q[0],[&]{return "("+s(q[1])+"+-*"[q[3]]+s(q[2])+")";});}
  printf("\n%s:",pr?"ZMYŚLONE":"PRAWDZIWE");for(int k=0;k<K;k++)printf(" %d",T[k]);printf("\n  różnych reguł trafiających wszystkie 9: %zu; najkrótsza ma %d liści",u.size(),mn);if(mn<99)printf(": %s",mns.c_str());puts("");
  if(!pr){printf("  przewidywane R(5,5) (wartość:ile reguł), najczęstsze:");vector<pair<ll,int>> q;for(auto&x:p55)q.push_back({-x.second,x.first});sort(q.begin(),q.end());for(size_t i=0;i<q.size()&&i<12;i++)printf(" %d:%lld",q[i].second,-q[i].first);puts("");int in=0;for(auto&x:p55)if(x.first>=43&&x.first<=46)in+=x.second;printf("  w przedziale 43..46: %d\n  po dołożeniu wszystkich znanych granic (i R(2,t)=t): %d reguł\n",in,okz);for(auto&x:okp)printf("    R(5,5)=%d: %lld reguł, np. %s\n",x.first,x.second,okprz[x.first].c_str());}fflush(stdout);}
}

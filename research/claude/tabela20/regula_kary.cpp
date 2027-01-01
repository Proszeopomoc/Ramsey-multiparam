// Claude, 1.01.2027. Szukamy reguly KARY: kara(a,b) = wyrazenie z p<=q (sasiedzi), d (po przekatnej), a<=b (numery), 1,2,3 i + - * / (w dol).
// Plansza: znane R(s,t) wpisane, nieznane = p+q-kara, po kolei. Warunek: wszystkie znane granice do (20,20), R rosnace, kara>=0.
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef array<ll,5> A5;
struct E{int o,a,b;}; vector<E> ex; vector<int> sz; bool zle;
ll ev(int i,const A5&x){const E&e=ex[i];if(e.o<0)return e.a<5?x[e.a]:e.a-4;ll u=ev(e.a,x),v=ev(e.b,x),r;if(zle)return 0;
 if(e.o==0)r=u+v;else if(e.o==1)r=u-v;else if(e.o==2){if(llabs(u)>3000000000LL||llabs(v)>3000000000LL){zle=true;return 0;}r=u*v;}else{if(!v){zle=true;return 0;}r=u/v;if(u%v&&((u<0)!=(v<0)))r--;}return r;}
string s(int i){static const char*L[]={"p","q","d","a","b","1","2","3"};const E&e=ex[i];if(e.o<0)return L[e.a];string t=s(e.a)+"+-*/"[e.o]+s(e.b);return e.o==3?"["+t+"]":"("+t+")";}
ll lo[21][21],hi[21][21],R[21][21];
int main(int c,char**v){int L=atoi(v[1]);for(auto&r:lo)for(ll&x:r)x=0;for(auto&r:hi)for(ll&x:r)x=LLONG_MAX/4;{ifstream f("granice.txt");ll a,b,l,h;while(f>>a>>b>>l>>h)lo[a][b]=l,hi[a][b]=h;}
 mt19937_64 g(3);vector<A5> pt;ll kn[9][6]={{3,3,2,3,3,0},{4,6,3,3,4,1},{5,9,4,3,5,0},{6,14,5,3,6,2},{7,18,6,3,7,2},{8,23,7,3,8,3},{9,28,8,3,9,1},{9,9,6,4,4,0},{14,18,9,4,5,7}};
 for(auto&k:kn)pt.push_back({k[0],k[1],k[2],k[3],k[4]});ll ek[][5]={{25,25,18,5,5},{10,36,9,3,10},{18,25,14,4,6},{72,72,43,6,6},{137,247,72,6,7},{487,487,247,7,7},{1500,1500,800,8,8},{300,2000,200,5,12},{9000,16000,5000,9,11}};for(auto&k:ek)pt.push_back({k[0],k[1],k[2],k[3],k[4]});
 unordered_set<size_t> se;vector<vector<int>> lv(L+1);ll licz=0;struct W{int z,bl,i;ll r55;};vector<W> ok;
 auto add=[&](E e,int z){ex.push_back(e);int i=ex.size()-1;size_t h=z*0;bool inv=false;for(auto&x:pt){zle=false;ll r=ev(i,x);if(zle){r=LLONG_MIN;inv=true;}h^=(size_t)r+0x9e3779b97f4a7c15ULL+(h<<6)+(h>>2);h*=0xff51afd7ed558ccdULL;h^=h>>33;}if(!se.insert(h).second){ex.pop_back();return;}
  bool keep=z<L;if(keep){lv[z].push_back(i);sz.resize(i+1);sz[i]=z;}licz++;
  bool good=!inv;
  for(int S=3;S<=20&&good;S++)for(int T=S;T<=20&&good;T++){if(lo[S][T]==hi[S][T]&&lo[S][T]){R[S][T]=lo[S][T];continue;}ll u=S==3?T:R[S-1][T],w=S==T?R[S-1][T]:R[S][T-1],d=S==3?T-1:(T-1>=S-1?R[S-1][T-1]:0);zle=false;ll k=ev(i,{min(u,w),max(u,w),d,(ll)S,(ll)T});if(zle||k<0){good=false;break;}ll r=u+w-k;if(r<max(u,w)+1||r<lo[S][T]||r>hi[S][T]){good=false;break;}R[S][T]=r;}
  if(good){int bl=0;for(auto&k:kn){zle=false;bl+=llabs(ev(i,{k[0],k[1],k[2],k[3],k[4]})-k[5]);}ok.push_back({z,bl,i,R[5][5]});if(!keep){sz.resize(i+1);sz[i]=z;}}else if(!keep)ex.pop_back();};
 for(int i=0;i<8;i++)add({-1,i,0},1);
 for(int z=2;z<=L;z++){for(int p=1;p<z;p++){auto X=lv[p],Y=lv[z-p];for(int A:X)for(int B:Y)for(int o=0;o<4;o++){if((o==0||o==2)&&p>z-p)continue;if((o==0||o==2)&&p==z-p&&A>B)continue;add({o,A,B},z);}}fprintf(stderr,"do %d skladnikow: %lld regul, przechodzi %zu\n",z,licz,ok.size());}
 map<ll,int> r5;for(auto&w:ok)r5[w.r55]++;printf("regul bez czerwonych pol: %zu; R(5,5):",ok.size());for(auto&x:r5)printf(" %lld:%d",x.first,x.second);puts("");
 stable_sort(ok.begin(),ok.end(),[](const W&x,const W&y){return x.bl!=y.bl?x.bl<y.bl:x.z<y.z;});
 puts("blad = suma |kara z reguly - prawdziwa kara| na 9 znanych polach");for(size_t i=0;i<ok.size()&&i<12;i++)printf("  blad %d, %d skladn., R55=%lld: %s\n",ok[i].bl,ok[i].z,ok[i].r55,s(ok[i].i).c_str());
 puts("najkrotsze:");stable_sort(ok.begin(),ok.end(),[](const W&x,const W&y){return x.z!=y.z?x.z<y.z:x.bl<y.bl;});for(size_t i=0;i<ok.size()&&i<8;i++)printf("  %d skladn., blad %d, R55=%lld: %s\n",ok[i].z,ok[i].bl,ok[i].r55,s(ok[i].i).c_str());
 puts("najlepsze z R55=43:");stable_sort(ok.begin(),ok.end(),[](const W&x,const W&y){return x.bl!=y.bl?x.bl<y.bl:x.z<y.z;});int n=0;for(auto&w:ok)if(w.r55==43&&n++<8)printf("  blad %d, %d skladn.: %s\n",w.bl,w.z,s(w.i).c_str());}

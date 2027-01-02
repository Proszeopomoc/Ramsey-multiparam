// Claude, 2.01.2027: niezalezne sprawdzenie kryterium GPT. Pelna klika: czerwona (s-2)-klika z t-1 wspolnymi czerwonymi sasiadami; niebieska (t-2)-klika z s-1 wspolnymi niebieskimi.
// beta = najwiekszy zbior bez pelnej kliki danego koloru. U = min(R(s-1,t)-1,betaR)+min(R(s,t-1)-1,betaB). Dokladne B&B: galaz na wierzcholku z najwieksza liczba zywych pelnych klik; ograniczenie przez rozlaczne pelne kliki.
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long L;
#define P __builtin_popcountll
#define T __builtin_ctzll
int n;L a[2][64];vector<L> F;int best;
void go(L wyb,L mozl,const vector<L>&K){ // wyb: wybrane, mozl: jeszcze wolne; K: kliki bez zadnego odrzuconego wierzcholka, przyciete do wolnych
 int gor=P(wyb)+P(mozl);if(gor<=best)return;L u=0;int roz=0;for(L k:K)if(!(k&u)){u|=k;roz++;}if(gor-roz<=best)return;if(K.empty()){best=gor;return;}
 int c[64]={};for(L k:K){int w=P(k);for(L x=k;x;x&=x-1)c[T(x)]+=w==1?1000:w==2?8:1;}int b=max_element(c,c+n)-c;L B=1ull<<b;
 {vector<L>N;bool zl=false;for(L k:K)if(k&B)continue;else N.push_back(k);go(wyb,mozl&~B,N);}
 {vector<L>N;for(L k:K){L q=k&~B;if(!q)return;N.push_back(q);}sort(N.begin(),N.end(),[](L x,L y){return P(x)<P(y);});go(wyb|B,mozl&~B,N);}}
int beta(int k,int r,int w){F.clear();L W=(1ull<<n)-1;function<void(L,L,int)>f=[&](L kl,L wsp,int d){if(!d){if(P(wsp)==w)F.push_back(kl);if(P(wsp)>w){puts("blad: za duzo wspolnych");exit(1);}return;}L ka=kl?wsp&~((2ull<<(63-__builtin_clzll(kl)))-1):W;for(L x=ka;x;x&=x-1){int i=T(x);f(kl|1ull<<i,wsp&a[k][i],d-1);}};f(0,W,r);best=0;go(0,W,F);return best;}
bool klika(int k,int r){function<bool(L,int)>f=[&](L c,int d){if(!d)return true;for(L x=c;x;x&=x-1)if(f(c&a[k][T(x)]&~((2ull<<T(x))-1),d-1))return true;return false;};return f((1ull<<n)-1,r);}
int main(int c,char**v){int s=atoi(v[1]),t=atoi(v[2]),lr=atoi(v[3]),lb=atoi(v[4]),cz=c>5?atoi(v[5]):0,il=c>6?atoi(v[6]):1;string l;map<int,long>HU,Hs;map<pair<int,int>,long>Hb;long N=0,nr=-1,pel=0;while(cin>>l){nr++;if(nr%il!=cz)continue;n=l[0]-63;memset(a,0,sizeof a);int k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++){int b=(l[1+k/6]-63)>>(5-k%6)&1;a[b][i]|=1ull<<j;a[b][j]|=1ull<<i;}
 if(klika(1,s)||klika(0,t))swap(a[0],a[1]);if(klika(1,s)||klika(0,t)){puts("blad: nie jest dobry");return 1;}
 int x=beta(1,s-2,t-1);pel+=F.size();int y=beta(0,t-2,s-1);pel+=F.size();int U=min(lr,x)+min(lb,y);HU[U]++;Hs[x+y]++;Hb[{x,y}]++;N++;if(U>=n)printf("PRZECHODZI nr %ld (od 0): %d %d %s\n",nr,x,y,l.c_str());}
 printf("(%d,%d) grafow %ld, pelnych klik %ld, U:",s,t,N,pel);for(auto&p:HU)printf(" %d:%ld",p.first,p.second);printf(" | potrzeba %d\n",n);if(s==t){map<int,long>M;for(auto&p:Hb){M[p.first.first]+=p.second;M[p.first.second]+=p.second;}printf(" beta:");for(auto&p:M)printf(" %d:%ld",p.first,p.second);puts("");}}

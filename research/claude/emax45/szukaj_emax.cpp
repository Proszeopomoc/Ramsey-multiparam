// Claude, 1.01.2027: najwiecej czerwonych krawedzi w grafie (4,5) na m wierzcholkach. (1) wszystkie podgrafy grafow (4,5,24) po usunieciu do 4 wierzcholkow; (2) wspinaczka: usun 1-4 wierzcholki, dodaj je z najwiekszym mozliwym stopniem.
#include <bits/stdc++.h>
using namespace std; typedef unsigned U; mt19937 rn; 
struct G{int n;U a[26];int e()const{int s=0;for(int i=0;i<n;i++)s+=__builtin_popcount(a[i]);return s/2;}};
G usun(const G&g,int v){G h;h.n=g.n-1;int k=0;U lo=(1u<<v)-1;for(int i=0;i<g.n;i++)if(i!=v)h.a[k++]=(g.a[i]&lo)|((g.a[i]>>1)&~lo);return h;}
// wybor S: bez czerwonego K3 w S, dopelnienie bez niebieskiego K4
struct Ext{const G&g;U ad[26],F;vector<U> b4[26];int best;vector<U> sol;long long wezly;
 Ext(const G&G_):g(G_){F=(1u<<g.n)-1;for(int i=0;i<g.n;i++)ad[i]=F&~g.a[i]&~(1u<<i);for(int i=0;i<g.n;i++)for(int j=0;j<i;j++)if(ad[i]>>j&1)for(int k=0;k<j;k++)if((ad[i]&ad[j])>>k&1)for(int l=0;l<k;l++)if((ad[i]&ad[j]&ad[k])>>l&1)b4[i].push_back(1u<<j|1u<<k|1u<<l);}
 void go(int i,U S,U Z,int c,int poz){if(++wezly>400000)return;if(c+min(poz,g.n-i)<best)return;if(i==g.n){if(c>best){best=c;sol.clear();}if(sol.size()<50)sol.push_back(S);return;}
  U N=g.a[i]&S;bool ok=c<13;for(U w=N;w&&ok;w&=w-1)if(g.a[__builtin_ctz(w)]&N)ok=false;if(ok)go(i+1,S|1u<<i,Z,c+1,poz-1);for(U q:b4[i])if((q&~Z)==0)return;go(i+1,S,Z|1u<<i,c,poz);}
 bool licz(int mn){best=mn;sol.clear();wezly=0;go(0,0,0,0,13);return !sol.empty();}};
G dodaj(const G&g,U S){G h=g;for(int i=0;i<g.n;i++)if(S>>i&1)h.a[i]|=1u<<g.n;h.a[g.n]=S;h.n++;return h;}
G perm(const G&g){vector<int>p(g.n);iota(p.begin(),p.end(),0);shuffle(p.begin(),p.end(),rn);G h;h.n=g.n;for(int i=0;i<g.n;i++)h.a[i]=0;for(int i=0;i<g.n;i++)for(int j=0;j<g.n;j++)if(g.a[i]>>j&1)h.a[p[i]]|=1u<<p[j];return h;}
int main(int c,char**v){rn.seed(atoi(v[1]));int m=atoi(v[2]);double T=atof(v[3]);map<int,int> E;map<int,vector<G>> P;string l;
 auto zap=[&](const G&g){int e=g.e();if(e>E[g.n]){E[g.n]=e;P[g.n].clear();}if(e>=E[g.n]-1&&P[g.n].size()<400)P[g.n].push_back(g);};
 while(getline(cin,l)){G g;g.n=l[0]-63;for(int i=0;i<g.n;i++)g.a[i]=0;int k=0,s=0;for(int j=1;j<g.n;j++)for(int i=0;i<j;i++,k++)if((l[1+k/6]-63)>>(5-k%6)&1){g.a[i]|=1u<<j;g.a[j]|=1u<<i;s++;}
  if(s>138){U F=(1u<<g.n)-1;for(int i=0;i<g.n;i++)g.a[i]=F&~g.a[i]&~(1u<<i);} if(g.e()<124)continue;zap(g);function<void(const G&,int,int)> us=[&](const G&h,int od,int ile){if(!ile)return;for(int x=od;x<h.n;x++){G q=usun(h,x);if(q.e()+2>=E[q.n])zap(q);us(q,x,ile-1);}};us(g,0,24-max(m,20));}
 printf("z podgrafow (4,5,24):");for(auto&p:E)printf(" %d:%d",p.first,p.second);puts("");fflush(stdout);
 auto t0=chrono::steady_clock::now();auto cz=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};long long kr=0;int naj=E[m];vector<G> pool=P[m];double tn=0;if(pool.empty())return 1;G cur=pool[rn()%pool.size()];
 while(cz()<T){kr++;if(rn()%300==0)cur=pool[rn()%pool.size()];int k=1+rn()%5;G h=cur;for(int i=0;i<k;i++)h=usun(h,rn()%h.n);bool ok=true;for(int i=0;i<k&&ok;i++){h=perm(h);Ext x(h);int mn=0;if(!x.licz(mn)){ok=false;break;}h=dodaj(h,x.sol[rn()%x.sol.size()]);}if(!ok)continue;int e=h.e();if(e>=cur.e()-(rn()%8==0)){cur=h;}if(e>naj){naj=e;tn=cz();pool.clear();printf("m=%d nowe maksimum %d po %.0f s\n",m,e,tn);fflush(stdout);}if(e==naj&&pool.size()<300)pool.push_back(h);}
 for(size_t q=0;q<min<size_t>(3,pool.size());q++){printf("GRAF");for(int i=0;i<pool[q].n;i++)printf(" %x",pool[q].a[i]);puts("");}printf("m=%d WYNIK: %d (krokow %lld, ostatnia poprawa po %.0f s)\n",m,naj,kr,tn);}

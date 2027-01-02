// Claude, 2.01.2027: niezalezne sprawdzenie. Baza = graf (5,5,42) bez dwoch wierzcholkow (40). Wszystkie legalne nowe wiersze, zgodne pary i TROJKI (rozszerzenie do 43) we wszystkich kolorach miedzy nowymi.
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long L;
#define T __builtin_ctzll
#define P __builtin_popcountll
int n=40;L a[2][42];vector<L> Kc[2];vector<int> inc[2][40];vector<L> sol;long wez;
void go(L S,L N){ // S czerwone, N niebieskie; propagacja
 wez++;while(true){bool zm=false;for(int k=0;k<2;k++){L mam=k?S:N,zla=k?N:S;for(L q:Kc[k])if(!(q&zla)){L r=q&~mam;if(!r)return;if(!(r&(r-1))){if(k){N|=r;zla|=r;}else{S|=r;zla|=r;}zm=true;}}}if(!zm)break;}
 L w=((1ull<<n)-1)&~S&~N;if(!w){sol.push_back(S);return;}
 int b=-1,bc=-1;static int c[40];memset(c,0,sizeof c);for(int k=0;k<2;k++){L mam=k?S:N,zla=k?N:S;for(L q:Kc[k])if(!(q&zla)){L r=q&~mam;int p=P(r);if(p<=3)for(L y=r;y;y&=y-1)c[T(y)]+=p==2?8:1;}}
 for(L y=w;y;y&=y-1){int i=T(y);if(c[i]>bc)bc=c[i],b=i;}go(S|1ull<<b,N);go(S,N|1ull<<b);}
bool ma3(int k,L W){for(L x=W;x;x&=x-1){int i=T(x);for(L y=a[k][i]&W&~((2ull<<i)-1);y;y&=y-1)if(a[k][i]&a[k][T(y)]&W)return true;}return false;}
bool ma2(int k,L W){for(L x=W;x;x&=x-1)if(a[k][T(x)]&W)return true;return false;}
int main(int c,char**v){int cz=atoi(v[1]),il=atoi(v[2]);double lim=atof(v[3]);string l;vector<string>G;while(cin>>l)G.push_back(l);long baz=0,tr=0,wier=0,maxw=0,par=0;map<long,long>H;auto t0=time(0);long nr=-1;mt19937 rg(7);vector<array<int,3>>Z;for(int g=0;g<(int)G.size();g++)for(int i=0;i<42;i++)for(int j=0;j<i;j++)Z.push_back({g,i,j});shuffle(Z.begin(),Z.end(),rg);
 for(auto&z:Z){nr++;if(nr%il!=cz)continue;if(difftime(time(0),t0)>lim)break;L A[42]={};int k=0;string&s=G[z[0]];for(int j=1;j<42;j++)for(int i=0;i<j;i++,k++)if((s[1+k/6]-63)>>(5-k%6)&1){A[i]|=1ull<<j;A[j]|=1ull<<i;}
  vector<int>V;for(int i=0;i<42;i++)if(i!=z[1]&&i!=z[2])V.push_back(i);memset(a,0,sizeof a);for(int x=0;x<40;x++)for(int y=0;y<40;y++)if(x!=y)a[A[V[x]]>>V[y]&1][x]|=1ull<<y;
  for(int q=0;q<2;q++){Kc[q].clear();for(int x=0;x<40;x++)for(L y=a[q][x]&~((2ull<<x)-1);y;y&=y-1){int i=T(y);for(L w=a[q][x]&a[q][i]&~((2ull<<i)-1);w;w&=w-1){int j=T(w);for(L u=a[q][x]&a[q][i]&a[q][j]&~((2ull<<j)-1);u;u&=u-1)Kc[q].push_back(1ull<<x|1ull<<i|1ull<<j|(u&-u));}}}
  sol.clear();go(0,0);int m=sol.size();wier+=m;maxw=max(maxw,(long)m);H[m]++;L F=(1ull<<40)-1;
  vector<vector<char>>C(m,vector<char>(m,0));for(int x=0;x<m;x++)for(int y=0;y<x;y++){int w=(!ma3(1,sol[x]&sol[y])?1:0)|(!ma3(0,F&~sol[x]&~sol[y])?2:0);C[x][y]=C[y][x]=w;par+=w>0;}
  for(int x=0;x<m;x++)for(int y=0;y<=x;y++){} // blizniaki (ten sam wiersz dwa razy) sprawdzane nizej
  auto zg=[&](int x,int y)->int{if(x!=y)return C[x][y];return (!ma3(1,sol[x])?1:0)|(!ma3(0,F&~sol[x])?2:0);};
  for(int x=0;x<m;x++)for(int y=0;y<=x;y++){int p=zg(x,y);if(!p)continue;for(int w=0;w<=y;w++){int q=zg(x,w),r=zg(y,w);if(!q||!r)continue;bool ok=false;if((p&1)&&(q&1)&&(r&1)&&!ma2(1,sol[x]&sol[y]&sol[w]))ok=true;if((p&2)&&(q&2)&&(r&2)&&!ma2(0,F&~sol[x]&~sol[y]&~sol[w]))ok=true;
     int cz1=!!(p&1)+!!(q&1)+!!(r&1),cz2=!!(p&2)+!!(q&2)+!!(r&2);if((cz1&&cz2)){ // mieszane kolory: istnieje wybor niejednobarwny
       for(int e=1;e<7&&!ok;e++){int P1=(e&1)?1:2,Q1=(e&2)?1:2,R1=(e&4)?1:2;if((p&P1)&&(q&Q1)&&(r&R1))ok=true;}}
     if(ok){tr++;printf("TROJKA graf %d bez %d %d\n",z[0],z[2],z[1]);}}}
  baz++;}
 printf("czesc %d/%d: baz %ld, rozszerzen do 43: %ld, legalnych wierszy srednio %.2f najwiecej %ld, zgodnych par %ld, czas %.0fs\n liczba wierszy:",cz,il,baz,tr,(double)wier/baz,maxw,par,difftime(time(0),t0));int q=0;for(auto&p:H)if(q++<15)printf(" %ld:%ld",p.first,p.second);puts("");}

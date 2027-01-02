// Mocniejsza wersja: czy istnieje JEDEN podzial S (czerwoni sasiedzi nowego) / reszta (niebiescy), w ktorym S nie zawiera pelnej czerwonej kliki, a reszta pelnej niebieskiej? (oba warunki naraz)
// wejscie: linie graph6; (4,5): pelna czerwona krawedz z 4 wspolnymi, pelny niebieski trojkat z 3 wspolnymi; dodatkowo |S|<=13, |reszta|<=17
#include <bits/stdc++.h>
using namespace std;typedef unsigned U;
#define P __builtin_popcount
#define T __builtin_ctz
int main(){string l;long N=0,jest=0;while(cin>>l){int n=l[0]-63;U a[2][24]={};int k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++){int b=(l[1+k/6]-63)>>(5-k%6)&1;a[b][i]|=1u<<j;a[b][j]|=1u<<i;}
 bool k4=false;for(int i=0;i<n;i++)for(U x=a[1][i];x;x&=x-1){U c=a[1][i]&a[1][T(x)];for(U y=c;y;y&=y-1)if(c&a[1][T(y)])k4=true;}if(k4)swap(a[0],a[1]);
 vector<U>F[2];for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){if(a[1][i]>>j&1&&P(a[1][i]&a[1][j])==4)F[1].push_back(1u<<i|1u<<j);if(a[0][i]>>j&1)for(int q=j+1;q<n;q++)if(a[0][i]>>q&1&&a[0][j]>>q&1&&P(a[0][i]&a[0][j]&a[0][q])==3)F[0].push_back(1u<<i|1u<<j|1u<<q);}
 function<bool(U,U)>go=[&](U S,U B){while(true){bool z=false;for(int c=0;c<2;c++){U &m=c?S:B,&d=c?B:S;for(U f:F[c])if(!(f&d)){U r=f&~m;if(!r)return false;if(!(r&(r-1))){d|=r;z=true;}}}if(!z)break;}if(P(S)>13||P(B)>17)return false;U w=((1u<<n)-1)&~S&~B;if(!w)return true;int i=T(w);return go(S|1u<<i,B)||go(S,B|1u<<i);};
 N++;if(go(0,0)){jest++;if(jest<4)printf("PODZIAL ISTNIEJE %s\n",l.c_str());}}
 printf("grafow %ld, z dopuszczalnym podzialem %ld\n",N,jest);}

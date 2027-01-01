// Claude, 1.01.2027. Dla kazdego grafu (4,5,24) (bez czerwonej K4, bez niebieskiej K5): liczba czerwonych krawedzi z 4 wspolnymi czerwonymi sasiadami.
// Z wierzcholkiem v stopnia 24 taka krawedz daje pelny trojkat. Dodatkowo: ile rozlacznych, ile wierzcholkow z czerwonym stopniem 12,13.
#include <bits/stdc++.h>
using namespace std;int main(){string l;map<int,long>H,P,S;long N=0;int mn=99999;string arg;while(getline(cin,l)){if(l.empty())continue;int n=l[0]-63;unsigned a[24]={};int k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++)if((l[1+k/6]-63)>>(5-k%6)&1){a[i]|=1u<<j;a[j]|=1u<<i;}
 unsigned F=(1u<<n)-1;auto k4=[&](){for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(a[i]>>j&1){unsigned c=a[i]&a[j];for(unsigned w=c;w;w&=w-1)if(c&a[__builtin_ctz(w)])return true;}return false;};
 if(k4()){for(int i=0;i<n;i++)a[i]=F&~a[i]&~(1u<<i);if(k4()){puts("blad: K4 w obu kolorach");return 1;}}
 int c4=0,mx=0;unsigned u=0;for(int i=0;i<n;i++){mx=max(mx,__builtin_popcount(a[i]));for(int j=i+1;j<n;j++)if(a[i]>>j&1){int c=__builtin_popcount(a[i]&a[j]);if(c>4){puts("blad: 5 wspolnych");return 1;}if(c==4){c4++;u|=1u<<i|1u<<j;}}}
 N++;H[c4]++;P[__builtin_popcount(u)]++;S[mx]++;if(c4<mn){mn=c4;arg=l;}}
 printf("grafow %ld, najmniej krawedzi z 4 wspolnymi sasiadami: %d  (%s)\n",N,mn,arg.c_str());printf("najmniejsze wartosci:");int i=0;for(auto&p:H)if(i++<8)printf(" %d:%ld",p.first,p.second);printf("\nnajwiecej: %d\nwierzcholkow na takich krawedziach:",H.rbegin()->first);for(auto&p:P)printf(" %d:%ld",p.first,p.second);printf("\nnajwiekszy stopien:");for(auto&p:S)printf(" %d:%ld",p.first,p.second);puts("");}

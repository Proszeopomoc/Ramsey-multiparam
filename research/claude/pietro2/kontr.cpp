// Claude, 1.01.2027: najmniejsza liczba pelnych krawedzi (4 wspolnych czerwonych sasiadow) po usunieciu k wierzcholkow z grafow (4,5,24) (k<=3 wszystkie podzbiory, dalej zachlannie)
#include <bits/stdc++.h>
using namespace std;typedef unsigned U;int main(){string l;int mn[12];fill(mn,mn+12,9999);while(getline(cin,l)){if(l.empty())continue;int n=24;U a[24]={};int k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++)if((l[1+k/6]-63)>>(5-k%6)&1){a[i]|=1u<<j;a[j]|=1u<<i;}
 U F=(1u<<n)-1;bool t=false;for(int i=0;i<n&&!t;i++)for(int j=i+1;j<n&&!t;j++)if(a[i]>>j&1){U c=a[i]&a[j];for(U w=c;w;w&=w-1)if(c&a[__builtin_ctz(w)]){t=true;break;}}if(t)for(int i=0;i<n;i++)a[i]=F&~a[i]&~(1u<<i);
 vector<U> E;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(a[i]>>j&1&&__builtin_popcount(a[i]&a[j])==4)E.push_back((a[i]&a[j])|1u<<i|1u<<j); // usuniecie dowolnego z 6 wierzcholkow psuje
 auto f=[&](U d){int c=0;for(U e:E)c+=!(e&d);return c;};
 mn[0]=min(mn[0],(int)E.size());for(int i=0;i<n;i++){U d=1u<<i;mn[1]=min(mn[1],f(d));for(int j=0;j<i;j++){U e=d|1u<<j;mn[2]=min(mn[2],f(e));}}
 U d=0;for(int s=1;s<12;s++){int b=99999,bi=0;for(int i=0;i<n;i++)if(!(d>>i&1)){int c=f(d|1u<<i);if(c<b)b=c,bi=i;}d|=1u<<bi;mn[s]=min(mn[s],b);if(!b){for(int q=s;q<12;q++)mn[q]=0;break;}}}
 for(int s=0;s<12;s++)printf("%d wierzcholkow: %d\n",24-s,mn[s]);}

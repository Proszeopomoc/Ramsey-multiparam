// Claude, 1.01.2027: dokladne maksima liczby k-zbiorow bez jednokolorowego trojkata (k=3,4,5) po WSZYSTKICH grafach (4,4,n) z pelnych list McKaya.
#include <bits/stdc++.h>
using namespace std; int main(){string l;map<int,array<long long,6>> M;while(getline(cin,l)){if(l.empty())continue;int n=l[0]-63;unsigned a[18]={};int k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++)if((l[1+k/6]-63)>>(5-k%6)&1){a[i]|=1u<<j;a[j]|=1u<<i;}
 unsigned F=(1u<<n)-1;long long c[6]={};auto mono=[&](int x,int y,int z){int p=a[x]>>y&1;return p==(int)(a[x]>>z&1)&&p==(int)(a[y]>>z&1);};(void)F;
 for(int x=0;x<n;x++)for(int y=0;y<x;y++)for(int z=0;z<y;z++)if(!mono(x,y,z)){c[3]++;for(int w=0;w<z;w++)if(!mono(x,y,w)&&!mono(x,z,w)&&!mono(y,z,w)){c[4]++;for(int u=0;u<w;u++)if(!mono(x,y,u)&&!mono(x,z,u)&&!mono(x,w,u)&&!mono(y,z,u)&&!mono(y,w,u)&&!mono(z,w,u))c[5]++;}}
 auto&m=M[n];m[0]++;long long s=c[3]+c[4]+c[5];for(int i=3;i<6;i++)m[i]=max(m[i],c[i]);m[1]=max(m[1],s);}
 for(auto&p:M)printf("%d %lld %lld %lld %lld %lld\n",p.first,p.second[0],p.second[3],p.second[4],p.second[5],p.second[1]);}

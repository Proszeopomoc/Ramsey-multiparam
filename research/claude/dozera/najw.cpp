// najwiekszy zbior bez jednokolorowej czworki (metoda rosyjskich lalek)
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long U;int main(int c,char**v){int g;cin>>g;map<int,int> w;int kr=atoi(v[1]);for(int q=0;q<g;q++){U A[2][42];for(int i=0;i<42;i++){cin>>A[0][i];A[1][i]=((1ULL<<42)-1)&~A[0][i]&~(1ULL<<i);}if(q%kr)continue;vector<U> at[42];for(int s=0;s<2;s++)for(int i=0;i<42;i++)for(int j=0;j<i;j++)if(A[s][i]>>j&1)for(int k=0;k<j;k++)if((A[s][i]&A[s][j])>>k&1)for(int l=0;l<k;l++)if((A[s][i]&A[s][j]&A[s][k])>>l&1)at[l].push_back(1ULL<<i|1ULL<<j|1ULL<<k);
 int mx[43]={};int best=0;function<void(int,U,int)> go=[&](int i,U S,int k){if(k>best)best=k;if(i<0||k+mx[i]<=best)return; /* od gory w dol */ bool ok=true;for(U e:at[i])if((e&~S)==0){ok=false;break;}if(ok)go(i-1,S|1ULL<<i,k+1);go(i-1,S,k);};
 // mx[i]: najwiekszy w {0..i}
 for(int i=0;i<42;i++){best=i?mx[i-1]:0;mx[i]=best+1;go(i,0,0);mx[i]=best;}w[mx[41]]++;}
 for(auto&p:w)printf("najwiekszy zbior bez czworki = %d: grafow %d\n",p.first,p.second);}

// Claude, 1.01.2027: rodziny (3,k) na n wierzcholkach od zera: v + d niezaleznych sasiadow + H z (3,k-1). Wejscie: k n d, potem grafy H (n-1-d maski).
#include <bits/stdc++.h>
using namespace std; int k,n,d,m; vector<int> A; vector<unsigned char> al; vector<int> I; int S[8]; long long ile=0; bool tylko;
void go(int i,int p){ if(i==d){ ile++; if(tylko) return; // v=0, sasiedzi 1..d, H dalej
   vector<unsigned> a(n,0); auto e=[&](int x,int y){a[x]|=1u<<y;a[y]|=1u<<x;}; for(int j=0;j<d;j++){e(0,1+j);for(int h=0;h<m;h++)if(S[j]>>h&1)e(1+j,1+d+h);} for(int x=0;x<m;x++)for(int y=0;y<x;y++)if(A[x]>>y&1)e(1+d+x,1+d+y);
   for(int x=0;x<n;x++)printf("%x%c",a[x],x+1<n?' ':'\n'); return;}
 for(int q=p;q<(int)I.size();q++){ S[i]=I[q]; bool ok=true; for(int w=0;w<(1<<i)&&ok;w++){int u=S[i],c=1;for(int j=0;j<i;j++)if(w>>j&1){u|=S[j];c++;} int r=((1<<m)-1)&~u; if(al[r]+c>=k) ok=false;} if(ok) go(i+1,q);} }
int main(int c,char**v){k=atoi(v[1]);n=atoi(v[2]);d=atoi(v[3]);tylko=c>4;m=n-1-d;A.resize(m);string l;long long g=0,skl=0;while(true){bool ok=true;for(int i=0;i<m;i++)if(!(cin>>hex>>A[i])){ok=false;break;}if(!ok)break;g++;
  al.assign(1<<m,0);I.clear();for(int s=0;s<(1<<m);s++){if(s){int h=31-__builtin_clz(s);al[s]=max<int>(al[s&~(1<<h)],1+al[s&~(1<<h)&~A[h]]);} bool nz=true;for(int t=s;t&&nz;t&=t-1)if(A[__builtin_ctz(t)]&s)nz=false;if(nz)I.push_back(s);} long long p=ile;go(0,0);skl+=ile>p; if(m==0)break;}
 fprintf(stderr,"k=%d n=%d stopien %d: grafow H %lld, daje sie skleic %lld, sklejen %lld\n",k,n,d,g,skl,ile);}

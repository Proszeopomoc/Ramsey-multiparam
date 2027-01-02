// Claude, 2.01.2027: graf cykliczny na n wierzcholkach = ciag n/2 bitow (kolor zalezy tylko od odleglosci). Ile ciagow nie ma K5 w zadnym kolorze? Pelne przeszukanie.
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long L;int main(int c,char**v){for(int n=atoi(v[1]);n<=atoi(v[2]);n++){int h=n/2;long ok=0;string p;L F=(1ull<<n)-1;auto rot=[&](L x,int k){return k?((x<<k)|(x>>(n-k)))&F:x;};
 auto zly=[&](L S){for(L a=S;a;a&=a-1){int x=__builtin_ctzll(a);L s2=S&rot(S,x)&~((2ull<<x)-1);for(L b=s2;b;b&=b-1){int y=__builtin_ctzll(b);L s3=s2&rot(S,y)&~((2ull<<y)-1);for(L d=s3;d;d&=d-1){int z=__builtin_ctzll(d);if(s3&rot(S,z)&~((2ull<<z)-1))return true;}}}return false;};
 for(unsigned m=0;m<(1u<<(h-1));m++){L S=0;for(int i=1;i<=h;i++)if(m>>(i-1)&1)S|=1ull<<i|1ull<<(n-i);L T=F&~S&~1ull;if(!zly(S)&&!zly(T)){if(!ok)for(int i=1;i<=h;i++)p+=char('0'+(m>>(i-1)&1));ok++;}}
 printf("n=%d: dobrych ciagow (do zamiany kolorow) %ld z %u  %s\n",n,ok,1u<<(h-1),p.c_str());fflush(stdout);}}

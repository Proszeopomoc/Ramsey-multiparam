// Sprawdza katalog (4,5,24): każdy graf ma 24 wierzchołki, brak K4, brak zbioru niezależnego rozmiaru 5.
#include <stdio.h>
#include <stdint.h>
#include <string.h>
typedef uint32_t u32; int n; u32 A[32];
static int k4(){for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)if(A[a]>>b&1){u32 c=A[a]&A[b]&~((2u<<b)-1);for(;c;c&=c-1){int x=__builtin_ctz(c);if(A[x]&c&~((2u<<x)-1))return 1;}}return 0;}
static int ind5(){u32 full=(n==32)?~0u:((1u<<n)-1);u32 B[32];for(int i=0;i<n;i++)B[i]=~A[i]&full&~(1u<<i);
for(int a=0;a<n;a++){u32 s1=B[a]&~((2u<<a)-1);for(u32 t1=s1;t1;t1&=t1-1){int b=__builtin_ctz(t1);u32 s2=s1&B[b]&~((2u<<b)-1);for(u32 t2=s2;t2;t2&=t2-1){int c=__builtin_ctz(t2);u32 s3=s2&B[c]&~((2u<<c)-1);for(u32 t3=s3;t3;t3&=t3-1){int d=__builtin_ctz(t3);if(s3&B[d]&~((2u<<d)-1))return 1;}}}}return 0;}
int main(){char s[200];long ok=0,bad=0,lines=0;while(fgets(s,200,stdin)){lines++;n=s[0]-63;memset(A,0,sizeof A);int k=0,bits[400],nb=0;for(char*p=s+1;*p>=63;p++){int v=*p-63;for(int q=5;q>=0;q--)bits[nb++]=(v>>q)&1;}
for(int j=1;j<n;j++)for(int i=0;i<j;i++)if(bits[k++]){A[i]|=1u<<j;A[j]|=1u<<i;}
if(n==24&&!k4()&&!ind5())ok++;else bad++;}printf("linii %ld, poprawnych (4,5,24) %ld, złych %ld\n",lines,ok,bad);}

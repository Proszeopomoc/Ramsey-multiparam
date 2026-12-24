#include <stdio.h>
#include <stdint.h>
#include <string.h>
int main(){int n=8,id[8][8],m=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)id[i][j]=m++;
uint32_t M5[56];int k=0;for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++)for(int d=c+1;d<n;d++)for(int e=d+1;e<n;e++){int v[5]={a,b,c,d,e};uint32_t x=0;for(int p=0;p<5;p++)for(int q=p+1;q<5;q++)x|=1u<<id[v[p]][v[q]];M5[k++]=x;}
uint32_t M4[70];int S[70];int t=0;uint64_t R[70][4],B[70][4];
for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++)for(int d=c+1;d<n;d++){int v[4]={a,b,c,d};uint32_t x=0;for(int p=0;p<4;p++)for(int q=p+1;q<4;q++)x|=1u<<id[v[p]][v[q]];M4[t]=x;S[t]=(1<<a)|(1<<b)|(1<<c)|(1<<d);
 memset(R[t],0,32);memset(B[t],0,32);for(int y=0;y<256;y++){if((y&S[t])==S[t])R[t][y>>6]|=1ull<<(y&63);if((y&S[t])==0)B[t][y>>6]|=1ull<<(y&63);}t++;}
unsigned long long c8=0,c9=0;
for(uint64_t c=0;c<(1ull<<m);c++){int ok=1;for(int i=0;i<k;i++){uint32_t y=(uint32_t)c&M5[i];if(y==0||y==M5[i]){ok=0;break;}}if(!ok)continue;c8++;
 uint64_t bad[4]={0,0,0,0};for(int i=0;i<70;i++){uint32_t y=(uint32_t)c&M4[i];if(y==M4[i]){for(int w=0;w<4;w++)bad[w]|=R[i][w];}else if(y==0){for(int w=0;w<4;w++)bad[w]|=B[i][w];}}
 c9+=256-__builtin_popcountll(bad[0])-__builtin_popcountll(bad[1])-__builtin_popcountll(bad[2])-__builtin_popcountll(bad[3]);}
printf("%llu %llu\n",c8,c9);}

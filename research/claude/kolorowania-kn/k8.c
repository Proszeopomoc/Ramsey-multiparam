#include <stdio.h>
#include <stdint.h>
int main(){int n=8,id[8][8],m=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)id[i][j]=m++;
uint32_t M[64];int k=0;for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++)for(int d=c+1;d<n;d++)for(int e=d+1;e<n;e++){int v[5]={a,b,c,d,e};uint32_t x=0;for(int p=0;p<5;p++)for(int q=p+1;q<5;q++)x|=1u<<id[v[p]][v[q]];M[k++]=x;}
unsigned long long cnt=0;for(uint64_t c=0;c<(1ull<<m);c++){int ok=1;for(int i=0;i<k;i++){uint32_t y=(uint32_t)c&M[i];if(y==0||y==M[i]){ok=0;break;}}cnt+=ok;}
printf("%llu\n",cnt);}

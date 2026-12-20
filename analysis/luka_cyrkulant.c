// Najwiekszy n z cyrkulantem (s,t): brak czerwonej K_s i niebieskiej K_t. Wystarczy szukac klik przez 0.
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64;
static int n; static u64 N[64];
static int clq(u64 P,int need){ if(need==0) return 1; while(P){ if(__builtin_popcountll(P)<need) return 0;
  int v=63-__builtin_clzll(P); P&=~(1ULL<<v); if(clq(P&N[v],need-1)) return 1;} return 0;}
static int has(u64 S,int k,int red){ // S = maska odleglosci 1..n/2 czerwonych
  for(int i=0;i<n;i++){N[i]=0; for(int j=0;j<n;j++) if(i!=j){int d=(j-i+n)%n; if(d>n/2) d=n-d;
      int r=(S>>d)&1; if(r==red) N[i]|=1ULL<<j;}}
  return clq(N[0],k-1);} // klika zawierajaca 0
int main(int c,char**v){int s=atoi(v[1]),t=atoi(v[2]),lo=atoi(v[3]),hi=atoi(v[4]);
  for(n=lo;n<=hi;n++){int h=n/2; long cnt=0; u64 ex=0;
    for(u64 S=0;S<(1ULL<<(h+1));S+=2){ if(has(S,s,1)) continue; if(has(S,t,0)) continue; cnt++; if(!ex) ex=S;}
    printf("(%d,%d) n=%d: cyrkulantow %ld",s,t,n,cnt); if(cnt){printf("  np. czerwone odl.:"); for(int d=1;d<=h;d++) if((ex>>d)&1) printf(" %d",d);} printf("\n"); fflush(stdout);}
}

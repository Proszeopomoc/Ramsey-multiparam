// Dolna granica R(K(3,3,2)): szukamy 2-kolorowania K_n bez jednokolorowego K(3,3,2) (wyżarzanie).
// K(3,3,2) w G <=> istnieje para {u,v} i rozłączne trójki A,B we wspólnym sąsiedztwie N(u)∩N(v) z pełnym K(3,3) między A i B.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef uint64_t u64;
int n; u64 G[2][64];
static inline int pc(u64 x){return __builtin_popcountll(x);}
long cost_col(int c){
  long tot=0;
  for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){
    u64 N=G[c][u]&G[c][v]; if(pc(N)<6)continue;
    int idx[64],m=0; for(u64 t=N;t;t&=t-1)idx[m++]=__builtin_ctzll(t);
    for(int i=0;i<m;i++)for(int j=i+1;j<m;j++)for(int k=j+1;k<m;k++){
      u64 X=N&G[c][idx[i]]&G[c][idx[j]]&G[c][idx[k]]; int x=pc(X); if(x>=3) tot+=(long)x*(x-1)*(x-2)/6;
    }
  }
  return tot;
}
long cost(){return cost_col(0)+cost_col(1);}
void setc(int a,int b,int c){G[c][a]|=1ULL<<b;G[c][b]|=1ULL<<a;G[1-c][a]&=~(1ULL<<b);G[1-c][b]&=~(1ULL<<a);}
int main(int argc,char**argv){
  n=atoi(argv[1]); long iters=atol(argv[2]); srand(atoi(argv[3]));
  for(int a=0;a<n;a++){G[0][a]=G[1][a]=0;}
  for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)setc(a,b,rand()&1);
  long c=cost(),best=c; double T=2.0;
  for(long it=0;it<iters&&c>0;it++){
    int a=rand()%n,b=rand()%n; if(a==b)continue;
    int col=(G[0][a]>>b)&1?0:1; setc(a,b,1-col); long c2=cost();
    if(c2<=c||exp((c-c2)/T)>rand()/(double)RAND_MAX)c=c2; else setc(a,b,col);
    if(c<best)best=c; T*=0.99995; if(T<0.05)T=0.05;
  }
  printf("n=%d koszt=%ld (najlepszy %ld)\n",n,c,best);
  if(c==0){for(int a=0;a<n;a++){for(int b=0;b<n;b++)putchar(a==b?'-':((G[0][a]>>b)&1?'1':'0'));putchar('\n');}}
}

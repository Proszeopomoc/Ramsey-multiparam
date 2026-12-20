// Clique number of Paley graphs on primes p = 1 mod 4, p < 640.
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#define W 10
static int n; static uint64_t A[640][W]; static int best;
static int pc(uint64_t*m){int s=0;for(int i=0;i<W;i++)s+=__builtin_popcountll(m[i]);return s;}
static void expand(uint64_t*cand,int size){
  int s=pc(cand); if(size+s<=best) return;
  if(!s){ if(size>best) best=size; return; }
  for(int w=0;w<W;w++){ while(cand[w]){ int v=w*64+__builtin_ctzll(cand[w]);
      uint64_t nc[W]; for(int i=0;i<W;i++) nc[i]=cand[i]&A[v][i];
      expand(nc,size+1); cand[w]&=cand[w]-1;
      if(size+pc(cand)<=best) return; } } }
int isprime(int p){ if(p<2) return 0; for(int d=2;d*d<=p;d++) if(p%d==0) return 0; return 1; }
int main(){
  for(int p=5;p<640;p++){ if(!isprime(p)||p%4!=1) continue;
    char sq[640]={0}; for(int x=1;x<p;x++) sq[(x*x)%p]=1;
    n=p; memset(A,0,sizeof A);
    for(int i=0;i<p;i++) for(int j=0;j<p;j++) if(i!=j && sq[((i-j)%p+p)%p]) A[i][j/64]|=1ULL<<(j%64);
    // vertex-transitive: cliques through vertex 0 suffice
    best=0; uint64_t cand[W]; memcpy(cand,A[0],sizeof cand); expand(cand,1-0); 
    printf("%d %d\n",p,best+0); fflush(stdout); }
  return 0; }

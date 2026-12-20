// Residue-class (generalised Paley) colourings mod p: connection set = multiplicative
// subgroup of index k. Record best p giving red clique <= 4 (no K5) and blue clique <= t-1.
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#define W 8
static int n; static uint64_t A[2][512][W]; static int best;
static int pc(uint64_t*m){int s=0;for(int i=0;i<W;i++)s+=__builtin_popcountll(m[i]);return s;}
static void expand(int c,uint64_t*cand,int size){
  int s=pc(cand); if(size+s<=best) return;
  if(!s){ if(size>best) best=size; return; }
  for(int w=0;w<W;w++){ while(cand[w]){ int v=w*64+__builtin_ctzll(cand[w]);
      uint64_t nc[W]; for(int i=0;i<W;i++) nc[i]=cand[i]&A[c][v][i];
      expand(c,nc,size+1); cand[w]&=cand[w]-1;
      if(size+pc(cand)<=best) return; } } }
static int mc(int c){ best=0; uint64_t cand[W]; memcpy(cand,A[c][0],sizeof cand);
  expand(c,cand,1); return best; }   // vertex-transitive
int isprime(int p){ if(p<2) return 0; for(int d=2;d*d<=p;d++) if(p%d==0) return 0; return 1; }
int main(){
 for(int p=5;p<512;p++){ if(!isprime(p)) continue;
  int g=0; for(int a=2;a<p&&!g;a++){ int x=1,ok=1; for(int e=1;e<p-1;e++){ x=(int)((long long)x*a%p); if(x==1){ok=0;break;} } if(ok) g=a; }
  for(int k=2;k<=12;k++){ if((p-1)%k) continue; int m=(p-1)/k;
   char sub[512]={0}; int gk=1; for(int i=0;i<k;i++) gk=(int)((long long)gk*g%p);
   int x=1; for(int i=0;i<m;i++){ sub[x]=1; x=(int)((long long)x*gk%p); }
   if(!sub[p-1]) continue;
   n=p; memset(A,0,sizeof A);
   for(int i=0;i<p;i++) for(int j=0;j<p;j++) if(i!=j){ int d=((i-j)%p+p)%p; A[sub[d]?0:1][i][j/64]|=1ULL<<(j%64); }
   int r=mc(0); if(r>4) continue;            // need no red K5
   int b=mc(1);
   printf("%d %d %d %d\n",p,k,r,b); fflush(stdout); } }
 return 0;}

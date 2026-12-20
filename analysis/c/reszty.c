// Ramsey lower bounds from residue classes modulo a prime (the "rays" of a prime plate).
// Connection set = union of cosets of the multiplicative subgroup of index k mod p.
// Prints the best (s,t) each colouring avoids: red clique < s, blue clique < t.
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
static int n; static uint64_t A[2][160][3];   // 0 = red, 1 = blue, rows as 192-bit masks
static int best;
static int pc(uint64_t*m){return __builtin_popcountll(m[0])+__builtin_popcountll(m[1])+__builtin_popcountll(m[2]);}
static void expand(int c,uint64_t*cand,int size){
  int s=pc(cand);
  if(size+s<=best) return;
  if(!s){ if(size>best) best=size; return; }
  for(int w=0;w<3;w++){ uint64_t m=cand[w];
    while(m){ int v=w*64+__builtin_ctzll(m); m&=m-1;
      uint64_t nc[3]; for(int i=0;i<3;i++) nc[i]=cand[i]&A[c][v][i];
      // remove v and all before it from cand for the recursion
      expand(c,nc,size+1);
      cand[w]&=~(1ULL<<(v-w*64));
      if(size+pc(cand)<=best) return; } }
}
static int maxclique(int c){ best=0; uint64_t cand[3]={0,0,0};
  for(int i=0;i<n;i++) cand[i/64]|=1ULL<<(i%64);
  expand(c,cand,0); return best; }
int main(){int primes[]={13,17,29,37,41,53,61,73,89,97,101,109,113,0};
 printf("p  idx  |S|  red clique  blue clique   ->  R(s+1,t+1) > p\n");
 for(int pi=0;primes[pi];pi++){ int p=primes[pi];
  // find a primitive root
  int g=0; for(int a=2;a<p&&!g;a++){ int x=1,ok=1; for(int e=1;e<p-1;e++){ x=x*a%p; if(x==1){ok=0;break;} } if(ok) g=a; }
  for(int k=2;k<=6;k++){ if((p-1)%k) continue;
   int m=(p-1)/k; int sub[160]={0}; int x=1;
   for(int i=0;i<m;i++){ sub[x]=1; x=(int)((long long)x*((long long)g*g%p)%p); }
   // index-k subgroup: powers of g^k
   memset(sub,0,sizeof sub); x=1; int gk=1; for(int i=0;i<k;i++) gk=(int)((long long)gk*g%p);
   for(int i=0;i<m;i++){ sub[x]=1; x=(int)((long long)x*gk%p); }
   if(!sub[p-1]) continue;                  // need -1 in S for an undirected graph
   n=p; memset(A,0,sizeof A);
   for(int i=0;i<p;i++) for(int j=0;j<p;j++) if(i!=j){ int d=((i-j)%p+p)%p;
     int c=sub[d]?0:1; A[c][i][j/64]|=1ULL<<(j%64); }
   int r=maxclique(0), b=maxclique(1);
   printf("%3d  %d  %4d   %2d   %2d        R(%d,%d) > %d\n",p,k,m,r,b,r+1,b+1,p);
   fflush(stdout); } }
 return 0;}

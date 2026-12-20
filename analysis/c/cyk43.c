// Exhaustive search over ALL circulant colourings of K_n for n = 43, 44, 45:
// is there one with no monochromatic K5?  (A cyclic colouring is given by a subset
// S of {1..n/2}; edge ij is red iff the circular distance is in S.)
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
static int n; static uint64_t A[2][64]; static int LIM;
// vertex-transitive: a clique of size k exists iff one through vertex 0 exists
static int has(int c,uint64_t cand,int sz,int need){
  if(sz==need) return 1;
  if(sz+__builtin_popcountll(cand)<need) return 0;
  while(cand){ int v=__builtin_ctzll(cand); cand&=cand-1;
    if(has(c,cand&A[c][v],sz+1,need)) return 1;
    if(sz+1+__builtin_popcountll(cand)<need) return 0; }
  return 0;
}
int main(int argc,char**argv){
  n=atoi(argv[1]); LIM=atoi(argv[2]);
  int H=n/2; long found=0, tested=0;
  for(long m=0;m<(1L<<H);m++){
    memset(A,0,sizeof A);
    for(int i=0;i<n;i++) for(int j=0;j<n;j++) if(i!=j){
      int d=i-j; if(d<0)d=-d; if(d>n-d) d=n-d;
      int c=(m>>(d-1)&1)?0:1; A[c][i]|=1ULL<<j; }
    tested++;
    // clique through vertex 0
    if(has(0,A[0][0],1,LIM)) continue;
    if(has(1,A[1][0],1,LIM)) continue;
    found++;
    if(found<=3){ printf("  n=%d FOUND: red distances",n);
      for(int d=1;d<=H;d++) if(m>>(d-1)&1) printf(" %d",d); printf("\n"); }
  }
  printf("n = %2d: %ld circulant colourings tested, %ld with no monochromatic K%d\n",n,tested,found,LIM);
  return 0;}

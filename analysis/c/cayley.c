// Cayley colourings on an arbitrary group given by its multiplication table.
// Reads: n, then n*n table, then the number of inverse-classes and their members.
// Searches all symmetric connection sets S (unions of inverse-pairs) for one with
// no monochromatic K5.
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
static int n; static uint64_t A[2][64]; static int LIM;
static int has(int c,uint64_t cand,int sz,int need){
  if(sz==need) return 1;
  if(sz+__builtin_popcountll(cand)<need) return 0;
  while(cand){ int v=__builtin_ctzll(cand); cand&=cand-1;
    if(has(c,cand&A[c][v],sz+1,need)) return 1;
    if(sz+1+__builtin_popcountll(cand)<need) return 0; }
  return 0; }
int tab[64][64], cls[64], ncls, quo[64][64];
int main(int argc,char**argv){
  LIM=atoi(argv[1]);
  scanf("%d",&n);
  for(int i=0;i<n;i++) for(int j=0;j<n;j++) scanf("%d",&tab[i][j]);
  scanf("%d",&ncls);
  for(int i=0;i<n;i++) scanf("%d",&cls[i]);   // class index of each element, -1 for identity
  for(int i=0;i<n;i++) for(int t=0;t<n;t++) quo[i][tab[i][t]]=t;   // precompute i^{-1}j
  long found=0;
  for(long m=0;m<(1L<<ncls);m++){
    memset(A,0,sizeof A);
    for(int i=0;i<n;i++) for(int j=0;j<n;j++) if(i!=j){
      int k=quo[i][j];
      int c=(cls[k]>=0 && (m>>cls[k]&1))?0:1;
      A[c][i]|=1ULL<<j; }
    if(has(0,A[0][0],1,LIM)) continue;
    if(has(1,A[1][0],1,LIM)) continue;
    found++;
    if(found<=2){ printf("  FOUND: red classes"); for(int t=0;t<ncls;t++) if(m>>t&1) printf(" %d",t); printf("\n"); }
  }
  printf("groups of order %d: %ld symmetric Cayley colourings with no monochromatic K%d (of %ld)\n",
         n,found,LIM,1L<<ncls);
  return 0; }

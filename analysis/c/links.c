// For every graph (graph6 on stdin): min over non-adjacent pairs of common neighbours,
// and min over adjacent pairs of common non-neighbours. Prints histogram.
#include <stdio.h>
#include <string.h>
#include <stdint.h>
int main(){char s[4096]; long hr[64]={0},hb[64]={0}; long ng=0; int N=0;
 while(scanf("%4095s",s)==1){ int n=s[0]-63; N=n; uint64_t A[64]={0}; int bit=0; char*p=s+1;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){ int c=p[bit/6]-63; if(c>>(5-bit%6)&1){A[i]|=1ULL<<j;A[j]|=1ULL<<i;} bit++; }
  uint64_t all=(n==64)?~0ULL:((1ULL<<n)-1);
  int mr=99, mb=99;
  for(int u=0;u<n;u++) for(int v=u+1;v<n;v++){
    uint64_t others=all&~(1ULL<<u)&~(1ULL<<v);
    if(A[u]>>v&1){ int w=__builtin_popcountll(others&~A[u]&~A[v]); if(w<mb)mb=w; }
    else { int x=__builtin_popcountll(A[u]&A[v]); if(x<mr)mr=x; } }
  hr[mr]++; hb[mb]++; ng++; }
 printf("graphs %ld (n=%d)\nmin common RED nbrs over BLUE pairs (links of outer vertex to inner red layer):",ng,N);
 for(int i=0;i<64;i++) if(hr[i]) printf(" %d:%ld",i,hr[i]);
 printf("\nmin common BLUE nbrs over RED pairs (same in the other colour):");
 for(int i=0;i<64;i++) if(hb[i]) printf(" %d:%ld",i,hb[i]);
 printf("\n"); return 0;}

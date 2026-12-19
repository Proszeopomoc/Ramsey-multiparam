// Hamiltonian cycle test (bitmask DP), reads: k then k lines of adjacency bitmasks; prints 1/0
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(){int k; while(scanf("%d",&k)==1){unsigned adj[32];for(int i=0;i<k;i++)scanf("%u",&adj[i]);
 if(k<3){printf("0\n");continue;}
 unsigned N=1u<<k; unsigned *dp=calloc(N,sizeof(unsigned)); // dp[mask] = set of end vertices reachable from 0 through mask
 dp[1]=1;
 for(unsigned m=1;m<N;m++){ if(!(m&1)||!dp[m])continue; unsigned e=dp[m];
  for(int v=0;v<k;v++) if(e>>v&1){ unsigned nx=adj[v]&~m; while(nx){int w=__builtin_ctz(nx); nx&=nx-1; dp[m|1u<<w]|=1u<<w;} } }
 unsigned e=dp[N-1]; int ok=0; for(int v=1;v<k;v++) if((e>>v&1)&&(adj[v]&1)) ok=1;
 printf("%d\n",ok); fflush(stdout); free(dp);} return 0;}

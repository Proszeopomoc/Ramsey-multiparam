// Cayley colourings by backtracking with pruning.  Classes are assigned red or blue
// one at a time; committed edges only grow, so once a monochromatic K5 appears the
// whole subtree is dead.  Cayley graphs are vertex-transitive, so a clique exists iff
// one through the identity does.
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
static int n, ncls, LIM, ident;
static int quo[64][64], cls[64];
static uint64_t adj[2][64];
static long nodes=0, found=0;
static int has(int c,uint64_t cand,int sz){
  if(sz==LIM) return 1;
  if(sz+__builtin_popcountll(cand)<LIM) return 0;
  while(cand){ int v=__builtin_ctzll(cand); cand&=cand-1;
    if(has(c,cand&adj[c][v],sz+1)) return 1;
    if(sz+1+__builtin_popcountll(cand)<LIM) return 0; }
  return 0; }
static void add(int c,int k){
  for(int i=0;i<n;i++) for(int j=0;j<n;j++) if(i!=j && cls[quo[i][j]]==k) adj[c][i]|=1ULL<<j; }
static void del(int c,int k){
  for(int i=0;i<n;i++) for(int j=0;j<n;j++) if(i!=j && cls[quo[i][j]]==k) adj[c][i]&=~(1ULL<<j); }
static void dfs(int k){
  if(found) return;
  if(k==ncls){ found++; printf("  FOUND a valid colouring\n"); return; }
  nodes++;
  for(int c=0;c<2;c++){
    add(c,k);
    if(!has(c,adj[c][ident],1)) dfs(k+1);
    del(c,k);
    if(found) return; } }
int main(int argc,char**argv){
  LIM=atoi(argv[1]);
  scanf("%d",&n);
  static int tab[64][64];
  for(int i=0;i<n;i++) for(int j=0;j<n;j++) scanf("%d",&tab[i][j]);
  scanf("%d",&ncls);
  for(int i=0;i<n;i++) scanf("%d",&cls[i]);
  for(int i=0;i<n;i++) for(int t=0;t<n;t++) quo[i][tab[i][t]]=t;
  for(int i=0;i<n;i++){ int ok=1; for(int j=0;j<n;j++) if(tab[i][j]!=j) ok=0; if(ok) ident=i; }
  memset(adj,0,sizeof adj);
  dfs(0);
  printf("order %d, %d classes: %s  (%ld search nodes)\n",n,ncls,
         found?"a valid (5,5) Cayley colouring EXISTS":"NO valid (5,5) Cayley colouring",nodes);
  return 0; }

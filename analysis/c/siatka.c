// Points on a 3D lattice, evenly spaced in rows and columns.
// Colour of a pair = decided by its (squared) distance: a set of distance classes is red,
// the rest blue. Search all such colourings, find the largest with no red K_s, no blue K_t.
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
static int n; static uint64_t A[2][96][2]; static int best, LIM;
static int pc(uint64_t*m){return __builtin_popcountll(m[0])+__builtin_popcountll(m[1]);}
static void ex(int c,uint64_t*cd,int sz){
  if(best>=LIM) return;
  int s=pc(cd); if(sz+s<=best) return;
  if(!s){ if(sz>best) best=sz; return; }
  for(int w=0;w<2;w++){ while(cd[w]){ int v=w*64+__builtin_ctzll(cd[w]);
      uint64_t nc[2]={cd[0]&A[c][v][0],cd[1]&A[c][v][1]};
      ex(c,nc,sz+1); cd[w]&=cd[w]-1;
      if(sz+pc(cd)<=best) return; } } }
static int mc(int c){ best=0; uint64_t cd[2]={0,0};
  for(int i=0;i<n;i++) cd[i/64]|=1ULL<<(i%64);
  ex(c,cd,0); return best; }
int px[96],py[96],pz[96];
int main(int argc,char**argv){
 int X=atoi(argv[1]),Y=atoi(argv[2]),Z=atoi(argv[3]); LIM=atoi(argv[4]);
 n=0; for(int a=0;a<X;a++)for(int b=0;b<Y;b++)for(int c=0;c<Z;c++){px[n]=a;py[n]=b;pz[n]=c;n++;}
 if(n>96){printf("too big\n");return 0;}
 int d2[96][96], vals[400], nv=0;
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){ int dx=px[i]-px[j],dy=py[i]-py[j],dz=pz[i]-pz[j];
   d2[i][j]=dx*dx+dy*dy+dz*dz; }
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){ int v=d2[i][j],f=0;
   for(int k=0;k<nv;k++) if(vals[k]==v) f=1;
   if(!f) vals[nv++]=v; }
 // sort distance values
 for(int i=0;i<nv;i++)for(int j=i+1;j<nv;j++) if(vals[j]<vals[i]){int t=vals[i];vals[i]=vals[j];vals[j]=t;}
 printf("grid %dx%dx%d: %d points, %d distinct squared distances:",X,Y,Z,n,nv);
 for(int k=0;k<nv;k++) printf(" %d",vals[k]); printf("\n");
 if(nv>22){printf("too many classes to enumerate\n");return 0;}
 int bs=99,bt=99; long bm=0;
 for(long m=0;m< (1L<<nv); m++){
   memset(A,0,sizeof A);
   for(int i=0;i<n;i++)for(int j=0;j<n;j++) if(i!=j){ int v=d2[i][j],k=0;
     while(vals[k]!=v) k++;
     int c=(m>>k&1)?0:1; A[c][i][j/64]|=1ULL<<(j%64); }
   int r=mc(0); if(r>=LIM) continue;
   int b=mc(1); if(b>=LIM) continue;
   if(r+b<bs+bt){ bs=r;bt=b;bm=m; } }
 if(bs<99) printf("  best: no red K%d, no blue K%d  -> R(%d,%d) > %d   (red classes mask %ld)\n",bs+1,bt+1,bs+1,bt+1,n,bm);
 else printf("  no colouring with both cliques < %d\n",LIM);
 return 0;}

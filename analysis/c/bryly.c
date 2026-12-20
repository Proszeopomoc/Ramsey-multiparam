// Point sets built from regular solids (corners, edge midpoints, face centres, nested
// copies).  Colour each pair by its distance class; search all red/blue splits.
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
#include <math.h>
static int n; static uint64_t A[2][128][2]; static int best, LIM;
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
double X[128],Y[128],Z[128];
int cls[128][128];
int main(int argc,char**argv){
 LIM=atoi(argv[1]); char name[128]; scanf("%127s %d",name,&n);
 for(int i=0;i<n;i++) scanf("%lf %lf %lf",&X[i],&Y[i],&Z[i]);
 double vals[400]; int nv=0;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
   double dx=X[i]-X[j],dy=Y[i]-Y[j],dz=Z[i]-Z[j];
   double d=sqrt(dx*dx+dy*dy+dz*dz); int f=-1;
   for(int k=0;k<nv;k++) if(fabs(vals[k]-d)<1e-6) f=k;
   if(f<0){ vals[nv]=d; f=nv++; }
   cls[i][j]=cls[j][i]=f; }
 printf("%-34s %3d points, %2d distance classes: ",name,n,nv);
 if(nv>21){ printf("too many to enumerate\n"); return 0; }
 printf("\n");
 int bs=99,bt=99; long bm=0;
 for(long m=0;m<(1L<<nv);m++){
   memset(A,0,sizeof A);
   for(int i=0;i<n;i++)for(int j=0;j<n;j++) if(i!=j){
     int c=(m>>cls[i][j]&1)?0:1; A[c][i][j/64]|=1ULL<<(j%64); }
   int r=mc(0); if(r>=LIM) continue;
   int b=mc(1); if(b>=LIM) continue;
   if(r+b<bs+bt){bs=r;bt=b;bm=m;} }
 if(bs<99) printf("%-34s -> no red K%d, no blue K%d: R(%d,%d) > %d\n","",bs+1,bt+1,bs+1,bt+1,n);
 else printf("%-34s -> no colouring with both cliques < %d\n","",LIM);
 return 0;}

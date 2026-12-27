// Mądrzejsza telefonistka. Dla każdej czekającej rozmowy uv i linii c liczy „ryzyko”:
// ile jednokolorowych K4 w kolorze c przechodziłoby przez uv (krawędzie koloru c w części wspólnej sąsiedztw c).
// Najpierw łączy rozmowę najbardziej zagrożoną (największe ryzyko mniej groźnej linii), linią mniej ryzykowną.
// Rozmowy wymuszone łączy od razu. Opcjonalnie patrzy krok naprzód: odrzuca ruch, po którym propagacja wymuszeń kończy się blokadą.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; int n,LA; u64 A[2][64]; signed char col[64][64];
static unsigned long long r=1; static u64 X(){r^=r<<13;r^=r>>7;r^=r<<17;return r;}
static int zak(int c,int u,int v){u64 S=A[c][u]&A[c][v];while(S){int a=__builtin_ctzll(S);S&=S-1;u64 T=S&A[c][a];while(T){int b=__builtin_ctzll(T);T&=T-1;if(T&A[c][b])return 1;}}return 0;}
static int ryz(int c,int u,int v){u64 S=A[c][u]&A[c][v];int e=0;while(S){int a=__builtin_ctzll(S);S&=S-1;e+=__builtin_popcountll(S&A[c][a]);}return e;}
static void put(int u,int v,int c){col[u][v]=c;A[c][u]|=1ULL<<v;A[c][v]|=1ULL<<u;}
static void unput(int u,int v,int c){col[u][v]=-1;A[c][u]&=~(1ULL<<v);A[c][v]&=~(1ULL<<u);}
// propagacja: łączy wymuszone, zwraca 1 przy blokadzie; zapisuje ruchy na stosie
int st[2000][3],sp;
static int prop(){while(1){int any=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(col[i][j]<0){int zr=zak(0,i,j),zb=zak(1,i,j);if(zr&&zb)return 1;if(zr||zb){int c=zr?1:0;put(i,j,c);st[sp][0]=i;st[sp][1]=j;st[sp][2]=c;sp++;any=1;}}if(!any)return 0;}}
static void undo(int to){while(sp>to){sp--;unput(st[sp][0],st[sp][1],st[sp][2]);}}
int main(int argc,char**argv){n=atoi(argv[1]);int runs=atoi(argv[2]);LA=atoi(argv[3]);r=777+n*31;int E=n*(n-1)/2;double sum=0;int best=0,full=0;
 for(int run=0;run<runs;run++){memset(A,0,sizeof A);memset(col,-1,sizeof col);sp=0;int done=0,dead=0;
  if(prop())dead=1;
  while(!dead){done=sp;if(done==E)break;
   // kandydaci: rozmowy z ryzykiem, posortowane
   int bu=-1,bv=-1,bc=0;long bs=-1;int cand[2000][3],nc=0;
   for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(col[i][j]<0){int a=ryz(0,i,j),b=ryz(1,i,j);int c=a<b?0:(a>b?1:(X()&1));int lo=a<b?a:b,hi=a<b?b:a;long s=(long)hi*1000+lo*10+(X()%10);
     if(nc<2000){cand[nc][0]=i;cand[nc][1]=j;cand[nc][2]=c;nc++;}
     if(LA==2) s=X()%1000000; if(s>bs){bs=s;bu=i;bv=j;bc=c;}}
   if(!LA){put(bu,bv,bc);st[sp][0]=bu;st[sp][1]=bv;st[sp][2]=bc;sp++;if(prop())dead=1;continue;}
   // patrzenie naprzód: spróbuj najbardziej zagrożonej rozmowy w obu liniach, wybierz tę, która daje mniej wymuszeń i nie blokuje
   int ok=0;
   for(int t=0;t<2&&!ok;t++){int c=t?1-bc:bc;int base=sp;put(bu,bv,c);st[sp][0]=bu;st[sp][1]=bv;st[sp][2]=c;sp++;
     if(!prop()){ok=1;}else undo(base);}
   if(!ok)dead=1;}
  done=sp;sum+=done;if(done>best)best=done;if(done==E)full++;}
 printf("n=%d rozmów %d | %s | średnio %.1f (%.1f%%) | najlepiej %d (%.1f%%) | połączyła wszystko: %d z %d\n",n,E,LA==2?"losowa kolejność + mniejsze ryzyko + patrzenie":LA?"patrzy krok naprzód":"bez patrzenia",sum/runs,100*sum/runs/E,best,100.0*best/E,full,runs);}

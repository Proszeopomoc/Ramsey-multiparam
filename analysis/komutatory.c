// Sekwencje 1..D przelaczen krawedzi od grafu K42 (5,5): posrednie grafy moga byc zle, koncowy musi byc czysty.
// Kazda jednobarwna K5 po zmianach musi zawierac zmieniona krawedz -> nastepny ruch musi trafic w te K5 (jak komutator).
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
typedef unsigned long long u64;
#define N 42
static u64 R[N]; static int D; static int F[8][2]; static int nf; static int gi; static long nodes, finals;
static int col(int i,int j){return (R[i]>>j)&1;}
static void flip(int i,int j){R[i]^=1ULL<<j; R[j]^=1ULL<<i;}
static u64 nb(int v,int c){u64 all=((1ULL<<N)-1)&~(1ULL<<v); return c?R[v]:(all&~R[v]);}
// znajdz jednobarwna K5 przez krawedz (i,j); zwraca 1 i wierzcholki w q
static int k5_through(int i,int j,int q[5]){int c=col(i,j); u64 C=nb(i,c)&nb(j,c);
  for(u64 m=C;m;){int a=__builtin_ctzll(m); m&=m-1; u64 C2=C&nb(a,c)&~((2ULL<<a)-1);
    for(u64 m2=C2;m2;){int b=__builtin_ctzll(m2); m2&=m2-1; u64 C3=C2&nb(b,c)&~((2ULL<<b)-1);
      if(C3){q[0]=i;q[1]=j;q[2]=a;q[3]=b;q[4]=__builtin_ctzll(C3);return 1;}}}
  return 0;}
static int inF(int a,int b){for(int k=0;k<nf;k++) if((F[k][0]==a&&F[k][1]==b)||(F[k][0]==b&&F[k][1]==a)) return 1; return 0;}
static void dfs(void){nodes++; int q[5]; int bad=0;
  for(int k=0;k<nf;k++) if(k5_through(F[k][0],F[k][1],q)){bad=1;break;}
  if(!bad){ if(nf>=2){finals++; printf("%d",gi); for(int k=0;k<nf;k++) printf(" %d-%d",F[k][0],F[k][1]); printf("\n");} return; }
  if(nf>=D) return;
  for(int x=0;x<5;x++) for(int y=x+1;y<5;y++){int a=q[x],b=q[y]; if(inF(a,b)) continue;
    // kanonicznosc: nowa krawedz wieksza od pierwszej (uniknij czesci duplikatow)
    flip(a,b); F[nf][0]=a;F[nf][1]=b; nf++; dfs(); nf--; flip(a,b);}
}
int main(int argc,char**argv){D=atoi(argv[1]); char line[512];
  while(fgets(line,sizeof line,stdin)){ int len=strlen(line); while(len&&(line[len-1]=='\n'||line[len-1]=='\r')) line[--len]=0; if(!len) continue;
    memset(R,0,sizeof R); int k=0; int bi=1, bit=5;
    for(int j=1;j<N;j++) for(int i=0;i<j;i++){ int v=line[bi]-63; if((v>>bit)&1){R[i]|=1ULL<<j;R[j]|=1ULL<<i;} if(--bit<0){bit=5;bi++;} }
    for(int i=0;i<N;i++) for(int j=i+1;j<N;j++){ flip(i,j); F[0][0]=i;F[0][1]=j; nf=1; dfs(); nf=0; flip(i,j);}
    fprintf(stderr,"graf %d: wezlow %ld, koncowych %ld\n",gi,nodes,finals); gi++; }
}

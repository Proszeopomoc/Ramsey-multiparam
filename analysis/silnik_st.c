// Silnik "kostki Rubika" dla dowolnego (s,t) i n<=64: sekwencje 1..D zmian krawedzi, kazdy ruch trafia w zla klike.
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
typedef unsigned long long u64;
static int n,S,T,D; static u64 R[64]; static int F[16][2]; static int nf; static int gi; static long nodes;
static int col(int i,int j){return (R[i]>>j)&1;}
static void flip(int i,int j){R[i]^=1ULL<<j; R[j]^=1ULL<<i;}
static u64 nb(int v,int c){u64 all=(n==64?~0ULL:((1ULL<<n)-1))&~(1ULL<<v); return c?R[v]:(all&~R[v]);}
static int q[16],qn;
static int clq(u64 P,int need,int c){ if(!need) return 1; while(P){ if(__builtin_popcountll(P)<need) return 0;
  int v=__builtin_ctzll(P); P&=P-1; q[qn++]=v; if(clq(P&nb(v,c),need-1,c)) return 1; qn--; } return 0;}
static int bad_through(int i,int j){int c=col(i,j); int k=c?S:T; qn=0; q[qn++]=i; q[qn++]=j;
  return clq(nb(i,c)&nb(j,c),k-2,c);}
static int inF(int a,int b){for(int k=0;k<nf;k++) if((F[k][0]==a&&F[k][1]==b)||(F[k][0]==b&&F[k][1]==a)) return 1; return 0;}
static void dfs(void){nodes++; int bad=0, Q[16], QN=0;
  for(int k=0;k<nf;k++) if(bad_through(F[k][0],F[k][1])){bad=1; QN=qn; memcpy(Q,q,sizeof(int)*qn); break;}
  if(!bad){ printf("%d",gi); for(int k=0;k<nf;k++) printf(" %d-%d",F[k][0],F[k][1]); printf("\n"); return; }
  if(nf>=D) return;
  for(int x=0;x<QN;x++) for(int y=x+1;y<QN;y++){int a=Q[x],b=Q[y]; if(inF(a,b)) continue;
    flip(a,b); F[nf][0]=a;F[nf][1]=b; nf++; dfs(); nf--; flip(a,b);}
}
int main(int argc,char**argv){S=atoi(argv[1]);T=atoi(argv[2]);D=atoi(argv[3]); char line[2048];
  while(fgets(line,sizeof line,stdin)){ int len=strlen(line); while(len&&(line[len-1]=='\n'||line[len-1]=='\r')) line[--len]=0; if(!len) continue;
    n=line[0]-63; memset(R,0,sizeof R); int bi=1, bit=5;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ int v=line[bi]-63; if((v>>bit)&1){R[i]|=1ULL<<j;R[j]|=1ULL<<i;} if(--bit<0){bit=5;bi++;} }
    for(int i=0;i<n;i++) for(int j=i+1;j<n;j++){ flip(i,j); F[0][0]=i;F[0][1]=j; nf=1; dfs(); nf=0; flip(i,j);}
    fprintf(stderr,"graf %d: wezlow %ld\n",gi,nodes); gi++; }
}

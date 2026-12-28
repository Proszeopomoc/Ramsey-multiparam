// Dwa mechanizmy zamarzania (Claude, 28.12.2026). Dla każdej krawędzi grafu brzegowego:
//  miękka          - zmiana koloru zostawia graf dobry;
//  nasycenie       - zmiana wypycha stopień końca poza okno Greenwooda–Gleasona (brak wolnej wartościowości);
//  frustracja      - okno pozwala, ale powstaje zakazana klika.
// Wolna wartościowość: czerwona fr(v) = (a-1) - d_r(v), niebieska fb(v) = (b-1) - d_b(v).
// Użycie: mechanizm S T a b < plik.g6   (krawędź w g6 = czerwony, zakaz czerwonej K_S i niebieskiej K_T)
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
typedef uint64_t u64; int n,S,T; u64 A[2][64];
static int has(int c,u64 P,int k){if(k==0)return 1;while(P){int v=__builtin_ctzll(P);P&=P-1;if(__builtin_popcountll(P&A[c][v])>=k-1&&has(c,P&A[c][v],k-1))return 1;}return 0;}
int main(int argc,char**argv){S=atoi(argv[1]);T=atoi(argv[2]);int a=atoi(argv[3]),b=atoi(argv[4]);
 char l[2000];long g=0,soft=0,sat=0,fru=0,tot=0,satR=0,satB=0,fruR=0,fruB=0,frv0=0,V=0;
 while(fgets(l,2000,stdin)){if(l[0]<63)continue;n=l[0]-63;memset(A,0,sizeof A);int bt[3000],nb=0,k=0;
  for(char*p=l+1;*p>=63;p++){int v=*p-63;for(int q=5;q>=0;q--)bt[nb++]=(v>>q)&1;}
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){int c=bt[k++]?0:1;A[c][i]|=1ULL<<j;A[c][j]|=1ULL<<i;}
  int fr[64],fb[64];for(int v=0;v<n;v++){fr[v]=(a-1)-__builtin_popcountll(A[0][v]);fb[v]=(b-1)-__builtin_popcountll(A[1][v]);if(fr[v]==0&&fb[v]==0)frv0++;V++;}
  for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){tot++;int c=(A[0][u]>>v&1)?0:1,nc=1-c;
    // zmiana c -> nc: stopień w kolorze nc rośnie o 1 na obu końcach
    int okno = nc==0 ? (fr[u]>0&&fr[v]>0) : (fb[u]>0&&fb[v]>0);
    int K=nc==0?S:T; int klika=has(nc,A[nc][u]&A[nc][v],K-2);
    if(!klika){soft++; if(!okno){fprintf(stderr,"BLAD: miekka mimo okna\n");return 1;}}
    else if(!okno){sat++; if(c==1)satR++; else satB++;}
    else {fru++; if(c==1)fruR++; else fruB++;}}
  g++;}
 printf("grafów %ld, krawędzi %ld: miękkie %.2f%%, zamrożone przez nasycenie %.2f%%, przez frustrację %.2f%%; "
        "wierzchołki nasycone w obu kolorach %.1f%%\n",g,tot,100.0*soft/tot,100.0*sat/tot,100.0*fru/tot,100.0*frv0/V);}

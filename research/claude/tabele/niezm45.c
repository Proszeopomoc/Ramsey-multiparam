/* Claude, 1.01.2027: niezmienniki grafów z pliku g6 (stdin), jeden wiersz na graf:
   nr e dmin dmax sum_d2 t_red t_blue k4_blue   (krawędź = czerwona; t = trójkąty, k4_blue = zbiory niezależne 4)
   Na końcu (stderr) podsumowanie: rozkład e, min/max każdej kolumny. */
#include <stdio.h>
#include <string.h>
#include <stdint.h>
int main(void){
  char line[512]; long nr=0; int n; uint32_t adj[64];
  long emin=1<<30,emax=-1,hist[400]={0}; long tmin=1<<30,tmax=-1,bmin=1<<30,bmax=-1,kmin=1<<30,kmax=-1;
  while(fgets(line,sizeof line,stdin)){
    if(line[0]<63) continue;
    n=line[0]-63; memset(adj,0,sizeof adj);
    int bit=0,k=1; int len=strlen(line);
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){
      int byte=line[1+bit/6]-63; int b=(byte>>(5-bit%6))&1; bit++;
      if(b){adj[i]|=1u<<j; adj[j]|=1u<<i;}
    }
    (void)k;(void)len;
    uint32_t all=(n==32)?0xffffffffu:((1u<<n)-1);
    long e=0,d2=0; int dmin=99,dmax=0;
    for(int i=0;i<n;i++){int d=__builtin_popcount(adj[i]); e+=d; d2+=(long)d*d; if(d<dmin)dmin=d; if(d>dmax)dmax=d;}
    e/=2;
    long t=0,tb=0,k4=0;
    for(int i=0;i<n;i++){
      uint32_t ni=adj[i]&~((2u<<i)-1);            /* sąsiedzi > i */
      uint32_t bi=(~adj[i])&all&~((2u<<i)-1);      /* nie-sąsiedzi > i */
      for(uint32_t m=ni;m;m&=m-1){int j=__builtin_ctz(m); t+=__builtin_popcount(ni&adj[j]&~((2u<<j)-1));}
      for(uint32_t m=bi;m;m&=m-1){int j=__builtin_ctz(m);
        uint32_t c=bi&~adj[j]&~((2u<<j)-1); tb+=__builtin_popcount(c);
        for(uint32_t m2=c;m2;m2&=m2-1){int l=__builtin_ctz(m2); k4+=__builtin_popcount(c&~adj[l]&~((2u<<l)-1));}}
    }
    printf("%ld %ld %d %d %ld %ld %ld %ld\n",nr,e,dmin,dmax,d2,t,tb,k4);
    if(e<emin)emin=e; if(e>emax)emax=e; hist[e]++;
    if(t<tmin)tmin=t; if(t>tmax)tmax=t; if(tb<bmin)bmin=tb; if(tb>bmax)bmax=tb; if(k4<kmin)kmin=k4; if(k4>kmax)kmax=k4;
    nr++;
  }
  fprintf(stderr,"grafow %ld\ne: %ld..%ld\n",nr,emin,emax);
  for(int i=0;i<400;i++) if(hist[i]) fprintf(stderr,"  e=%d: %ld\n",i,hist[i]);
  fprintf(stderr,"t_red %ld..%ld  t_blue %ld..%ld  k4_blue %ld..%ld\n",tmin,tmax,bmin,bmax,kmin,kmax);
  return 0;
}

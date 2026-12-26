// probSAT (Balint–Schöning) – lokalne przeszukiwanie do ZNAJDOWANIA rozwiązań. Test: czy znajdzie któryś ze 116 grafów w CNF kalibracji 2:21?
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <time.h>
int nv,nc,*cs,*cl,*occ_s,*occ,*ntrue,*val,*unsat,*pos,nun;double cb=2.06,eps=0.9,ptab[64];
unsigned long long rs=88172645463325252ULL;static inline unsigned long long xr(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
int main(int argc,char**argv){FILE*f=fopen(argv[1],"r");long maxflip=atol(argv[2]);rs^=atol(argv[3])*2654435761ULL;
 char line[4096];do fgets(line,4096,f);while(line[0]!='p');sscanf(line,"p cnf %d %d",&nv,&nc);
 cs=malloc(sizeof(int)*(nc+1));int cap=nc*12;cl=malloc(sizeof(int)*cap);int m=0,c=0,x;cs[0]=0;
 while(fscanf(f,"%d",&x)==1){if(x==0){cs[++c]=m;}else cl[m++]=x;}
 int*cnt=calloc(2*nv+2,sizeof(int));for(int i=0;i<m;i++)cnt[cl[i]+nv]++;occ_s=malloc(sizeof(int)*(2*nv+3));occ_s[0]=0;for(int i=0;i<=2*nv;i++)occ_s[i+1]=occ_s[i]+cnt[i];
 occ=malloc(sizeof(int)*m);int*fill=calloc(2*nv+2,sizeof(int));for(int k=0;k<nc;k++)for(int i=cs[k];i<cs[k+1];i++){int l=cl[i]+nv;occ[occ_s[l]+fill[l]++]=k;}
 for(int b=0;b<64;b++)ptab[b]=pow(eps+b,-cb);
 val=malloc(sizeof(int)*(nv+1));for(int v=1;v<=nv;v++)val[v]=xr()&1;
 ntrue=calloc(nc,sizeof(int));unsat=malloc(sizeof(int)*nc);pos=malloc(sizeof(int)*nc);nun=0;
 for(int k=0;k<nc;k++){for(int i=cs[k];i<cs[k+1];i++){int l=cl[i];if((l>0)==val[abs(l)])ntrue[k]++;}if(!ntrue[k]){pos[k]=nun;unsat[nun++]=k;}}
 int best=nun;clock_t t0=clock();
 for(long fl=0;nun;fl++){
  int k=unsat[xr()%nun];double sum=0,pr[16];int L=cs[k+1]-cs[k];
  for(int i=0;i<L;i++){int l=cl[cs[k]+i],v=abs(l);int brk=0;int tl=val[v]?v:-v; // literał obecnie prawdziwy dla v
   for(int j=occ_s[tl+nv];j<occ_s[tl+nv+1];j++)if(ntrue[occ[j]]==1)brk++;
   pr[i]=ptab[brk<63?brk:63];sum+=pr[i];}
  double r=(xr()/(double)~0ULL)*sum;int i=0;while(i<L-1&&(r-=pr[i])>0)i++;
  int v=abs(cl[cs[k]+i]);int oldt=val[v]?v:-v;val[v]^=1;int newt=-oldt;
  for(int j=occ_s[oldt+nv];j<occ_s[oldt+nv+1];j++){int q=occ[j];if(--ntrue[q]==0){pos[q]=nun;unsat[nun++]=q;}}
  for(int j=occ_s[newt+nv];j<occ_s[newt+nv+1];j++){int q=occ[j];if(ntrue[q]++==0){int p=pos[q];unsat[p]=unsat[--nun];pos[unsat[p]]=p;}}
  if(nun<best){best=nun;}
  if((fl&0x3FF)==0&&(double)(clock()-t0)/CLOCKS_PER_SEC>maxflip)break;
 }
 printf("niespełnionych klauzul na końcu %d, najmniej %d, czas %.0f s\n",nun,best,(double)(clock()-t0)/CLOCKS_PER_SEC);
 if(!nun){FILE*o=fopen("model.txt","w");for(int v=1;v<=nv;v++)fprintf(o,"%d ",val[v]?v:-v);fclose(o);printf("ZNALEZIONO ROZWIĄZANIE\n");}
}

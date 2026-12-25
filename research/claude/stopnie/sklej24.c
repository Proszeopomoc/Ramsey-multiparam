// CNF: czy graf (5,5,42) może mieć wierzchołek w o czerwonym stopniu 24, którego czerwone sąsiedztwo to graf H z katalogu (4,5,24)?
// Wierzchołki: w; N = 0..23 (czerwony graf H, ustalony); M = 24..40 (17 wierzchołków, niebieskie sąsiedztwo w).
// Zmienne: krawędzie wewnątrz M oraz N–M (prawda = czerwona). Zakaz czerwonej i niebieskiej K5.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
int H[24][24], var[41][41], nv=0; long ncl=0; FILE*f;
int lit(int a,int b){return var[a<b?a:b][a<b?b:a];}
int main(int argc,char**argv){
  char s[200]; int idx=atoi(argv[1]); FILE*g=fopen(argv[2],"r"); for(int i=0;i<=idx;i++) if(!fgets(s,200,g)) return 1;
  int k=0,bits[400],nb=0; for(char*p=s+1;*p>=63;p++){int v=*p-63;for(int q=5;q>=0;q--)bits[nb++]=(v>>q)&1;}
  for(int j=1;j<24;j++)for(int i=0;i<j;i++){H[i][j]=H[j][i]=bits[k++];}
  for(int a=0;a<41;a++)for(int b=a+1;b<41;b++) if(b>=24) var[a][b]=++nv;
  f=fopen(argv[3],"w"); fprintf(f,"p cnf %d %s\n",nv,"XXXXXXXXXX");
  int S[5];
  // blue K4 in M (z w daje niebieską K5)
  for(S[0]=24;S[0]<41;S[0]++)for(S[1]=S[0]+1;S[1]<41;S[1]++)for(S[2]=S[1]+1;S[2]<41;S[2]++)for(S[3]=S[2]+1;S[3]<41;S[3]++){
    for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)fprintf(f,"%d ",lit(S[i],S[j])); fprintf(f,"0\n"); ncl++;}
  // 5-zbiory z co najmniej jednym wierzchołkiem M
  for(int j=0;j<=4;j++){ // j = |S∩N|
    int m=5-j; int A[5],B[5];
    // wybór j z N
    int cN[5]; for(int i=0;i<j;i++)cN[i]=i;
    while(1){
      int red=1,blue=1; for(int x=0;x<j;x++)for(int y=x+1;y<j;y++){ if(H[cN[x]][cN[y]])blue=0; else red=0; }
      if(red||blue){
        int cM[5]; for(int i=0;i<m;i++)cM[i]=24+i;
        while(1){
          int T[5]; for(int i=0;i<j;i++)T[i]=cN[i]; for(int i=0;i<m;i++)T[j+i]=cM[i];
          if(red){ for(int x=0;x<5;x++)for(int y=x+1;y<5;y++) if(T[y]>=24||T[x]>=24) fprintf(f,"%d ",-lit(T[x],T[y])); fprintf(f,"0\n"); ncl++; }
          if(blue){ for(int x=0;x<5;x++)for(int y=x+1;y<5;y++) if(T[y]>=24||T[x]>=24) fprintf(f,"%d ",lit(T[x],T[y])); fprintf(f,"0\n"); ncl++; }
          int i=m-1; while(i>=0&&cM[i]==41-m+i)i--; if(i<0)break; cM[i]++; for(int q=i+1;q<m;q++)cM[q]=cM[q-1]+1;
        }
      }
      if(j==0)break; int i=j-1; while(i>=0&&cN[i]==24-j+i)i--; if(i<0)break; cN[i]++; for(int q=i+1;q<j;q++)cN[q]=cN[q-1]+1;
    }
  }
  fseek(f,0,SEEK_SET); fprintf(f,"p cnf %d %10ld\n",nv,ncl); fclose(f); fprintf(stderr,"zmiennych %d klauzul %ld\n",nv,ncl);
}

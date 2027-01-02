"""Claude, 2.01.2027 (pytanie M. Machury): ile trojkatow czerwonych i niebieskich widac z macierzy i jak dlugie sa ciagi jednego koloru w wierszu. 328 grafow (5,5,42)."""
import numpy as np
from collections import Counter
def cz(l):
    n=ord(l[0])-63;b=[(ord(c)-63)>>(5-i)&1 for c in l[1:] for i in range(6)];A=np.zeros((n,n),int);k=0
    for j in range(1,n):
        for i in range(j):A[i,j]=A[j,i]=b[k];k+=1
    return A
R=[];ser=Counter();zgod=0;cyk=[]
for l in open('../../../data/r55_42some.g6').read().split():
    A=cz(l);n=42;B=1-A-np.eye(n,dtype=int);r,b=np.trace(A@A@A)//6,np.trace(B@B@B)//6;d=A.sum(1)
    zgod+= r+b==n*(n-1)*(n-2)//6-(d*(41-d)).sum()//2; R.append((min(r,b),max(r,b),A.sum()//2)); m=0
    for i in range(n):
        s=''.join(str(A[i,j]) for j in range(n) if j!=i);m=max(m,max(len(x) for x in s.replace('01','0 1').replace('10','1 0').split()))
    ser[m]+=1
a=np.array(R);print('grafow',len(R),'wzor Goodmana zgodny',zgod);print('mniejszy kolor',a[:,0].min(),a[:,0].max(),'wiekszy',a[:,1].min(),a[:,1].max(),'najwieksza roznica',(a[:,1]-a[:,0]).max(),'krawedzi czerw.',a[:,2].min(),a[:,2].max());print('najdluzszy ciag w wierszu (kolejnosc z katalogu)',sorted(ser.items()))

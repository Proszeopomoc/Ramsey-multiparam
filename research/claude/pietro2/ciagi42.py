"""Claude, 2.01.2027 (pytanie M. Machury): graf jako ciag liczb. Ile z 328 grafow (5,5,42) rozrozniaja ciagi niezalezne od numeracji wierzcholkow."""
import numpy as np
def cz(l):
    n=ord(l[0])-63;b=[(ord(c)-63)>>(5-i)&1 for c in l[1:] for i in range(6)];A=np.zeros((n,n),int);k=0
    for j in range(1,n):
        for i in range(j):A[i,j]=A[j,i]=b[k];k+=1
    return A

G=[cz(l) for l in open('../../../data/r55_42some.g6').read().split()]
def dop(A): return 1-A-np.eye(len(A),dtype=int)
def kan(f): return lambda A:min(f(A),f(dop(A))) # bez rozrozniania kolorow
st=kan(lambda A:tuple(sorted(A.sum(1))))
def kr(A):
    B=dop(A);return tuple(sorted(zip(A.sum(1).tolist(),(np.diag(A@A@A)//2).tolist(),(np.diag(B@B@B)//2).tolist())))
def ws(A):
    C=A@A;B=dop(A);D=B@B;n=len(A);return tuple(np.bincount([C[i,j] for i in range(n) for j in range(i) if A[i,j]],minlength=14))+tuple(np.bincount([D[i,j] for i in range(n) for j in range(i) if B[i,j]],minlength=14))
for nz,f in (('ciag stopni',st),('ciag (stopien, krawedzie w A, krawedzie w B)',kan(kr)),('ile par ma 0,1,2,... wspolnych sasiadow',kan(ws))): print(nz,': roznych ciagow',len(set(map(f,G))),'z',len(G))
print('przyklad ciagu stopni:',st(G[0]))

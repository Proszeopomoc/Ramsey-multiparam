"""Limity 1,2,3 wierszy i wartosci wlasne: grafy Paleya, znane (5,5,42), chaotyczne."""
import numpy as np,glob
def paley(q): S={x*x%q for x in range(1,q)};return np.array([[int((i-j)%q in S) for j in range(q)] for i in range(q)])
def kl(A):
    n=len(A);b=0;m=[int(''.join(map(str,r[::-1])),2) for r in A]
    def go(k,c):
        nonlocal b;b=max(b,k)
        while c and k+bin(c).count('1')>b: x=c&-c;c^=x;go(k+1,c&m[x.bit_length()-1])
    go(0,(1<<n)-1);return b
def mk(A):
    n=len(A);P=A@A*A;o=[int(A.sum(1).max()),int(P.max())];t=0
    for i in range(n):
        for j in np.nonzero(A[i])[0]:
            if j>i: w=A[i]*A[j];x=(A@w)*w; t=max(t,int(x.max()))
    return o+[t]
def opis(nz,A):
    n=len(A);B=1-A-np.eye(n,dtype=int);e=np.sort(np.linalg.eigvalsh(A));r=[abs(x) for x in e[:-1]]
    return f'{nz}: n={n} najw. klika {kl(A)}/{kl(B)} limity czerw {mk(A)} nieb {mk(B)} | najw. wartosc wlasna poza glowna {max(r):.2f}, idealna (1+sqrt n)/2={(1+n**.5)/2:.2f}, roznych wartosci {len(set(np.round(e,4)))}'
for q in (5,13,17,29,37,41,53,61,73,89,97,101,109): print(opis(f'Paley {q}',paley(q)),flush=True)
L=open('../../../data/r55_42some.g6').read().split()
def cz(l):
    n=ord(l[0])-63;b=[(ord(c)-63)>>(5-i)&1 for c in l[1:] for i in range(6)];A=np.zeros((n,n),int);k=0
    for j in range(1,n):
        for i in range(j):A[i,j]=A[j,i]=b[k];k+=1
    return A
for l in (L[0],L[150],L[327]): print(opis('znany 42',cz(l)),flush=True)
for p in sorted(glob.glob('/tmp/ch*_*.txt')):
    for l in open(p).read().split()[:2]:
        n=int((1+(1+8*len(l))**.5)/2);A=np.zeros((n,n),int);A[np.triu_indices(n,1)]=list(map(int,l));print(opis('chaotyczny',A+A.T),flush=True)

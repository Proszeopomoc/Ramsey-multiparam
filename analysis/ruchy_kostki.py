# Graf jak kostka Rubika: "ruchy" na kolorowaniu K42 i ktore z nich zachowuja wlasnosc (5,5).
# Ruch 1: przelacz kolor jednej krawedzi.  Ruch 2: przelaczenie Seidela wzgledem jednego wierzcholka
#        (wszystkie krawedzie przy v zmieniaja kolor).
import sys, collections
sys.path.insert(0,'analysis')
from pierwsze_grafy import g6
from pynauty import Graph, certificate
L=[l.strip() for l in open('data/r55_42some.g6') if l.strip()]
n=42
def cert(A): return certificate(Graph(n,adjacency_dict={v:[u for u in range(n) if A[v][u]] for v in range(n)}))
def comp(A): return [[0 if i==j else 1-A[i][j] for j in range(n)] for i in range(n)]
known={}
for k,l in enumerate(L):
    A=g6(l); known[cert(A)]=k; known[cert(comp(A))]=k
def tri(mask,N):  # czy w zbiorze mask jest trojkat (w grafie o sasiedztwach N)
    m=mask
    while m:
        v=m.bit_length()-1; m&=~(1<<v)
        P=mask&N[v]&((1<<v)-1)
        while P:
            u=P.bit_length()-1; P&=~(1<<u)
            if P&N[u]: return True
    return False
safe_tot=collections.Counter(); targets=collections.Counter(); seidel_ok=0; edges_move=set()
for k,l in enumerate(L):
    A=g6(l)
    R=[sum(1<<j for j in range(n) if A[i][j]) for i in range(n)]
    B=[sum(1<<j for j in range(n) if i!=j and not A[i][j]) for i in range(n)]
    safe=0
    for i in range(n):
        for j in range(i+1,n):
            # po przelaczeniu krawedz ij ma kolor przeciwny; K5 przez ij <=> trojkat we wspolnym sasiedztwie w nowym kolorze
            if A[i][j]: c=B[i]&B[j]; N=B   # staje sie niebieska
            else:       c=R[i]&R[j]; N=R   # staje sie czerwona
            if not tri(c,N):
                safe+=1
                A2=[r[:] for r in A]; A2[i][j]=A2[j][i]=1-A2[i][j]
                t=known.get(cert(A2),'NOWY')
                targets['w katalogu' if t!='NOWY' else 'NOWY']+=1
                if t!='NOWY' and t!=k: edges_move.add((min(k,t),max(k,t)))
    safe_tot[safe]+=1
    for v in range(n):  # Seidel wzgledem {v}
        A2=[r[:] for r in A]
        for u in range(n):
            if u!=v: A2[v][u]=A2[u][v]=1-A[v][u]
        R2=[sum(1<<j for j in range(n) if A2[i][j]) for i in range(n)]
        B2=[sum(1<<j for j in range(n) if i!=j and not A2[i][j]) for i in range(n)]
        # K5 przez v w nowym grafie <=> K4 w (nowym) sasiedztwie v; szybki test: trojkat+1 -> uzyj tri na parach
        bad=False
        for N2 in (R2,B2):
            nb=N2[v]; m=nb
            while m and not bad:
                u=m.bit_length()-1; m&=~(1<<u)
                if tri(nb&N2[u]&((1<<u)-1),N2): bad=True
        seidel_ok+=not bad
print("bezpieczne przelaczenia 1 krawedzi na graf (rozklad):",dict(sorted(safe_tot.items())))
print("dokad prowadza:",dict(targets))
print("roznych par klas polaczonych 1 ruchem:",len(edges_move))
print("przelaczenia Seidela {v} zachowujace (5,5):",seidel_ok,"z",len(L)*n)

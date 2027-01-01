"""Granica dla każdej macierzy rozszerzeń D_H. Tylko biblioteka standardowa."""
from math import comb
from functools import cache
from buildmax import mx

# R(5,5) nie jest używane jako dane. 50 to bezpieczna granica z 25+25.
R = [[0]*6, [0,1,1,1,1,1], [0,1,2,3,4,5],
     [0,1,3,6,9,14], [0,1,4,9,18,25], [0,1,5,14,25,50]]
# Dokładne maksima dla małych grafów (3,4) i (3,5) obliczamy od zera.
small = {b:mx(b) for b in (3,4)}

@cache
def bound(a,b,n,k):
    """Ile k-zbiorów typu (a,b) może mieć graf (a+1,b+1) na n wierzchołkach?"""
    if k<0 or k>n or k>=R[a][b] or n>=R[a+1][b+1]:
        return 0
    if k<min(a,b):
        return comb(n,k)
    if a>b:
        return bound(b,a,n,k)
    if a==2 and b in small:
        return small[b][n][k]
    cap=comb(n,k)
    if a==b==3:
        if k==3:
            cap=min(cap,n*((n-1)**2//4)//2)
        elif k==4:
            mono=comb(n,3)-bound(3,3,n,3)
            cap=min(cap,comb(n,4)-max(0,n-6)*mono)
        elif k==5:
            d,e=divmod(n,5)
            cap=min(cap,d**(5-e)*(d+1)**e)
    for j in range(1,k):
        cap=min(cap,bound(a,b,n,j)*comb(n-j,k-j)//comb(k,j))
    # Wierzchołek wewnątrz zbioru. Czerwone i niebieskie sąsiedztwo.
    best=0
    for d in range(max(0,n-R[a+1][b]),min(n,R[a][b+1])):
        ways=sum(bound(a-1,b,d,x)*bound(a,b-1,n-1-d,k-1-x)
                 for x in range(k))
        best=max(best,ways)
    return min(cap,n*best//k)

# Druga implementacja. W miejsce rekurencji po k liczy tablice od dołu,
# wykorzystując splot całych profili obu sąsiedztw.
def bottom_up():
    profiles={}
    for a,b in [(2,3),(2,4)]:
        for n,row in enumerate(small[b]):
            profiles[a,b,n]=profiles[b,a,n]=row
    for a,b in [(3,3),(3,4),(4,4)]:
        for n in range(min(43,R[a+1][b+1])):
            out=[comb(n,k) for k in range(R[a][b])]
            peak=[0]*len(out)
            if a==b==3:
                triples=(n*((n-1)//2)*(n//2))//2
                out[3]=min(out[3],triples)
                out[4]=min(out[4],comb(n,4)-max(0,n-6)*(comb(n,3)-out[3]))
                fives=1
                for j in range(5): fives*=(n+j)//5
                out[5]=min(out[5],fives)
            for red in range(n):
                blue=n-1-red
                left=profiles.get((a-1,b,red))
                right=profiles.get((a,b-1,blue))
                if left is None or right is None: continue
                subtotal=[0]*len(out)
                for i,u in enumerate(left):
                    for j,v in enumerate(right):
                        if i+j+1<len(out): subtotal[i+j+1]+=u*v
                peak=list(map(max,peak,subtotal))
            for k in range(1,len(out)):
                out[k]=min(out[k],n*peak[k]//k)
                if k<=n:
                    for j in range(1,k):
                        out[k]=min(out[k],out[j]*comb(n,k)//comb(n,j))
            profiles[a,b,n]=profiles[b,a,n]=out
            assert out==[bound(a,b,n,k) for k in range(len(out))], (a,b,n,out)
    return profiles[4,4,42]

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Uruchom bez -O")
    print("Maksima dla małych grafów:",small)
    by_size=bottom_up()
    print("Dwie implementacje dały zgodne profile dla wszystkich poziomów.")
    for k,num in enumerate(by_size):print(k,num)
    print("Granica wymiaru jądra:",sum(by_size))
    print("Dolna granica rzędu:",2**42-sum(by_size))
    print("Udział rzędu co najmniej %.9f%%" % (100*(1-sum(by_size)/2**42)))

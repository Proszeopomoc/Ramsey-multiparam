"""Claude, 1.01.2027 (pomysl M. Machury: najpierw liczby, potem garstka). Graf (4,5,m) bez czerwonej krawedzi o 4 wspolnych czerwonych sasiadach.
Tozsamosc: suma po wierzcholkach (e_cz(A)+e_nb(B)-g)=0, wiec istnieje wierzcholek z nadwyzka >=0. A=(3,5,d) o stopniach <=3, B=(4,4,m-1-d). Listy malych pol sa pelne.
Kazda pozostala pare (A,B) sprawdza SAT."""
import sys,glob,gzip,time
from itertools import combinations as C
from multiprocessing import Pool
D='../../../data/mckay/'
def czyt(l):
    n=ord(l[0])-63;a=[0]*n;k=0
    for j in range(1,n):
        for i in range(j):
            if (ord(l[1+k//6])-63)>>(5-k%6)&1:a[i]|=1<<j;a[j]|=1<<i
            k+=1
    return a
def pop(x):return bin(x).count('1')
def ile(l):return sum(pop(ord(c)-63) for c in l[1:])
def plik(p):
    for q in (D+p+'.g6',D+p+'.g6.gz'):
        if glob.glob(q):
            for l in (gzip.open(q,'rt') if q.endswith('gz') else open(q)):
                if l.strip():yield l.strip()
            return
    raise FileNotFoundError(p)
def listaA(d):
    o=[]
    for l in plik(f'r35_{d}'):
        a=czyt(l);n=len(a)
        if any(a[i]>>j&1 and a[i]&a[j] for i in range(n) for j in range(i)): a=[((1<<n)-1)&~x&~(1<<i) for i,x in enumerate(a)]
        if max(map(pop,a))<=3:o.append(a)
    return o
def sklej(z):
    from pysat.solvers import Cadical153
    A,lB=z;B=czyt(lB) ;p,q=len(A),len(B);x=lambda i,j:1+i*q+j;t0=time.time()
    r=lambda M,S:all(M[i]>>j&1 for i,j in C(S,2)); b=lambda M,S:not any(M[i]>>j&1 for i,j in C(S,2))
    with Cadical153() as s:
        s.add_clause([p*q+1])
        for i in range(1,4):
            for S in C(range(p),i):
                for T in C(range(q),4-i):
                    if r(A,S) and r(B,T):s.add_clause([-x(u,v) for u in S for v in T])
        for i in range(1,5):
            for S in C(range(p),i):
                if b(A,S):
                    for T in C(range(q),5-i):
                        if b(B,T):s.add_clause([x(u,v) for u in S for v in T])
        # brak czerwonej krawedzi (i,j) o 4 wspolnych sasiadach: w A, w B (korzen jest wspolny dla par z A)
        for i,j in C(range(p),2):
            if A[i]>>j&1:
                for T in C(range(q),3): s.add_clause([-x(u,v) for u in (i,j) for v in T]) # korzen + 3 z B (w A brak trojkatow)
        for i,j in C(range(q),2):
            if B[i]>>j&1:
                w=[c for c in range(q) if B[i]>>c&1 and B[j]>>c&1]
                for S in C(range(p),4-len(w)) if len(w)<=4 else []: s.add_clause([-x(u,v) for u in S for v in (i,j)])
        # krawedz miedzy A i B: wspolni z A (sasiad i w A oraz sasiad j) i z B
        for i in range(p):
            NA=[c for c in range(p) if A[i]>>c&1]
            for j in range(q):
                NB=[c for c in range(q) if B[j]>>c&1]
                for h in range(0,min(4,len(NA))+1):
                    for S in C(NA,h):
                        for T in C(NB,4-h): s.add_clause([-x(i,j)]+[-x(u,j) for u in S]+[-x(i,v) for v in T])
        return s.solve(),time.time()-t0,A,lB
if __name__=='__main__':
    m=int(sys.argv[1]); tylko=len(sys.argv)>2; Z=[]
    for d in range(max(0,m-18),12):
        LA=listaA(d); n=m-1-d; g=(m-1)*(m-2)/2-1.5*d*n; mA=max(sum(map(pop,a))//2 for a in LA); H={}
        for l in plik(f'r44_{n}'):
            e=ile(l)
            for eb,dop in ((e,1),(n*(n-1)//2-e,0)): # oba zabarwienia grafu z pliku (lista zamknieta na dopelnienie lub nie - bierzemy oba)
                if mA+eb>=g: H.setdefault(eb,set()).add((l,dop))
        ile_p=0
        for a in LA:
            ea=sum(map(pop,a))//2
            for eb,S in H.items():
                if ea+eb>=g:
                    ile_p+=len(S)
                    if not tylko:
                        for l,dop in S: Z.append((a,l,dop))
        print(f'm={m} d={d}: A {len(LA)}, B {sum(map(len,H.values()))}, par {ile_p} (z {len(LA)}*wszystkie)',flush=True)
    if tylko: sys.exit()
    def g6(a):
        n=len(a);b=[a[i]>>j&1 for j in range(1,n) for i in range(j)];b+=[0]*(-len(b)%6)
        return chr(n+63)+''.join(chr(63+int(''.join(map(str,b[i:i+6])),2)) for i in range(0,len(b),6))
    def cz(l,dop): # e_nb(B)=e gdy krawedzie pliku sa niebieskie -> czerwone = dopelnienie
        a=czyt(l);n=len(a); return g6([((1<<n)-1)&~x&~(1<<i) for i,x in enumerate(a)]) if dop else l
    W=sorted({(tuple(a),cz(l,dop)) for a,l,dop in Z}); t0=time.time(); sat=[];mx=0;suma=0
    with Pool() as P:
        for k,(r,t,A,lB) in enumerate(P.imap_unordered(sklej,W)):
            mx=max(mx,t);suma+=t
            if r is not False:sat.append((A,lB))
            if k%500==499:print('  ',k+1,'z',len(W),'skleja sie',len(sat),f'{time.time()-t0:.0f}s',flush=True)
    print(f'm={m}: par {len(W)}, skleja sie {len(sat)}, najdluzsza {mx:.1f}s, razem {suma:.0f}s CPU -> {"PELNY TROJKAT WYMUSZONY" if not sat else "NIE WYMUSZONY: istnieje graf bez takiej krawedzi"}')

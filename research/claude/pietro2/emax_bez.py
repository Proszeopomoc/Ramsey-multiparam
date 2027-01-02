"""Claude, 2.01.2027. F(m) = najwieksza liczba czerwonych krawedzi w grafie (4,5,m) BEZ pelnej krawedzi (bez ksiazki B4).
Dobre K43 bez pelnego trojkata: kazdy wierzcholek ma stopien 20,21,22, a suma po v z (e_cz(A)+e_nb(B)-g) = 0, g=199.5 dla stopnia 21, 201 dla 20 i 22.
Jesli F(21)<=99, F(20)<=100, F(22)<=100, to kazdy skladnik jest ujemny: sprzecznosc, wiec kazde dobre K43 MA pelny trojkat.
python3 emax_bez.py m emin czesc czesci : czy istnieje taki graf z >= emin krawedziami? Najwiekszy stopien d >= sufit(2*emin/m), d<=11."""
import sys,time,multiprocessing as M
from prog22 import *
from math import ceil
def zad(m,emin): return [(m,emin,d,n) for d in range(ceil(2*emin/m),12) for n in range(len(listaA(d)))]
def r(z):
    m,emin,d,n=z;A=listaA(d)[n];K,k=buduj(m,d,A)
    lit=[];st=d+sum(map(pop,A))//2
    v={p:i+1 for i,p in enumerate(C(range(m),2))}
    lit=[v[p] for p in v if p[0]!=0 and p[1]>d]
    c=CardEnc.atleast(lit,emin-st,top_id=k,encoding=EncType.totalizer)
    s=Cadical153(bootstrap_with=K+c.clauses);t=time.time();x=s.solve();mod=None
    if x: g=s.get_model();mod=[(j<=d if i==0 else A[i-1]>>(j-1)&1 if j<=d else g[q]>0)*1 for q,(i,j) in enumerate(C(range(m),2))]
    return z,x,time.time()-t,mod
def sprawdz(m,b):
    R={p:x for p,x in zip(C(range(m),2),b)};assert not any(all(R[p] for p in C(S,2)) for S in C(range(m),4));assert any(1 for _ in b)
    assert not any(not any(R[p] for p in C(S,2)) for S in C(range(m),5))
    w=max(sum(R[tuple(sorted((i,x)))]&R[tuple(sorted((j,x)))] for x in range(m) if x not in(i,j)) for i,j in R if R[i,j]);return sum(b),w
if __name__=='__main__':
    m,e,c,il=map(int,sys.argv[1:5]);T=zad(m,e)[c::il];zl=0;t0=time.time()
    with M.Pool() as P:
        for z,x,t,mod in P.imap_unordered(r,T,chunksize=1):
            zl+=not x;print(f'm={m} e>={e} d={z[2]} A={z[3]}:','ISTNIEJE '+str(sprawdz(m,mod))+' '+''.join(map(str,mod)) if x else 'NIE',f'{t:.0f}s',flush=True)
    print(f'KONIEC m={m} e>={e} czesc {c}/{il}: {zl} z {len(T)} NIE, {time.time()-t0:.0f}s')

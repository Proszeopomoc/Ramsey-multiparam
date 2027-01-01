"""python3 caly22.py m czesc czesci : wszystkie (d, graf A) dla danego m; stopnie d z tozsamosci zliczajacej (zapas>=0), jeden proces na rdzen."""
import sys,time,multiprocessing as M
from prog22 import *
ST={22:(11,10,9,8),23:(11,10,9),24:(11,10)}
def r(z):
    m,d,n=z;K,k=buduj(m,d,listaA(d)[n]);s=Cadical153(bootstrap_with=K);t=time.time();x=s.solve();mod=None
    if x: # krawedzie ustalone (wierzcholek 0 i czesc A) nie wystepuja w klauzulach: trzeba je wstawic
        A=listaA(d)[n];g=s.get_model();mod=[(j<=d if i==0 else A[i-1]>>(j-1)&1 if j<=d else g[k]>0)*1 for k,(i,j) in enumerate(C(range(m),2))]
    return m,d,n,x,time.time()-t,mod
if __name__=='__main__':
    m,c,ile=map(int,sys.argv[1:4]);T=[(m,d,n) for d in ST[m] for n in range(len(listaA(d)))][c::ile];zl=0;t0=time.time()
    with M.Pool() as P:
        for q in P.imap_unordered(r,T,chunksize=1):
            zl+=not q[3];print(f'm={q[0]} d={q[1]} A={q[2]}:','ISTNIEJE '+str(q[5]) if q[3] else 'NIE',f'{q[4]:.0f}s',flush=True)
    print(f'KONIEC m={m} czesc {c}/{ile}: {zl} z {len(T)} NIE, {time.time()-t0:.0f}s')

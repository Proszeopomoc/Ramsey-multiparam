#!/usr/bin/env python3
"""Claude, 1.01.2027: (4,4,16): wzorce k=5,6 z pelnym czasem; potem ktore grafy (3,5,d) zawieraja blokujacy."""
import io,contextlib,time,multiprocessing as mp,signal
with contextlib.redirect_stdout(io.StringIO()): from wzorce2 import *
BB=czyt('r44_16.g6')
def jeden(x):
    b,k,i,lim=x; signal.alarm(lim)
    try: return b,k,i,unsat(A35(k)[i],BB[b])
    except BaseException: return b,k,i,None
def praca(x):
    import subprocess,sys
    b,k,i,lim=x
    try: r=subprocess.run([sys.executable,'-c',f"import io,contextlib\nwith contextlib.redirect_stdout(io.StringIO()):\n  from wzorce3 import *\nprint(unsat(A35({k})[{i}],BB[{b}]))"],capture_output=True,text=True,timeout=lim).stdout.strip()
    except subprocess.TimeoutExpired: r='limit'
    return b,k,i,r
if __name__=='__main__':
    t=time.time(); Z=[(b,k,i,70) for k in (5,6) for b in (0,1) for i in range(len(A35(k)))]; w={}
    with mp.Pool(2) as p:
        for b,k,i,r in p.imap_unordered(praca,Z): w[b,k,i]=r
    for b in (0,1):
        for k in (5,6):
            TT=A35(k); bl=[i for i in range(len(TT)) if w[b,k,i]=='True']; li=[i for i in range(len(TT)) if w[b,k,i]=='limit']; c={cert(*TT[i]) for i in bl}
            print(f'B (4,4,16) nr {b}, k={k}: blokuje {len(bl)}:',[[e for e in combinations(range(k),2) if TT[i][1][e[0]][e[1]]] for i in bl][:12],'limit',len(li),'| (3,5,d) z blokujacym:',{d:f'{sum(zawiera(A,c,k) for A in A35(d))}/{len(A35(d))}' for d in (8,9,10)},f'{time.time()-t:.0f}s',flush=True)

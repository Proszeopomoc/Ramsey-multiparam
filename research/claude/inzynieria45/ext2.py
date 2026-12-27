import sys, itertools, time
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
s_,t_,n=map(int,sys.argv[1:4])
V={e:i+1 for i,e in enumerate(itertools.combinations(range(n),2))}; c=len(V); lits=list(V.values())
cl=[[-V[p] for p in itertools.combinations(q,2)] for q in itertools.combinations(range(n),s_)]
cl+=[[V[p] for p in itertools.combinations(q,2)] for q in itertools.combinations(range(n),t_)]
def sat(k,atmost):
    enc=(CardEnc.atmost if atmost else CardEnc.atleast)(lits=lits,bound=k,top_id=c,encoding=EncType.seqcounter)
    S=Solver(name='cadical195',bootstrap_with=cl+enc.clauses); r=S.solve(); m=S.get_model() if r else None; S.delete()
    return None if not r else sum(1 for v in lits if m[v-1]>0)
t0=time.time(); k=sat(len(lits),True)
if k is None: print('brak');sys.exit()
lo=k
while True:
    r=sat(lo-1,True)
    if r is None: break
    lo=r
hi=k
while True:
    r=sat(hi+1,False)
    if r is None: break
    hi=r
print(f'({s_},{t_},{n}) e={lo} E={hi} ({time.time()-t0:.0f}s)',flush=True)

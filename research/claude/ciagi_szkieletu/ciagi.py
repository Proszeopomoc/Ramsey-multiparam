"""Claude, 2.01.2027 (pomysl M. Machury: zakazane uklady 0/1). Szkielet wymuszony: (4,5): pelna krawedz + 4 wspolnych (6 wierzcholkow); (5,5): pelny trojkat + 4 wspolnych (7).
Kazdy inny wierzcholek = ciag 0/1 polaczen ze szkieletem. Zakazy: X czerwona klika, Y niebieska klika w szkielecie -> wierzcholkow czerwonych do X i niebieskich do Y jest < R(s-|X|,t-|Y|).
Ktore ciagi sa zakazane, ile razy kazdy moze wystapic, ile wierzcholkow razem najwiecej (program calkowity)?"""
from itertools import product,combinations as C
from collections import Counter
from ortools.sat.python import cp_model
R={(3,3):6,(3,4):9,(3,5):14,(4,4):18,(4,5):25}
def r(a,b,x55=10**6):
    a,b=min(a,b),max(a,b); return 0 if a<=0 else 1 if a==1 else b if a==2 else R.get((a,b),x55)
def zrob(s,t,k): # k wierzcholkow rdzenia (czerwona klika), 4 wspolnych, parami niebieskich
    m=k+t-1;red=lambda i,j:min(i,j)<k;V=range(m)
    cz=[X for i in range(0,s) for X in C(V,i) if all(red(a,b) for a,b in C(X,2))]; nb=[Y for i in range(0,t) for Y in C(V,i) if all(not red(a,b) for a,b in C(Y,2))]
    lim={(X,Y):r(s-len(X),t-len(Y))-1 for X in cz for Y in nb if not set(X)&set(Y) and X+Y}
    cap={p:min(v for (X,Y),v in lim.items() if all(p[x] for x in X) and not any(p[y] for y in Y)) for p in product((0,1),repeat=m)}
    cap={p:max(v,0) for p,v in cap.items()}
    # szkielet sam zajmuje miejsca w limitach
    sk=[tuple(1 if red(i,j) else 0 for j in V) for i in V]
    mod=cp_model.CpModel();x={p:mod.NewIntVar(0,c,str(p)) for p,c in cap.items() if c>0}
    for (X,Y),v in lim.items():
        juz=sum(1 for i in V if i not in X+Y and all(red(i,a) for a in X) and all(not red(i,b) for b in Y))
        mod.Add(sum(x[p] for p in x if all(p[a] for a in X) and not any(p[b] for b in Y))+juz<=v)
    return m,cap,lim,mod,x
if __name__=='__main__':
    for s,t,k,prawda in ((3,4,1,8),(4,4,2,17),(4,5,2,24),(5,5,3,42)):
        if s-k!=2: continue
        m,cap,lim,mod,x=zrob(s,t,k)
        mod.Maximize(sum(x.values()));S=cp_model.CpSolver();S.parameters.max_time_in_seconds=60;st=S.Solve(mod)
        print(f'({s},{t}) szkielet {m}: ciagow {2**m}, zakazanych {sum(c==0 for c in cap.values())}, dozwolonych {len(x)}; ile razy najwyzej: {sorted(Counter(cap.values()).items())}; najwiecej wierzcholkow razem {m+int(S.ObjectiveValue())} ({S.StatusName(st)}), prawda {prawda}')

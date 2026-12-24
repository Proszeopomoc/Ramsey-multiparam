# Grafy z reguły wielomianowej nad F_43: kolor krawędzi {i,j} zależy tylko od g(i,j) mod 43.
# Dla każdej g: SAT na 43 zmiennych (kolor każdej wartości), zakaz czerwonej i niebieskiej K5.
import itertools, numpy as np, time
from pysat.solvers import Glucose4
p=43
pairs=list(itertools.combinations(range(p),2)); pid={e:k for k,e in enumerate(pairs)}
I=np.array([a for a,b in pairs]); J=np.array([b for a,b in pairs])
Qe=np.array([[pid[e] for e in itertools.combinations(q,2)] for q in itertools.combinations(range(p),5)],dtype=np.int32)
def test(g,budget=200000):
    val=(g(I,J)%p).astype(np.int64)[Qe]
    M=np.zeros(len(Qe),dtype=np.int64)
    for k in range(10): M|=np.int64(1)<<val[:,k]
    U=np.unique(M)
    s=Glucose4()
    for m in U.tolist():
        c=[v+1 for v in range(p) if m>>v&1]
        s.add_clause([-x for x in c]); s.add_clause(c)
    s.conf_budget(budget); r=s.solve_limited()
    model=s.get_model() if r else None
    s.delete(); return r,len(U),model
rules={'cyrkulant (i-j)^2':lambda i,j:(i-j)**2,'suma i+j':lambda i,j:i+j,'iloczyn i*j':lambda i,j:i*j,
 'i^2+j^2':lambda i,j:i*i+j*j,'i^3+j^3':lambda i,j:i**3+j**3,'(i+j)(i-j)^2':lambda i,j:(i+j)*(i-j)**2,'ij(i+j)':lambda i,j:i*j*(i+j)}
for c in range(1,p): rules[f'i^2+j^2+{c}ij']=(lambda c: lambda i,j:i*i+j*j+c*i*j)(c)
for c in range(1,p): rules[f'(i-j)^2+{c}(i+j)']=(lambda c: lambda i,j:(i-j)**2+c*(i+j))(c)
stat={'SAT':0,'UNSAT':0,'?':0}
for k,(name,g) in enumerate(rules.items()):
    t=time.time(); r,m,model=test(g)
    w='SAT' if r else ('UNSAT' if r is False else '?'); stat[w]+=1
    if k<7 or w!='UNSAT': print(f'{name}: {w} (klauzul {2*m}, {time.time()-t:.1f}s)',flush=True)
    if r: print('  model:',model,flush=True)
print('reguł:',len(rules),stat)

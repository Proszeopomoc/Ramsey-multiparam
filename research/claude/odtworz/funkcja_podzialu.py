# Funkcja podziału Ramseya dla trójkątów: N_m = liczba kolorowań K_n z m jednokolorowymi trójkątami; zera wielomianu.
import numpy as np, itertools
for n in range(3,8):
    E=list(itertools.combinations(range(n),2)); idx={e:i for i,e in enumerate(E)}; m=len(E)
    T=[[idx[p] for p in itertools.combinations(t,2)] for t in itertools.combinations(range(n),3)]
    X=np.arange(1<<m,dtype=np.uint32); cnt=np.zeros(1<<m,dtype=np.int16)
    for a,b,c in T:
        s=((X>>a)&1)+((X>>b)&1)+((X>>c)&1); cnt+=(s==0)|(s==3)
    N=np.bincount(cnt); r=np.roots(N[::-1]); nz=[x for x in r if abs(x)>1e-9]
    print(f'n={n}: N_0={N[0]}, minimum złych trójkątów={int(np.nonzero(N)[0][0])}, zer w 0: {len(r)-len(nz)}, najbliższe zero ≠ 0: {min(abs(x) for x in nz):.4f}')

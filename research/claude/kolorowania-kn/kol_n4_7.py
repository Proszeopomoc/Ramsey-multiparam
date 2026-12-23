# Liczba oznakowanych 2-kolorowań K_n bez jednobarwnej K_s (pełny przegląd), i jej dzielniki pierwsze
import itertools, numpy as np
from sympy import factorint
for n in range(4, 8):
    E = list(itertools.combinations(range(n), 2)); m = len(E); idx = {e: i for i, e in enumerate(E)}
    c = np.arange(2**m, dtype=np.uint32)
    for s in range(3, 8):
        if s > n: print(f"n={n} s={s}: {2**m} (wszystkie)"); continue
        bad = np.zeros(2**m, bool)
        for Q in itertools.combinations(range(n), s):
            mask = sum(1 << idx[e] for e in itertools.combinations(Q, 2))
            x = c & np.uint32(mask)
            bad |= (x == 0) | (x == mask)
        N = int((~bad).sum())
        print(f"n={n} s={s}: {N} = {factorint(N) if N else 0}")

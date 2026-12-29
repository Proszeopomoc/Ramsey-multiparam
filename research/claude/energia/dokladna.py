# Claude, 29.12.2026: dokładna energia dołożonego wierzchołka (MaxSAT). Dla dobrego (s,t)-kolorowania G na n wierzchołkach
# dokładamy wierzchołek z; zmienna x_v = 1, gdy zv czerwona. Złe kliki przez z: czerwona K_{s-1} w G na zbiorze {x=1}
# lub niebieska K_{t-1} na {x=0}. Każda taka klika Q daje klauzulę miękką (wagi 1); minimum liczby naruszonych = energia.
# RC2 (PySAT) daje minimum; sprawdzenie niezależne: dla E_min−1 drugi solver (Glucose 4) z kodowaniem kardynalności
# musi dać UNSAT, a model RC2 jest przeliczany bezpośrednio.
import sys, gzip, itertools, numpy as np
from pysat.formula import WCNF, CNF
from pysat.examples.rc2 import RC2
from pysat.card import CardEnc, EncType
from pysat.solvers import Glucose4
def g6(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    A = np.zeros((n, n), dtype=np.int8); k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i, j] = A[j, i] = 1
            k += 1
    return A
def kliki(M, k):
    n = len(M); out = []
    def rek(Q, cand):
        if len(Q) == k: out.append(tuple(Q)); return
        for i, v in enumerate(cand): rek(Q + [v], [u for u in cand[i + 1:] if M[v, u]])
    rek([], list(range(n))); return out
def energia(A, s, t):
    n = len(A); B = 1 - A - np.eye(n, dtype=np.int8)
    KR = kliki(A, s - 1) if s - 1 >= 1 else []; KB = kliki(B, t - 1)
    soft = [[-(v + 1) for v in Q] for Q in KR] + [[v + 1 for v in Q] for Q in KB]
    w = WCNF()
    for c in soft: w.append(c, weight=1)
    with RC2(w) as r:
        m = r.compute(); opt = r.cost
    x = {abs(l): l > 0 for l in m}
    liczone = sum(all(x[v + 1] for v in Q) for Q in KR) + sum(all(not x[v + 1] for v in Q) for Q in KB)
    assert liczone == opt, (liczone, opt)
    if opt > 0:   # sprawdzenie dolnej granicy innym solverem: ≤ opt−1 naruszonych jest niemożliwe
        top = n; rel = list(range(top + 1, top + 1 + len(soft))); cnf = CNF()
        for c, r_ in zip(soft, rel): cnf.append(c + [r_])
        enc = CardEnc.atmost(lits=rel, bound=opt - 1, top_id=top + len(soft), encoding=EncType.seqcounter)
        cnf.extend(enc.clauses)
        with Glucose4(bootstrap_with=cnf.clauses) as g: assert not g.solve(), "sprzeczność solverów"
    return opt, len(KR), len(KB)
f, s, t, ile = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
L = [l.strip() for l in (gzip.open if f.endswith('.gz') else open)(f, 'rt') if l.strip()][:ile]
H = {}; tot = 0
for i, l in enumerate(L):
    e, kr, kb = energia(g6(l), s, t); H[e] = H.get(e, 0) + 1; tot += 1
    if i < 3: print(f"  graf {i}: kliki czerwone K{s-1} {kr}, niebieskie K{t-1} {kb}, energia {e}", flush=True)
print(f"({s},{t}) {f}: grafów {tot}; DOKŁADNA energia dołożonego wierzchołka (min, rozkład energia:grafów): min {min(H)}, " +
      " ".join(f"{k}:{v}" for k, v in sorted(H.items())) + "  [RC2 + sprawdzenie Glucose4]", flush=True)

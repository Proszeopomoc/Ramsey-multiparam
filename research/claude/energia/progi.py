# Claude, 29.12.2026: czy do dobrego (s,t)-kolorowania G da się dołożyć wierzchołek z co najwyżej k złymi klikami?
# Zmienne x_v (zv czerwona); każda czerwona K_{s-1} i niebieska K_{t-1} w G daje klauzulę z literałem rozluźnienia r_Q;
# Σ r_Q ≤ k (licznik sekwencyjny). k = 0: zwykłe rozszerzenie (dla (5,5,42) wiadomo: niemożliwe, Ext656 w Lean).
# Dla każdego grafu: najmniejsze k ≤ KMAX, przy którym SAT (CaDiCaL), albo „> KMAX”. Model SAT przeliczany bezpośrednio.
import sys, gzip, numpy as np
from pysat.formula import CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
exec(open('research/claude/energia/dokladna.py').read().split('def energia')[0].split('from pysat.formula import WCNF')[0])
def kliki(M, k):
    n = len(M); out = []
    def rek(Q, cand):
        if len(Q) == k: out.append(tuple(Q)); return
        for i, v in enumerate(cand): rek(Q + [v], [u for u in cand[i + 1:] if M[v, u]])
    rek([], list(range(n))); return out
def g6(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    A = np.zeros((n, n), dtype=np.int8); k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i, j] = A[j, i] = 1
            k += 1
    return A
def min_k(A, s, t, KMAX):
    n = len(A); B = 1 - A - np.eye(n, dtype=np.int8)
    KR = kliki(A, s - 1); KB = kliki(B, t - 1)
    soft = [[-(v + 1) for v in Q] for Q in KR] + [[v + 1 for v in Q] for Q in KB]
    rel = list(range(n + 1, n + 1 + len(soft)))
    for k in range(0, KMAX + 1):
        cnf = [c + [r] for c, r in zip(soft, rel)]
        if k == 0: cnf += [[-r] for r in rel]
        else: cnf += CardEnc.atmost(lits=rel, bound=k, top_id=n + len(soft), encoding=EncType.seqcounter).clauses
        with Cadical153(bootstrap_with=cnf) as S:
            if S.solve():
                m = set(l for l in S.get_model() if l > 0)
                bad = sum(all((v + 1) in m for v in Q) for Q in KR) + sum(all((v + 1) not in m for v in Q) for Q in KB)
                assert bad <= k
                return bad
    return None
f, s, t, ile, KMAX = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
L = [l.strip() for l in (gzip.open if f.endswith('.gz') else open)(f, 'rt') if l.strip()][:ile]
H = {}
for l in L:
    e = min_k(g6(l), s, t, KMAX); key = e if e is not None else f'>{KMAX}'; H[key] = H.get(key, 0) + 1
print(f"({s},{t}) {f}: grafów {len(L)}; dokładnie: " + " ".join(f"energia {k}: {v}" for k, v in sorted(H.items(), key=lambda x: str(x[0]))) +
      f"  (k ≤ {KMAX} sprawdzane ściśle, CaDiCaL)", flush=True)

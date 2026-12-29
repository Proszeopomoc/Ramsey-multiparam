# Claude, 29.12.2026: „przełącznik wciśnięty do połowy” (pomysł M. Machury). Do dobrego (s,t)-kolorowania G na n wierzchołkach
# dokładamy wierzchołek, ale łączymy go tylko z k z n wierzchołków (pozostałe krawędzie nie istnieją). Największe k, przy którym
# da się pokolorować krawędzie nowego wierzchołka bez czerwonej K_s i niebieskiej K_t. Brak b = n − k_max (b = 0: G się rozszerza).
# SAT: x_v (zv czerwona), y_v (zv istnieje). Czerwona K_{s−1} Q w G: ¬(∧ y_v ∧ x_v); niebieska K_{t−1}: ¬(∧ y_v ∧ ¬x_v);
# Σ ¬y_v ≤ b, b = 0, 1, 2, ... (licznik sekwencyjny), CaDiCaL. Wynik dokładny.
import sys, gzip, collections, numpy as np
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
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
def brak(A, s, t, BMAX):
    n = len(A); B = 1 - A - np.eye(n, dtype=np.int8)
    x = lambda v: v + 1; y = lambda v: n + v + 1
    cl = [[-y(v) for v in Q] + [-x(v) for v in Q] for Q in kliki(A, s - 1)]
    cl += [[-y(v) for v in Q] + [x(v) for v in Q] for Q in kliki(B, t - 1)]
    for b in range(BMAX + 1):
        enc = CardEnc.atmost(lits=[-y(v) for v in range(n)], bound=b, top_id=2 * n, encoding=EncType.seqcounter) if b < n else None
        with Cadical153(bootstrap_with=cl + (enc.clauses if enc else [])) as S:
            if S.solve(): return b
    return None
plik, s, t, lim = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
op = gzip.open if plik.endswith('.gz') else open
L = [l.strip() for l in op(plik, 'rt') if l.strip()][:lim]
H = collections.Counter(); n = None
for l in L:
    A = g6(l); n = len(A); H[brak(A, s, t, n)] += 1
print(f"({s},{t}) {plik} n={n}, {len(L)} grafów: rozkład braku b = n − k_max: " +
      ", ".join(f"b={b}: {c}" for b, c in sorted(H.items())) + f"; najlepszy k/n = {(n - min(H))}/{n}")

# Claude, 29.12.2026: „hipoteza 15” dla wszystkich rodzin z pełnymi katalogami (pomysł M. Machury).
# Rodzina (s,t), poziom n: czerwone sąsiedztwo (w krawędziach czerwonych) to graf bez K_{s−1} i bez niezależnego t-zbioru;
# niebieskie (w krawędziach niebieskich) bez K_{t−1} i bez niezależnego s-zbioru.
# Tożsamość: Σ_v [e_R(N_R(v)) + e_B(N_B(v)) + 1.5 d_v(n−1−d_v)] = 3C(n,3).
# hi(d) = E(s−1,t,d) + E(t−1,s,n−1−d) + 1.5 d(n−1−d); zapas(n) = max_d hi(d) − 3C(n,3)/n na wierzchołek (<0: tożsamość
# sama dowodzi R ≤ n). Z katalogu: brak δ(v) = E(d)+E(n−1−d) − e_R − e_B; raportujemy min i średnią.
# E(a,b,r) = maks. liczba krawędzi grafu bez K_a i bez niezależnego b-zbioru: dokładnie przez SAT (małe r) lub z tabeli.
import sys, gzip, itertools, json, numpy as np
from math import comb
from functools import lru_cache
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
RR = {(2, k): k for k in range(2, 12)}; RR.update({(3, 3): 6, (3, 4): 9, (3, 5): 14, (3, 6): 18, (3, 7): 23, (3, 8): 28, (3, 9): 36, (4, 4): 18, (4, 5): 25, (5, 5): 43})   # (5,5): 43 tylko jako zakres wydruku zapasu (hipotetycznie)
def R(a, b): return RR[(min(a, b), max(a, b))]
TAB = {}   # (4,5): dolne granice maksimum (jak w granice_pesymistyczne.txt), używane dla (5,5)
for l in open('research/claude/zapas/granice_pesymistyczne.txt'):
    if l.strip() and not l.startswith('#'): r, a, b = map(int, l.split()[:3]); TAB[(4, 5, r)] = b
@lru_cache(None)
def Emax(a, b, r):   # a = zakazana klika, b = zakazany zbiór niezależny (kolejność ma znaczenie!)
    if r <= 0: return 0
    if r >= R(a, b): return None
    if a == 2: return 0
    if b == 2: return comb(r, 2)
    if (a, b, r) in TAB: return TAB[(a, b, r)]
    E = list(itertools.combinations(range(r), 2)); x = {e: i + 1 for i, e in enumerate(E)}; cl = []
    for Q in itertools.combinations(range(r), a): cl.append([-x[e] for e in itertools.combinations(Q, 2)])
    for Q in itertools.combinations(range(r), b): cl.append([x[e] for e in itertools.combinations(Q, 2)])
    lo, hi = 0, len(E)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        enc = CardEnc.atleast(lits=list(range(1, len(E) + 1)), bound=mid, top_id=len(E), encoding=EncType.seqcounter)
        with Cadical153(bootstrap_with=cl + enc.clauses) as S: ok = S.solve()
        lo, hi = (mid, hi) if ok else (lo, mid - 1)
    print(f"   E({a},{b},{r}) = {lo}", flush=True); return lo
def zapas(s, t, n):
    best = None
    for d in range(n):
        a, b = Emax(s - 1, t, d), Emax(t - 1, s, n - 1 - d)
        if a is None or b is None: continue
        h = a + b + 1.5 * d * (n - 1 - d); best = h if best is None or h > best else best
    return None if best is None else best - 3 * comb(n, 3) / n
def g6(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    A = np.zeros((n, n), dtype=np.int8); k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i, j] = A[j, i] = 1
            k += 1
    return A
s, t, plik, lim = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
op = gzip.open if plik.endswith('.gz') else open
L = [l.strip() for l in op(plik, 'rt') if l.strip()][:lim]
mins, srd = [], []
for l in L:
    A = g6(l); n = len(A); B = 1 - A - np.eye(n, dtype=np.int8); ds = []
    for v in range(n):
        Rn = np.nonzero(A[v])[0]; Bn = np.nonzero(B[v])[0]; d = len(Rn)
        ds.append(Emax(s - 1, t, d) + Emax(t - 1, s, n - 1 - d) - int(A[np.ix_(Rn, Rn)].sum() // 2) - int(B[np.ix_(Bn, Bn)].sum() // 2))
    mins.append(min(ds)); srd.append(float(np.mean(ds)))
Rst = R(s, t); out = {'s': s, 't': t, 'n': n, 'R': Rst, 'grafow': len(L), 'min_delta': min(mins), 'max_min_delta': max(mins),
       'srednie_min': min(srd), 'srednie_max': max(srd), 'zapas': {m: zapas(s, t, m) for m in range(max(n - 3, 3), Rst + 4)}}
print("WYNIK " + json.dumps(out))

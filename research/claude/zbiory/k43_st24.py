#!/usr/bin/env python3
"""Claude, 1.01.2027: wykluczenie stopnia 24 w K43 — kodowanie SAT z USTALONYM czerwonym sąsiedztwem A.

K_N (N = 43), wierzchołek v stopnia |A| (24), A = czerwone sąsiedztwo v ustalone (graf (4,5,24) z kompletnego katalogu
McKaya, krawędź = czerwona), B = niebieskie sąsiedztwo v, |B| = N − 1 − |A| (18), wszystko w B jest zmienną:
  x[a][b] (a ∈ A, b ∈ B)  i  y[b][c] (b, c ∈ B).
Klauzule: brak jednobarwnej K5 w całym K_N (v + niebieska K4 w B; piątki w A ∪ B z co najmniej jednym wierzchołkiem B;
A ustalone, więc pomijamy piątki w samym A, a v nie tworzy czerwonej K5, bo A nie ma czerwonej K4).
Prawa dopisane jako ograniczenia liczności (konsekwencje braku K5, udowodnione w Lean):
  stopnie: każdy wierzchołek ma czerwony i niebieski stopień ≤ 24 (R(4,5) = 25)               (okno stopni)
  kolumny: każdy b ∈ B ma ≥ |A| − 17 czerwonych krawędzi do A (R(4,4) = 18)                     (kolumna_7 / pokrycie_wierzcholek)
Łamanie symetrii: wiersze x[·][b] kolejnych wierzchołków B uporządkowane leksykograficznie (wierzchołki B są wymienne).
UNSAT dla danego A ⇒ A nie jest czerwonym sąsiedztwem wierzchołka stopnia |A| w żadnym dobrym K_N.
Użycie: k43_st24.py A.g6 N  > f.cnf
"""
import sys, itertools
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from c1_sklej import g6, kliki

_, MA = g6(open(sys.argv[1]).read().split()[0])
N = int(sys.argv[2])
nA = len(MA); nB = N - 1 - nA
pool = IDPool()
X = [[pool.id(('x', a, b)) for b in range(nB)] for a in range(nA)]
Y = {}
for b, c in itertools.combinations(range(nB), 2):
    Y[(b, c)] = Y[(c, b)] = pool.id(('y', b, c))
cl = []
# v + niebieska K4 w B
for W in itertools.combinations(range(nB), 4):
    cl.append([Y[e] for e in itertools.combinations(W, 2)])
kr = kliki(nA, MA, 1, 3); kb = kliki(nA, MA, 0, 4)
kr[0] = [()]; kb[0] = [()]
for j in range(0, 5):
    for W in itertools.combinations(range(nB), 5 - j):
        wew = [Y[e] for e in itertools.combinations(W, 2)]
        if j <= 3:
            for U in kr[j]:   # czerwona K5: nie wszystkie czerwone
                cl.append([-X[a][b] for a in U for b in W] + [-l for l in wew])
        for U in kb[j]:       # niebieska K5: nie wszystkie niebieskie
            cl.append([X[a][b] for a in U for b in W] + wew)
def card_atmost(lits, k):
    cl.extend(CardEnc.atmost(lits, bound=k, vpool=pool, encoding=EncType.seqcounter).clauses)
def card_atleast(lits, k):
    if k > 0:
        cl.extend(CardEnc.atleast(lits, bound=k, vpool=pool, encoding=EncType.seqcounter).clauses)
M = N - 1 - 24   # minimalny czerwony stopień (niebieski ≤ 24)
for a in range(nA):
    wew = sum(MA[a])
    lits = [X[a][b] for b in range(nB)]
    card_atmost(lits, 24 - 1 - wew)          # czerwony ≤ 24 (v + wewnątrz A + do B)
    card_atleast(lits, M - 1 - wew)          # czerwony ≥ N − 25
for b in range(nB):
    lits = [X[a][b] for a in range(nA)] + [Y[(b, c)] for c in range(nB) if c != b]
    card_atmost(lits, 24)
    card_atleast(lits, M)                    # v jest niebieskie do b
    card_atleast([X[a][b] for a in range(nA)], nA - 17)
# łamanie symetrii: kolumna b ≥_lex kolumna b+1 (wektor x[·][b])
for b in range(nB - 1):
    eq_prev = None
    for a in range(nA):
        p, q = X[a][b], X[a][b + 1]
        # jeśli dotąd równe, to p ≥ q
        if eq_prev is None:
            cl.append([p, -q])
        else:
            cl.append([-eq_prev, p, -q])
        e = pool.id(('eq', b, a))
        # e ⇔ (eq_prev ∧ p = q)
        base = [] if eq_prev is None else [-eq_prev]
        cl.append(base + [-p, -q, e]); cl.append(base + [p, q, e])
        cl.append([-e, -p, q]); cl.append([-e, p, -q])
        if eq_prev is not None:
            cl.append([-e, eq_prev])
        eq_prev = e
nv = max(max(abs(l) for l in c) for c in cl)
print(f"p cnf {nv} {len(cl)}")
out = sys.stdout
for c in cl:
    out.write(' '.join(map(str, c)) + ' 0\n')

#!/usr/bin/env python3
"""Claude, 1.01.2027: sklejanie ustalonych A (4,5,24) i S (4,4,15) — wersja z prawami udowodnionymi w Lean dopisanymi
jako ograniczenia liczności (wszystkie są konsekwencjami braku jednobarwnej K5, więc nie zmieniają zbioru rozwiązań;
mają tylko pomóc solverowi):
  kolumna: każde i ∈ S ma ≥ |A| − 17 czerwonych krawędzi do A               (kolumna_7, R(4,4) = 18)
  niebieska para ij w S: ≤ 8 wierzchołków A niebieskich do obu              (para_16, R(3,4) = 9)
  czerwona para ij w S: ≤ 13 wierzchołków A czerwonych do obu               (R(3,5) = 14)
  suma: ≥ 126 czerwonych krawędzi A–S (tylko przy |A| = 24, |S| = 15)       (c1_126, udowodnione w Lean)
Wypisuje CNF na stdout.  Użycie: c1_sklej2.py A.g6 S.g6 [bez127]
"""
import sys
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from c1_sklej import g6, klauzule

_, MA = g6(open(sys.argv[1]).read().split()[0])
_, MS = g6(open(sys.argv[2]).read().split()[0])
nA, nS = len(MA), len(MS)
var = lambda a, i: a * nS + i + 1
cl = klauzule(MA, MS)
pool = IDPool(start_from=nA * nS + 1)
def dodaj(enc):
    cl.extend(enc.clauses)
for i in range(nS):
    dodaj(CardEnc.atleast([var(a, i) for a in range(nA)], bound=nA - 17, vpool=pool, encoding=EncType.seqcounter))
for i in range(nS):
    for j in range(i + 1, nS):
        if MS[i][j] == 0:
            # y_a = a niebieskie do i i do j  ⇐  (¬x_ai ∧ ¬x_aj) → y_a
            ys = []
            for a in range(nA):
                y = pool.id(('nb', a, i, j)); ys.append(y)
                cl.append([var(a, i), var(a, j), y])
            dodaj(CardEnc.atmost(ys, bound=8, vpool=pool, encoding=EncType.seqcounter))
        else:
            ys = []
            for a in range(nA):
                y = pool.id(('cz', a, i, j)); ys.append(y)
                cl.append([-var(a, i), -var(a, j), y])
            dodaj(CardEnc.atmost(ys, bound=13, vpool=pool, encoding=EncType.seqcounter))
if nA == 24 and nS == 15 and 'bez127' not in sys.argv:
    dodaj(CardEnc.atleast([var(a, i) for a in range(nA) for i in range(nS)], bound=126, vpool=pool, encoding=EncType.totalizer))
nv = max(max(abs(l) for l in c) for c in cl)
print(f"p cnf {nv} {len(cl)}")
for c in cl:
    print(' '.join(map(str, c)), 0)

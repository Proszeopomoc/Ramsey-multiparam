#!/usr/bin/env python3
"""Claude, 1.01.2027: C1 przy stopniu 24 jako sklejanie dwóch USTALONYCH grafów.

A = czerwone sąsiedztwo v: graf (4,5,24) z katalogu McKaya (krawędź = czerwona).
S = 15 niebieskich sąsiadów v bez czerwonej K4: graf (4,4,15) z katalogu (krawędź = czerwona).
Zmienne: x[a][i] = 1, gdy krawędź a–i (a ∈ A, i ∈ S) jest czerwona (360 zmiennych).
Klauzule: brak jednobarwnej K5 przecinającej A i S (v nic nie dodaje: v jest czerwone do A i niebieskie do S,
a S nie ma K4 żadnego koloru). Pozostałe 2 wierzchołki B pomijamy, więc to relaksacja:
UNSAT dla pary (A, S) ⇒ ta para nie występuje w żadnym dobrym K42 (dla żadnego uzupełnienia).

Użycie: c1_sklej.py r45_24.g6[.gz] r44_15.g6 iA_od iA_do [iS_od iS_do]
"""
import sys, gzip, itertools, time
from pysat.solvers import Cadical153

def g6(line):
    line = line.strip()
    n = ord(line[0]) - 63
    bits = []
    for ch in line[1:]:
        v = ord(ch) - 63
        bits.extend((v >> (5 - k)) & 1 for k in range(6))
    M = [[0] * n for _ in range(n)]
    t = 0
    for j in range(1, n):
        for i in range(j):
            if bits[t]:
                M[i][j] = M[j][i] = 1
            t += 1
    return n, M

def kliki(n, M, kolor, maks):
    """kliki koloru (1 = czerwony / krawędź, 0 = niebieski) rozmiarów 1..maks"""
    wyn = {1: [(i,) for i in range(n)]}
    for k in range(2, maks + 1):
        wyn[k] = []
        for c in wyn[k - 1]:
            for j in range(c[-1] + 1, n):
                if all(M[x][j] == kolor for x in c):
                    wyn[k].append(c + (j,))
    return wyn

def czytaj(sciezka):
    op = gzip.open if sciezka.endswith('.gz') else open
    with op(sciezka, 'rt') as f:
        return [l for l in f if l.strip()]

def klauzule(MA, MS):
    nA, nS = len(MA), len(MS)
    var = lambda a, i: a * nS + i + 1
    kAr = kliki(nA, MA, 1, 3); kAb = kliki(nA, MA, 0, 4)
    kSr = kliki(nS, MS, 1, 3); kSb = kliki(nS, MS, 0, 3)
    cl = []
    # czerwone K5: j wierzchołków z A (czerwona klika), 5−j z S (czerwona klika); j = 2, 3
    for j in (2, 3):
        for U in kAr[j]:
            for W in kSr[5 - j]:
                cl.append([-var(a, i) for a in U for i in W])
    # niebieskie K5: j = 2, 3, 4
    for j in (2, 3, 4):
        for U in kAb[j]:
            for W in kSb[5 - j]:
                cl.append([var(a, i) for a in U for i in W])
    return cl

def main():
    LA = czytaj(sys.argv[1]); LS = czytaj(sys.argv[2])
    a0, a1 = int(sys.argv[3]), int(sys.argv[4])
    s0, s1 = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (0, len(LS))
    S = [g6(l)[1] for l in LS[s0:s1]]
    for ia in range(a0, min(a1, len(LA))):
        _, MA = g6(LA[ia])
        for k, MS in enumerate(S):
            t = time.time()
            cl = klauzule(MA, MS)
            with Cadical153(bootstrap_with=cl) as s:
                r = s.solve()
            print(f"A {ia} S {s0 + k} {'SAT' if r else 'UNSAT'} klauzul {len(cl)} czas {time.time() - t:.2f}", flush=True)

if __name__ == '__main__':
    main()

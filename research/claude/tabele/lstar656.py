#!/usr/bin/env python3
"""Claude, 1.01.2027: L*(G) dla znanych (5,5,42) — największa liczba krawędzi przy jednym wierzchołku, które można
jednocześnie zmienić, zachowując dobroć (propozycja GPT: jeśli L* ≤ 21 dla każdego dobrego K42, to R(5,5) = 43,
bo w dobrym K43 istnieje para u, v z D(u, v) ≥ 22).

Dla wierzchołka v: H = G − v, A_v = czerwone sąsiedztwo v. Nowy profil X ⊆ V(H) jest dobry ⇔ X nie zawiera czerwonej K4
z H i V(H) ∖ X nie zawiera niebieskiej K4 z H (wskaźnik I_H(X) GPT). L*(v) = max |X Δ A_v| po dobrych X.
Liczymy L*(v) dokładnie (SAT, 41 zmiennych, rosnące k aż do UNSAT). Plik r55_42some.g6: 328 grafów z dokładnością do
dopełnienia; dopełnienie ma to samo L* (zamiana kolorów), więc wynik obejmuje wszystkie 656.
Wypisuje: rozkład L*(v) po wszystkich wierzchołkach, L*(G) dla każdego grafu, i czy hipoteza L* ≤ 21 przeżywa.
"""
import sys, itertools
from collections import Counter
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def g6(line):
    line = line.strip(); n = ord(line[0]) - 63
    bits = []
    for ch in line[1:]:
        v = ord(ch) - 63; bits.extend((v >> (5 - k)) & 1 for k in range(6))
    M = [[0] * n for _ in range(n)]; t = 0
    for j in range(1, n):
        for i in range(j):
            if bits[t]: M[i][j] = M[j][i] = 1
            t += 1
    return n, M

def k4(n, M, kol, verts):
    wyn = []
    for q in itertools.combinations(verts, 4):
        if all(M[a][b] == kol for a, b in itertools.combinations(q, 2)):
            wyn.append(q)
    return wyn

hist = Counter(); per_graph = []
for nr, line in enumerate(open(sys.argv[1])):
    if not line.strip(): continue
    n, M = g6(line)
    Lg = 0
    for v in range(n):
        U = [u for u in range(n) if u != v]
        idx = {u: i + 1 for i, u in enumerate(U)}
        cl = [[-idx[t] for t in q] for q in k4(n, M, 1, U)] + [[idx[t] for t in q] for q in k4(n, M, 0, U)]
        # literały „zmiana”: x_u ≠ a_u
        zm = [(-idx[u] if M[v][u] else idx[u]) for u in U]
        best = 0
        k = 1
        while True:
            pool = IDPool(start_from=len(U) + 1)
            card = CardEnc.atleast(zm, bound=k, vpool=pool, encoding=EncType.seqcounter)
            with Cadical153(bootstrap_with=cl + card.clauses) as s:
                if s.solve():
                    m = s.get_model(); val = {abs(l): l > 0 for l in m}
                    d = sum(1 for u in U if val[idx[u]] != bool(M[v][u]))
                    best = d; k = d + 1
                else:
                    break
        hist[best] += 1; Lg = max(Lg, best)
    per_graph.append(Lg)
    print(f"graf {nr}: L* = {Lg}", flush=True)
print("rozkład L*(v) po wierzchołkach:", ', '.join(f"{x}:{hist[x]}" for x in sorted(hist)))
print("rozkład L*(G) po grafach:", ', '.join(f"{x}:{c}" for x, c in sorted(Counter(per_graph).items())))
print("maksimum L* =", max(per_graph), "->", "hipoteza L* ≤ 21 PRZEŻYWA na znanych grafach" if max(per_graph) <= 21
      else "hipoteza L* ≤ 21 OBALONA przez znany graf")

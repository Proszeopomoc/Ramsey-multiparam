#!/usr/bin/env python3
"""Claude, 1.01.2027: skan luzów udowodnionych nierówności na znanych (5,5,42)-grafach.

Dla każdego grafu i każdego wierzchołka v (A = czerwone sąsiedztwo, B = niebieskie) mierzymy maksimum lewej strony
każdego prawa i porównujemy z jego granicą (luz = granica − maksimum). Prawa (wszystkie udowodnione w Lean, w obu kolorach —
wersja „odwrócona” to to samo prawo dla dopełnienia, czyli z zamienionymi rolami A i B):
  okno stopni            17 ≤ d ≤ 24                                             (R(4,5) = 25)
  kolumna                i ∈ B: #a ∈ A niebieskich do i ≤ 17                     (pokrycie_wierzcholek, R(4,4) = 18)
  niebieska para w B     #a ∈ A niebieskich do obu ≤ 8                           (pokrycie_para, R(3,4) = 9)
  niebieski trójkąt w B  #a ∈ A niebieskich do całego ≤ 3                        (pokrycie_trojkat)
  czerwona para w B      #a ∈ A czerwonych do obu ≤ 13                           (pokrycie_czerwona_para, R(3,5) = 14)
  czerwony trójkąt w B   #a ∈ A czerwonych do całego ≤ 4                         (pokrycie_czerwony_trojkat)
  stopień w B            i ∈ B: niebiescy sąsiedzi i w B ≤ 13 (bez nieb. K3 — z i, v nieb. K5; bez czerw. K5; R(5,3) = 14)
Plik r55_42some.g6 ma 328 grafów z dokładnością do dopełnienia; pętla po obu kolorach obejmuje wszystkie 656.
Wypisuje dla każdego prawa: granicę, maksimum, luz, liczbę przypadków z luzem 0 i 1.
"""
import sys, itertools
from collections import Counter

def g6(line):
    line = line.strip(); n = ord(line[0]) - 63
    bits = []
    for ch in line[1:]:
        v = ord(ch) - 63; bits.extend((v >> (5 - k)) & 1 for k in range(6))
    adj = [0] * n; t = 0
    for j in range(1, n):
        for i in range(j):
            if bits[t]: adj[i] |= 1 << j; adj[j] |= 1 << i
            t += 1
    return n, adj

pc = int.bit_count
granice = {'okno_max': 24, 'kolumna': 17, 'nieb_para': 8, 'nieb_trojkat': 3, 'czer_para': 13, 'czer_trojkat': 4,
           'stopien_B_nieb': 13}
maks = Counter(); hist = {k: Counter() for k in granice}
dmin = 99
pliki = sys.argv[1:]
ng = 0
for p in pliki:
    for line in open(p):
        if not line.strip(): continue
        n, adj = g6(line); ng += 1
        full = (1 << n) - 1
        for kolor in (0, 1):   # 1: dopełnienie (zamiana kolorów)
            R = adj if kolor == 0 else [(~adj[i]) & full & ~(1 << i) for i in range(n)]
            for v in range(n):
                A = R[v]; B = full & ~A & ~(1 << v)
                d = pc(A); dmin = min(dmin, d)
                hist['okno_max'][d] += 1; maks['okno_max'] = max(maks['okno_max'], d)
                Bl = [i for i in range(n) if B >> i & 1]
                nb = {i: A & ~R[i] for i in Bl}          # wierzchołki A niebieskie do i
                cz = {i: A & R[i] for i in Bl}           # wierzchołki A czerwone do i
                for i in Bl:
                    c = pc(nb[i]); hist['kolumna'][c] += 1; maks['kolumna'] = max(maks['kolumna'], c)
                    s = pc(B & ~R[i] & ~(1 << i)); hist['stopien_B_nieb'][s] += 1
                    maks['stopien_B_nieb'] = max(maks['stopien_B_nieb'], s)
                for i, j in itertools.combinations(Bl, 2):
                    if R[i] >> j & 1:
                        c = pc(cz[i] & cz[j]); k = 'czer_para'
                    else:
                        c = pc(nb[i] & nb[j]); k = 'nieb_para'
                    hist[k][c] += 1; maks[k] = max(maks[k], c)
                for i, j, l in itertools.combinations(Bl, 3):
                    rij, ril, rjl = R[i] >> j & 1, R[i] >> l & 1, R[j] >> l & 1
                    if rij and ril and rjl:
                        c = pc(cz[i] & cz[j] & cz[l]); k = 'czer_trojkat'
                    elif not (rij or ril or rjl):
                        c = pc(nb[i] & nb[j] & nb[l]); k = 'nieb_trojkat'
                    else:
                        continue
                    hist[k][c] += 1; maks[k] = max(maks[k], c)
print(f"grafów {ng}; min stopień {dmin} (granica dolna 17, luz {dmin - 17})")
for k, g in granice.items():
    h = hist[k]; m = maks[k]
    print(f"{k:16s} granica {g:3d}  maksimum {m:3d}  luz {g - m:3d}  przypadków: {sum(h.values())}, "
          f"z luzem 0: {h[g]}, z luzem 1: {h[g - 1]}  rozkład (wartość:liczba, 6 najwyższych): "
          + ', '.join(f"{x}:{h[x]}" for x in sorted(h)[-6:]))

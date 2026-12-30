# Claude, 30.12.2026: sprawdzenie, czy „znalezione wszystkie klasy” to przypadek, czy oczekiwany skutek liczby prób.
# 1) niezależna kontrola poprawności znalezionych grafów (zwykłe kombinacje itertools, inny kod niż szukaj.c);
# 2) liczba różnych klas wobec oczekiwanej przy losowaniu równomiernym po kolorowaniach z etykietami (p_i ∝ 1/|Aut_i|);
# 3) estymator Good–Turinga: udział trafień w klasy widziane raz ≈ prawdopodobieństwo trafienia w klasę jeszcze niewidzianą.
# Użycie: python pokrycie.py s t katalog.g6 znalezione.g6
import sys, random, itertools, collections
import pynauty
s, t, kat, zn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]

def g6(line):
    b = [ord(c) - 63 for c in line.strip()]; n = b[0]; bits = []
    for x in b[1:]: bits += [(x >> (5 - i)) & 1 for i in range(6)]
    M = [[0] * n for _ in range(n)]; k = 0
    for j in range(1, n):
        for i in range(j):
            M[i][j] = M[j][i] = bits[k]; k += 1
    return n, M

def dobry(n, M):  # brak czerwonej K_s i niebieskiej K_t — pełne przejrzenie podzbiorów
    for S in itertools.combinations(range(n), s):
        if all(M[a][b] for a, b in itertools.combinations(S, 2)): return False
    for S in itertools.combinations(range(n), t):
        if all(not M[a][b] for a, b in itertools.combinations(S, 2)): return False
    return True

def info(n, M):
    g = pynauty.Graph(n, adjacency_dict={i: [j for j in range(n) if M[i][j]] for i in range(n)})
    return pynauty.certificate(g), pynauty.autgrp(g)[1]

K = {}; aut = []
for i, l in enumerate(l for l in open(kat) if l.strip()):
    n, M = g6(l); c, a = info(n, M); K[c] = i; aut.append(a)
N = len(aut)
Z = [l for l in open(zn) if l.strip()]
print(f"rodzina ({s},{t},{n}): klas w katalogu {N}, znalezionych grafów {len(Z)}")
random.seed(1); probka = random.sample(Z, min(100, len(Z)))
zle = sum(1 for l in probka if not dobry(*g6(l)))
print(f"niezależna kontrola (itertools) na {len(probka)} losowych znalezionych: niepoprawnych {zle}")
traf = collections.Counter(); poza = 0
for l in Z:
    c, _ = info(*g6(l))
    if c in K: traf[K[c]] += 1
    else: poza += 1
k = len(Z) - poza
w = [1 / a for a in aut]; W = sum(w); p = [x / W for x in w]
ocz = sum(1 - (1 - q) ** k for q in p)
raz = sum(1 for v in traf.values() if v == 1)
print(f"spoza katalogu {poza} | różnych klas {len(traf)} z {N} | oczekiwane przy losowaniu równomiernym {ocz:.1f}")
print(f"Good–Turing: klas widzianych raz {raz}, szacowane prawdopodobieństwo trafienia w niewidzianą {raz / max(1, k):.5f}")
if traf:
    mn = min(traf.values()); najrz = [i for i in traf if traf[i] == mn][:5]
    print(f"najrzadziej trafiana klasa: {mn} trafień (|Aut| = {[int(round(aut[i])) for i in najrz]}); "
          f"oczekiwane minimum przy równomiernym: {k * min(p):.1f}")

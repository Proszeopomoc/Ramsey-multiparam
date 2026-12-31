# Claude, 31.12.2026: pilot — czy dobre K42 może mieć wierzchołek v czerwonego stopnia d (tu d = 24, `BrakStopnia42 24`)?
# Czerwone sąsiedztwo v to ustalony graf G (4,5,d) na wierzchołkach 0..d-1, v = d, niebieskie sąsiedztwo B = d+1..41.
# Zmienne: krawędzie w B i między B a G (prawda = czerwona). Klauzule: brak czerwonej i niebieskiej K5 w całym K42.
# Wynik UNSAT dla każdego G z pełnego katalogu (4,5,24) dowodzi `BrakStopnia42 24` (z certyfikatami LRAT — następny krok).
# Kontrola poprawności: dla wierzchołka znanego grafu (5,5,42) o stopniu d i jego sąsiedztwa musi wyjść SAT.
# Użycie: python sklejanie24.py G.g6 > f.cnf      (n = 42; d = liczba wierzchołków G)
import sys, itertools

def g6(line):
    b = [ord(c) - 63 for c in line.strip()]; n = b[0]; bits = []
    for x in b[1:]: bits += [(x >> (5 - i)) & 1 for i in range(6)]
    M = [[0] * n for _ in range(n)]; k = 0
    for j in range(1, n):
        for i in range(j):
            M[i][j] = M[j][i] = bits[k]; k += 1
    return n, M

d, MG = g6(open(sys.argv[1]).readline())
N = 42; v = d
var = {}; nv = 0
stale = {}
for i in range(N):
    for j in range(i + 1, N):
        if j < d: stale[(i, j)] = MG[i][j]
        elif i < d and j == v: stale[(i, j)] = 1
        elif i == v: stale[(i, j)] = 0
        else:
            nv += 1; var[(i, j)] = nv
kl = []
for S in itertools.combinations(range(N), 5):
    E = list(itertools.combinations(S, 2))
    for kol in (1, 0):
        if any(e in stale and stale[e] != kol for e in E): continue
        zm = [var[e] for e in E if e in var]
        if not zm: raise SystemExit("jednobarwna K5 w części ustalonej — błąd danych")
        kl.append([-x if kol else x for x in zm])
# łamanie symetrii (opcja -s): 17 wierzchołków B jest wymiennych (te same ustalone krawędzie do v i do siebie nawzajem
# są zmiennymi), więc wolno żądać, by ich wiersze krawędzi do G były leksykograficznie niemalejące: r(u_i) ≤lex r(u_{i+1}).
# Kodowanie: zmienne e_k „pierwsze k bitów równe”; dla każdego k: e_k ∧ ¬(bit_k równy) → bit_k(u_i) ≤ bit_k(u_{i+1}).
flagi = sys.argv[2:]
# świadkowie twardości (opcja -w; Lean: `Swiadek.swiadek_istnieje`, `Maksymalne.swiadek_z_twardosci`): każda niebieska krawędź vx
# jest twarda, więc x jest czerwono połączony z pewnym czerwonym trójkątem T w G. Zmienne y[x,T]: y → x czerwony do T; dla x: ∨_T y[x,T].
# Przy d = 24 klauzule wynikają z twierdzenia (redundantne, mają pomóc solverowi); przy kontroli wymagają wierzchołka ze wszystkimi
# niebieskimi twardymi (kontrola_twarda.py).
swiadkowie = {}
if "-w" in flagi:
    T3 = [T for T in itertools.combinations(range(d), 3) if MG[T[0]][T[1]] and MG[T[0]][T[2]] and MG[T[1]][T[2]]]
    for x in range(v + 1, N):
        ys = []
        for T in T3:
            nv += 1; ys.append(nv); swiadkowie[(x, T)] = nv
            for t in T: kl.append([-nv, var[(t, x)]])
        kl.append(ys)
if "-s" in flagi:
    B = list(range(v + 1, N))
    for i in range(len(B) - 1):
        u, w = B[i], B[i + 1]
        x = [var[(g, u)] for g in range(d)]; y = [var[(g, w)] for g in range(d)]
        e_prev = None
        for k in range(d):
            # x_k ≤ y_k, jeśli prefiks równy: (¬e_prev ∨ ¬x_k ∨ y_k)
            kl.append(([-e_prev] if e_prev else []) + [-x[k], y[k]])
            if k < d - 1:
                nv += 1; e = nv   # e ⇒ e_prev ∧ (x_k ↔ y_k); wystarczy kierunek e_prev ∧ (x_k ↔ y_k) ⇒ e
                kl.append(([-e_prev] if e_prev else []) + [-x[k], -y[k], e])
                kl.append(([-e_prev] if e_prev else []) + [x[k], y[k], e])
                e_prev = e
print(f"p cnf {nv} {len(kl)}")
for c in kl: print(" ".join(map(str, c)) + " 0")

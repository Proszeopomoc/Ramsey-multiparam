# Claude, 30.12.2026: niezależne sprawdzenie wyników o fazach (na prośbę M. Machury: „obliczenia też mogą mieć błędy”).
# 1) Rdzeń liczony INNYM algorytmem niż wybielanie.c: największy zbiór samopodtrzymujący (definicja z Rdzen.lean),
#    przez usuwanie od góry: K := wszystkie krawędzie; usuń krawędzie, których nie wymusza żaden więz wewnątrz K; powtarzaj.
#    Porównanie liczby krawędzi niezamrożonych z wynikiem C (plik -g) dla każdego grafu.
# 2) Fazy sąsiedztw BEZ katalogu: dla każdego niebieskiego sąsiedztwa wierzchołka grafu brzegowego liczymy rdzeń bezpośrednio.
# Użycie: python weryfikacja.py rdzen s t katalog.g6 rdzenie_C.txt [limit]
#         python weryfikacja.py sasiedztwa s t brzeg.g6 m [limit_grafów]
import sys, itertools, collections

def g6(line):
    b = [ord(c) - 63 for c in line.strip()]; n = b[0]; bits = []
    for x in b[1:]: bits += [(x >> (5 - i)) & 1 for i in range(6)]
    M = [[0] * n for _ in range(n)]; k = 0
    for j in range(1, n):
        for i in range(j):
            M[i][j] = M[j][i] = bits[k]; k += 1
    return n, M

def wiezy(n, M, s, t):
    """Lista więzów naruszalnych jedną zmianą: (krawędź e, lista pozostałych krawędzi) — e wymuszona, gdy pozostałe ∈ K."""
    W = []
    for k, kol in ((s, 1), (t, 0)):
        if k < 2 or k > n: continue
        for S in itertools.combinations(range(n), k):
            E = list(itertools.combinations(S, 2))
            zle = [e for e in E if M[e[0]][e[1]] != kol]
            if len(zle) == 1: W.append((zle[0], [e for e in E if e != zle[0]]))
    return W

def rdzen(n, M, s, t):
    W = wiezy(n, M, s, t)
    K = set(itertools.combinations(range(n), 2))
    while True:
        wym = set(e for e, reszta in W if e in K and all(f in K for f in reszta))
        if wym == K: return K
        K = wym

tryb = sys.argv[1]; s, t = int(sys.argv[2]), int(sys.argv[3])
if tryb == "rdzen":
    kat, plikC = sys.argv[4], sys.argv[5]; lim = int(sys.argv[6]) if len(sys.argv) > 6 else 10 ** 9
    C = {}
    for l in open(plikC):
        if l.startswith("G "): _, i, L1, gw = l.split(); C[int(i)] = int(gw)
    zgodne = rozne = 0
    for i, l in enumerate(x for x in open(kat) if x.strip()):
        if i >= lim: break
        n, M = g6(l); m = n * (n - 1) // 2; wolne = m - len(rdzen(n, M, s, t))
        if wolne == C[i]: zgodne += 1
        else: rozne += 1; print("RÓŻNICA graf", i, "Python", wolne, "C", C[i])
    print(f"rdzeń: ({s},{t}) {kat}: grafów {zgodne + rozne}, zgodnych z C {zgodne}, różnych {rozne}")
else:
    brzeg, mm = sys.argv[4], int(sys.argv[5]); lim = int(sys.argv[6]) if len(sys.argv) > 6 else 10 ** 9
    ile = lod = 0
    for gi, l in enumerate(x for x in open(brzeg) if x.strip()):
        if gi >= lim: break
        n, M = g6(l)
        for v in range(n):
            idx = [u for u in range(n) if u != v and not M[v][u]]
            if len(idx) != mm: continue
            N = [[M[a][b] for b in idx] for a in idx]
            m = mm * (mm - 1) // 2; ile += 1
            if len(rdzen(mm, N, s, t - 1)) > 0: lod += 1
    print(f"sąsiedztwa bez katalogu: brzeg ({s},{t}) m = {mm}: sąsiedztw {ile}, lód {lod} ({lod / max(1, ile):.4f})")

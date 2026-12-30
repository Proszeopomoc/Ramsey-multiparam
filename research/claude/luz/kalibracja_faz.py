# Claude, 30.12.2026: kalibracja fazowego testu pełności. Czy z lodu (rdzeń zamrożony) da się dojść do wody
# (rdzeń trywialny) ruchami, którymi buduje się katalogi: zmiana krawędzi (nie wychodzi z klastra) i wymiana wierzchołka
# (dwie klasy mają wspólny indukowany podgraf na n−1 wierzchołkach)?
# Użycie: python kalibracja_faz.py s t katalog.g6 rdzenie.txt     (rdzenie.txt = ./wyb s t katalog.g6 -g)
import sys, collections
import pynauty
s, t, kat, rdz = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]

def g6(line):
    b = [ord(c) - 63 for c in line.strip()]; n = b[0]; bits = []
    for x in b[1:]: bits += [(x >> (5 - i)) & 1 for i in range(6)]
    A = [0] * n; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i] |= 1 << j; A[j] |= 1 << i
            k += 1
    return n, A

def cert(n, A):
    return hash(pynauty.certificate(pynauty.Graph(n, adjacency_dict={i: [j for j in range(n) if A[i] >> j & 1] for i in range(n)})))

def comp(n, A):
    full = (1 << n) - 1
    return [(full ^ A[i]) & ~(1 << i) for i in range(n)]

def key(n, A):
    return min(cert(n, A), cert(n, comp(n, A))) if s == t else cert(n, A)

def usun(n, A, v):
    idx = [i for i in range(n) if i != v]; B = []
    for i in idx:
        r = 0
        for a, j in enumerate(idx):
            if A[i] >> j & 1: r |= 1 << a
        B.append(r)
    return n - 1, B

lod = {}; wodneV = {}
for l in open(rdz):
    if l.startswith("G "):
        _, i, L1, gw = l.split(); lod[int(i)] = int(gw)
    if l.startswith("D "):
        x = l.split(); wodneV[int(x[1])] = [int(v) for v in x[3:]]
G = [l for l in open(kat) if l.strip()]
N = len(G); n0 = g6(G[0])[0]; m = n0 * (n0 - 1) // 2
ciecz = [lod[i] == m for i in range(N)]

p = list(range(N))
def f(x):
    while p[x] != x: p[x] = p[p[x]]; x = p[x]
    return x
pierwszy = {}; klucze = [None] * N
for i, l in enumerate(G):
    n, A = g6(l); ks = []
    k0 = key(n, A)
    if k0 in pierwszy: p[f(i)] = f(pierwszy[k0])     # ta sama klasa (np. dopełnienie w s = t)
    else: pierwszy[k0] = i
    for v in range(n):
        k = key(*usun(n, A, v)); ks.append(k)
    klucze[i] = ks
kto = {}
for i in range(N):
    for k in klucze[i]:
        if k in kto: p[f(i)] = f(kto[k])
        else: kto[k] = i
# klucze podgrafów należących do wody
wodne = set()
for i in range(N):
    if ciecz[i]: wodne.update(klucze[i])
nl = sum(1 for i in range(N) if not ciecz[i])
sasiad = sum(1 for i in range(N) if not ciecz[i] and any(k in wodne for k in klucze[i]))
S = collections.defaultdict(lambda: [0, 0])
for i in range(N): S[f(i)][0 if ciecz[i] else 1] += 1
czyste_lod = [v[1] for v in S.values() if v[0] == 0]
mieszane = [v for v in S.values() if v[0] > 0 and v[1] > 0]
print(f"rodzina ({s},{t},{n0}): klas {N}, woda {N - nl}, lód {nl}")
print(f"lód z wodnym sąsiadem w 1 kroku (wspólny K{n0 - 1}): {sasiad} z {nl}" + (f" ({sasiad / nl:.4f})" if nl else ""))
print(f"składowe (wymiana wierzchołka + ta sama klasa): {len(S)} | czysto lodowe: {len(czyste_lod)} (klas lodu w nich {sum(czyste_lod)}) | "
      f"mieszane: {len(mieszane)} (lodu w nich {sum(v[1] for v in mieszane)}) | czysto wodne: {sum(1 for v in S.values() if v[1] == 0)}")
print("rozmiary czysto lodowych składowych:", sorted(czyste_lod, reverse=True)[:30])

# mechanizm odcięcia: dla lodu G i wierzchołka v, przy którym G − v jest wodą — ile klas katalogu zawiera ten sam podgraf
# (rozszerzenia G − v o jeden wierzchołek) i w jakiej są fazie. Lemat (Rdzen.zamrozona_mono): wodny sąsiad wymaga wodnego G − v.
ile = collections.Counter(); faza = collections.Counter(); jedyne = 0; wszystkie = 0
klasy_k = collections.defaultdict(set)
for i in range(N):
    for k in klucze[i]: klasy_k[k].add(f(i) if False else i)
for i in range(N):
    if ciecz[i] or i not in wodneV: continue
    for v in wodneV[i]:
        S_ = klasy_k[klucze[i][v]]; ile[len(S_)] += 1; wszystkie += 1
        if len(S_) == 1: jedyne += 1
        for j in S_:
            if j != i: faza["woda" if ciecz[j] else "lód"] += 1
print(f"lód: par (G, v) z wodnym G − v: {wszystkie}; z nich G − v ma w katalogu jedno rozszerzenie (samo G): {jedyne}")
print("liczba rozszerzeń wodnego G − v (ile klas zawiera ten podgraf):", dict(sorted(ile.items())[:20]))
print("fazy pozostałych rozszerzeń:", dict(faza))

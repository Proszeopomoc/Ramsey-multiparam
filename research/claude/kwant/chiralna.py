# Claude, 29.12.2026: symetria chiralna (podkratowa) grafu przełożeń (5,5,42) — test tezy GPT.
# Każde przełożenie zmienia liczbę czerwonych krawędzi o ±1 ⇒ graf przełożeń jest dwudzielny (parzyste/nieparzyste) ⇒
# widmo H = −A symetryczne (E ↔ −E) w każdym bloku, a liczba stanów o E = 0 ≥ |N_parz − N_nieparz| (rząd bloku pozadiag.).
# Liczymy: (a) klasy izomorfizmu, (b) kolorowania etykietowane (waga 42!/|Aut|), osobno dla każdego bloku (przed lustrem).
import sys, numpy as np, pynauty
from math import factorial
exec(open('research/claude/kwant/kwant_parisi.py').read().split('par = list(range(m))')[0])
def aut(A):
    n = len(A); g = pynauty.Graph(n, adjacency_dict={u: [v for v in range(n) if A[u, v]] for u in range(n)})
    return int(round(pynauty.autgrp(g)[1]))
par = list(range(m))
def fd(a):
    while par[a] != a: par[a] = par[par[a]]; a = par[a]
    return a
for i in range(m):
    for j in np.nonzero(W[i])[0]: par[fd(i)] = fd(j)
bl = {}
for i in range(m): bl.setdefault(fd(i), []).append(i)
F = factorial(42)
print("blok | klas parz/nieparz | etykietowane parz-nieparz (w jedn. 42!) | widmo symetryczne? | zera ilorazu")
for r, mem in sorted(bl.items(), key=lambda x: -len(x[1])):
    e = [int(G[i].sum() // 2) for i in mem]; pz = [i for i, x in zip(mem, e) if x % 2 == 0]; np_ = [i for i, x in zip(mem, e) if x % 2]
    lab = sum((1 if x % 2 == 0 else -1) / aut(G[i]) for i, x in zip(mem, e))
    w = np.sort(np.real(np.linalg.eigvals(W[np.ix_(mem, mem)])))
    sym = np.allclose(w, -w[::-1], atol=1e-6); zer = int(np.sum(np.abs(w) < 1e-6))
    # podgraf dwudzielny? (żadne przełożenie wewnątrz tej samej parzystości)
    ok = all(W[a, b] == 0 for a in pz for b in pz) and all(W[a, b] == 0 for a in np_ for b in np_)
    print(f"{len(mem):4d} | {len(pz)}/{len(np_)} | {lab:+.6f} | {sym} (dwudz. {ok}) | {zer}   E: [{-w[-1]:.4f} .. {-w[0]:.4f}]")

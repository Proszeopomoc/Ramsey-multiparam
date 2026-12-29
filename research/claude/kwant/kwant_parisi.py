# Claude, 29.12.2026: (A) stany kwantowe na grafie przełożeń i (B) nakładanie Parisiego dla (5,5,42).
# (A) Przestrzeń: dobre kolorowania z etykietami; H = −Σ_e X_e ograniczony do dobrych kolorowań = −(macierz sąsiedztwa grafu
#     przełożeń). Iloraz po przenumerowaniach: W[i][j] = liczba miękkich przełożeń z reprezentanta klasy i do klasy j
#     (podział równomierny ⇒ widmo W ⊂ widmo pełnego H). Bloki = skupiska (sektory superselekcji). Energia podstawowa bloku
#     = −λ_max(W_blok), przerwa = λ1 − λ2. Lustro (dopełnienie) przeprowadza blok na blok-lustro ⇒ dokładna degeneracja
#     stanów |S⟩ ± |S̄⟩ („kot”), której lokalne H nie rozszczepia.
# (B) q(G,H) = max po przenumerowaniach (1/E) Σ σ_G σ_H (wspinaczka zamianami, kilka startów); pary: to samo skupisko,
#     skupisko-lustro, inne skupiska.
import sys, random, numpy as np, pynauty
exec(open('research/claude/audyt/ferro.py').read().split('L = [l.strip()')[0])
L = [l.strip() for l in open(sys.argv[1]) if l.strip()]
G = []
for l in L: A = g6(l); G.append(A); G.append(1 - A - np.eye(len(A), dtype=np.int64))
idx = {cert(A): i for i, A in enumerate(G)}; m = len(G); W = np.zeros((m, m))
for i, A in enumerate(G):
    n = len(A); B = 1 - A - np.eye(n, dtype=np.int64)
    for u in range(n):
        for v in range(u + 1, n):
            if A[u, v]: S = [w for w in range(n) if B[u, w] and B[v, w]]; zle = ma_k3(B, S)
            else: S = [w for w in range(n) if A[u, w] and A[v, w]]; zle = ma_k3(A, S)
            if zle: continue
            A2 = A.copy(); A2[u, v] = A2[v, u] = 1 - A2[u, v]; W[i, idx[cert(A2)]] += 1
par = list(range(m))
def fd(a):
    while par[a] != a: par[a] = par[par[a]]; a = par[a]
    return a
for i in range(m):
    for j in np.nonzero(W[i])[0]: par[fd(i)] = fd(j)
bl = {}
for i in range(m): bl.setdefault(fd(i), []).append(i)
print("A. Stany kwantowe na grafie przełożeń (5,5,42): bloki = skupiska")
E0 = {}
for r, mem in sorted(bl.items(), key=lambda x: -len(x[1])):
    w = np.sort(np.real(np.linalg.eigvals(W[np.ix_(mem, mem)])))[::-1]
    lustro = fd(mem[0] ^ 1); E0[r] = w[0]
    print(f"  blok {len(mem)} klas: energia podstawowa −λmax = {-w[0]:.4f}, przerwa λ1−λ2 = {w[0]-w[1]:.4f}, "
          f"blok-lustro: {'ten sam' if lustro == r else 'inny'}")
pary = sorted({tuple(sorted((r, fd(bl[r][0] ^ 1)))) for r in bl})
print("  degeneracja lustrzana (|E0(blok) − E0(lustro)|):", ", ".join(f"{abs(E0[a]-E0[b]):.1e}" for a, b in pary))
print("  kryształ P17: każda krawędź twarda ⇒ W = 0, brak tunelowania (wszystkie stany zamrożone).")
rng = random.Random(11)
def sigma(A): return 2 * A - 1
def q_max(A, Bm, starty=4, it=4000):
    n = len(A); SA = sigma(A); SB = sigma(Bm); np.fill_diagonal(SA, 0); np.fill_diagonal(SB, 0); best = -2
    for st in range(starty):
        p = list(np.argsort(-A.sum(1))) if st == 0 else rng.sample(range(n), n)
        if st == 0: p = [x for _, x in sorted(zip(np.argsort(np.argsort(-A.sum(1))), np.argsort(-Bm.sum(1))))]
        p = np.array(p); cur = float((SA * SB[np.ix_(p, p)]).sum())
        for _ in range(it):
            a, b = rng.sample(range(n), 2); p2 = p.copy(); p2[a], p2[b] = p[b], p[a]
            rows = [a, b]; old = 2 * (SA[rows] * SB[np.ix_(p[rows], p)]).sum() - 2 * SA[a, b] * SB[p[a], p[b]]
            new = 2 * (SA[rows] * SB[np.ix_(p2[rows], p2)]).sum() - 2 * SA[a, b] * SB[p2[a], p2[b]]
            if new >= old: p = p2; cur += new - old
        best = max(best, cur / (n * (n - 1)))
    return best
print("\nB. Nakładanie Parisiego q (najlepsze dopasowanie etykiet), 60 par każdego rodzaju:")
lista = list(bl.items()); rodz = {'to samo skupisko': [], 'skupisko-lustro': [], 'inne skupiska': []}
while min(len(v) for v in rodz.values()) < 60:
    i, j = rng.sample(range(m), 2); ri, rj = fd(i), fd(j)
    k = 'to samo skupisko' if ri == rj else ('skupisko-lustro' if rj == fd(bl[ri][0] ^ 1) else 'inne skupiska')
    if len(rodz[k]) < 60: rodz[k].append(q_max(G[i], G[j]))
for k, v in rodz.items():
    v = np.array(v); h = np.histogram(v, bins=[-1, 0, .1, .2, .3, .4, .5, .6, .7, .8, .9, 1.01])[0]
    print(f"  {k}: średnie q = {v.mean():.3f}, min {v.min():.3f}, maks {v.max():.3f}; histogram (od −1, potem co 0,1 od 0): {[int(x) for x in h]}")

ctrl = []
for _ in range(60):
    n = 42; X = (np.random.default_rng(rng.randrange(10**9)).random((n, n)) < .5).astype(np.int64); X = np.triu(X, 1); X = X + X.T
    Y = (np.random.default_rng(rng.randrange(10**9)).random((n, n)) < .5).astype(np.int64); Y = np.triu(Y, 1); Y = Y + Y.T
    ctrl.append(q_max(X, Y))
print(f"  kontrola: dwa losowe grafy G(42, 1/2): średnie q = {np.mean(ctrl):.3f}, min {np.min(ctrl):.3f}, maks {np.max(ctrl):.3f}")

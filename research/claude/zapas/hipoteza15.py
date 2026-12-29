# Claude, 29.12.2026: kalibracja „hipotezy 15” (M. Machura) na znanych (5,5,42). Dla wierzchołka v o stopniu czerwonym d:
# brak δ(v) = [E(4,5,d) + E(4,5,n−1−d)] − [e_R(N_R(v)) + e_B(N_B(v))], gdzie E = DOLNE granice maksimum krawędzi
# (granice_pesymistyczne.txt), więc δ liczone tak jest DOLNYM oszacowaniem prawdziwego braku do maksimum.
# Hipoteza 15 (lokalna): w każdym dobrym kolorowaniu K43 każdy wierzchołek ma δ ≥ 15 ⇒ sprzeczność z tożsamością.
import sys, collections, numpy as np
exec(open('research/claude/astra/kalibracja42.py').read().split('def wzorzec')[0].split('import sys')[1].split('\n', 1)[1])
E = {}
for l in open('research/claude/zapas/granice_pesymistyczne.txt'):
    if l.strip() and not l.startswith('#'): r, a, b = map(int, l.split()[:3]); E[r] = b
H = collections.Counter(); mins = []; srednie = []
for l in open(sys.argv[1]):
    if not l.strip(): continue
    A = g6(l.strip()); n = len(A); B = 1 - A - np.eye(n, dtype=np.int8); ds = []
    for v in range(n):
        R = np.nonzero(A[v])[0]; Bl = np.nonzero(B[v])[0]; d = len(R)
        eR = int(A[np.ix_(R, R)].sum() // 2); eB = int(B[np.ix_(Bl, Bl)].sum() // 2)
        dl = E[d] + E[n - 1 - d] - eR - eB; ds.append(dl); H[dl] += 1
    mins.append(min(ds)); srednie.append(np.mean(ds))
print(f"średnie δ grafów: min {min(srednie):.3f}, max {max(srednie):.3f}"); print(f"grafów {len(mins)}; brak δ na wierzchołek: najmniejszy w ogóle {min(mins)}, średnio {np.mean(srednie):.2f}")
print("rozkład najmniejszego δ w grafie:", dict(sorted(collections.Counter(mins).items())))
print("rozkład δ (wszystkie wierzchołki):", dict(sorted(H.items())))

# Claude, 31.12.2026: prawo pokrycia świadków (Lean: Pokrycie.pokrycie_swiadkow) na istniejących konfiguracjach.
# Piętro (4,5): v stopnia 13, A = (3,5,13) pełne (|A| = R(3,5) − 1), świadek = czerwona krawędź A czerwono połączona z x.
# Prawo: dla niebieskiej kliki X ⊆ B najmniejszy zbiór H ⊆ A trafiający wszystkich świadków X ma |H| ≥ |X|.
# Mierzymy τ (najmniejsze pokrycie) dla |X| = 1, 2, 3 — czy prawo jest ciasne (τ = |X|), czy z zapasem.
import sys, gzip, itertools, collections
sys.path.insert(0, 'research/claude/zbiory')
from kontrola_sasiedztwa import g6
def tau(A, sw):
    for k in range(0, len(A) + 1):
        for H in itertools.combinations(A, k):
            Hs = set(H)
            if all(Hs & set(T) for T in sw): return k
roz = collections.Counter(); ile = 0
with gzip.open('data/r45_24.g6.gz', 'rt') as f:
    for line in f:
        n, M = g6(line)
        for v in range(n):
            if sum(M[v]) != 13: continue
            ile += 1
            A = [u for u in range(n) if M[v][u]]; B = [u for u in range(n) if u != v and not M[v][u]]
            E = [(a, b) for a, b in itertools.combinations(A, 2) if M[a][b]]
            sw = {x: [e for e in E if M[x][e[0]] and M[x][e[1]]] for x in B}
            for k in (1, 2, 3):
                for X in itertools.combinations(B, k):
                    if all(not M[a][b] for a, b in itertools.combinations(X, 2)):
                        roz[(k, tau(A, [T for x in X for T in sw[x]]))] += 1
print(f"pietro (4,5), {ile} wierzcholkow stopnia 13; (|X|, tau) -> ile niebieskich klik X:")
for k in (1, 2, 3): print(" ", k, {t: c for (kk, t), c in sorted(roz.items()) if kk == k})

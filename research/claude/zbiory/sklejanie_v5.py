# Claude, 31.12.2026: pilot v5 dla PrzypadekII = v4 (czerwona K4 Q ustalona w B + świadkowie) + KLAUZULE POKRYCIA ŚWIADKÓW
# (Lean: Pokrycie.pokrycie_swiadkow — |A| + |X| ≤ 24 + |H| dla niebieskiej kliki X ⊆ B i H ⊆ A trafiającego wszystkich jej świadków;
# prawo zaproponował GPT po analizie preprintu, dowód Claude). Solver nie zna R(4,5) = 25 — te klauzule mu go podają lokalnie.
# Dla |X| = 2, 3 i każdego H ⊆ A o |H| = |X| − 1 − (24 − d) (za małego, by trafić wszystkich świadków):
#   jeśli X jest niebieską kliką, to któryś x ∈ X ma świadka T rozłącznego z H.
# Kodowanie: a[x,H] → ∨_{T ∩ H = ∅} y[x,T];  dla X: (któraś krawędź X czerwona) ∨ ∨_{x∈X} a[x,H].  y[x,T] → x czerwony do T (jak w v4).
# Użycie: python sklejanie_v5.py G.g6 > f.cnf
import sys, itertools
sys.argv_zapas = list(sys.argv)
import sklejanie_k4 as k4          # buduje zmienne i klauzule v4 dla G z sys.argv[1]
var, stale, kl, swiadkowie, T3, d, N, v, B = k4.var, k4.stale, k4.kl, k4.swiadkowie, k4.T3, k4.d, k4.N, k4.v, k4.B
nv = k4.nv
def kolor(i, j):   # literal "krawędź czerwona" albo stała
    e = (min(i, j), max(i, j))
    return ('s', stale[e]) if e in stale else ('v', var[e])
A = list(range(d)); dodane = 0
for rozm in (2, 3):
    h = rozm - 1 - (24 - d)
    if h < 0: continue
    a = {}
    for x in B:
        for H in itertools.combinations(A, h):
            Hs = set(H); nv += 1; a[(x, H)] = nv
            kl.append([-nv] + [swiadkowie[(x, T)] for T in T3 if not (Hs & set(T))])
    for X in itertools.combinations(B, rozm):
        lit = []; czerwona_stala = False
        for i, j in itertools.combinations(X, 2):
            t, w = kolor(i, j)
            if t == 's':
                if w == 1: czerwona_stala = True
            else: lit.append(w)
        if czerwona_stala: continue
        for H in itertools.combinations(A, h):
            kl.append(lit + [a[(x, H)] for x in X]); dodane += 1
if __name__ == "__main__":
    print(f"c v5: klauzul pokrycia {dodane}")
    print(f"p cnf {nv} {len(kl)}")
    for c in kl: print(" ".join(map(str, c)) + " 0")

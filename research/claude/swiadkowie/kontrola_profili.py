# Claude, 31.12.2026: kontrola pomiaru przestrzeni profili na prawdziwych grafach.
# (a) piętro (4,5): wszystkie wierzchołki stopnia 13 w R(4,5,24); (b) (5,5,42): wierzchołek 39 grafu 1 (stopień 22, wszystkie niebieskie twarde).
# Dla prawdziwego B: rzeczywiste czerwone stopnie w B, udział czerwonych par w B, oraz sprawdzenie, że każdy prawdziwy profil jest
# dopuszczalny i każda prawdziwa czerwona para jest czerwono zgodna (musi być 100% — inaczej warunki są źle zakodowane).
# Wypisuje też A (g6) dla profile.c.
import sys, gzip, itertools
sys.path.insert(0, 'research/claude/zbiory')
from kontrola_sasiedztwa import g6, do_g6
def kliki(M, U, kol, r):
    return [c for c in itertools.combinations(U, r) if all(M[a][b] == kol for a, b in itertools.combinations(c, 2))]
def analiza(M, n, v, s, t):
    A = [u for u in range(n) if M[v][u]]; B = [u for u in range(n) if u != v and not M[v][u]]
    K3 = [set(c) for c in kliki(M, A, 1, s - 2)]; N4 = [set(c) for c in kliki(M, A, 0, t - 1)]; N3 = [set(c) for c in kliki(M, A, 0, t - 2)]
    S = {x: {a for a in A if M[x][a]} for x in B}; Ac = set(A)
    dop = all(any(c <= S[x] for c in K3) and not any(c <= Ac - S[x] for c in N4) for x in B)
    cz = [sum(M[x][y] for y in B if y != x) for x in B]
    pary = list(itertools.combinations(B, 2)); czp = [(x, y) for x, y in pary if M[x][y]]
    zg = all(not any(c <= S[x] & S[y] for c in [set(k) for k in kliki(M, A, 1, s - 2)] ) for x, y in czp)
    zgn = all(not any(c <= Ac - (S[x] | S[y]) for c in N3) for x, y in pary if not M[x][y])
    return len(A), len(B), min(cz), sum(cz) / len(cz), len(czp) / len(pary), dop, zg, zgn, do_g6(len(A), [[M[a][b] for b in A] for a in A])
tryb = sys.argv[1]
if tryb == "pietro45":
    mins = []; udz = []; ok = True; ile = 0
    with gzip.open('data/r45_24.g6.gz', 'rt') as f:
        for line in f:
            n, M = g6(line)
            for v in range(n):
                if sum(M[v]) == 13:
                    a, b, mn, sr, u, d, z, zn, _ = analiza(M, n, v, 4, 5); ile += 1
                    mins.append(mn); udz.append(u); ok = ok and d and z and zn
    print(f"pietro (4,5) stopien 13: {ile} wierzcholkow; |B| = 10; min czerwonych w B: {min(mins)} (prawo: >= 1);"
          f" sredni udzial czerwonych par w B: {sum(udz)/len(udz):.3f}; prawdziwe profile dopuszczalne i pary zgodne: {ok}")
else:
    n, M = g6(open('data/r55_42some.g6').readline()); v = 39
    a, b, mn, sr, u, d, z, zn, Ag6 = analiza(M, n, v, 5, 5)
    print(f"(5,5,42) graf 1, v = 39, stopien {a}: |B| = {b}; min czerwonych w B: {mn} (prawo: >= {b - 14}); srednio {sr:.2f};"
          f" udzial czerwonych par w B: {u:.3f}; prawdziwe profile dopuszczalne: {d}; czerwone pary zgodne: {z}; niebieskie zgodne: {zn}")
    open('A22.g6', 'w').write(Ag6 + "\n")

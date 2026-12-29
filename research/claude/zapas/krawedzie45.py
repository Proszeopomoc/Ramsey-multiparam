# Claude, 29.12.2026: najmniejsza i największa liczba czerwonych krawędzi (4,5)-dobrego kolorowania K_r (brak czerwonej K4,
# brak niebieskiej K5), r podane. SAT (CaDiCaL) z licznikiem kardynalności, wyszukiwanie binarne z budżetem konfliktów.
# Wynik: przedział [e_min, e_max] dokładny, jeśli wszystkie zapytania rozstrzygnięte; inaczej oszacowania z oznaczeniem.
import sys, itertools, time
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
def baza(r):
    E = list(itertools.combinations(range(r), 2)); x = {e: i + 1 for i, e in enumerate(E)}; cl = []
    for Q in itertools.combinations(range(r), 4): cl.append([-x[e] for e in itertools.combinations(Q, 2)])
    for Q in itertools.combinations(range(r), 5): cl.append([x[e] for e in itertools.combinations(Q, 2)])
    return E, x, cl
def pytanie(r, k, gora, budzet):   # gora=False: czy istnieje z ≤ k krawędziami; gora=True: z ≥ k
    E, x, cl = baza(r); lits = list(range(1, len(E) + 1))
    enc = (CardEnc.atleast if gora else CardEnc.atmost)(lits=lits, bound=k, top_id=len(E), encoding=EncType.seqcounter)
    with Cadical153(bootstrap_with=cl + enc.clauses) as S:
        S.conf_budget(budzet); return S.solve_limited()
def szukaj(r, gora, budzet):
    m = r * (r - 1) // 2; lo, hi = 0, m; pewne = True
    # gora=False: najmniejsze k z odpowiedzią SAT; gora=True: największe k z odpowiedzią SAT
    while lo < hi:
        mid = (lo + hi + (1 if gora else 0)) // 2
        w = pytanie(r, mid, gora, budzet)
        if w is None: pewne = False; w = False if not gora else False
        if gora: lo, hi = (mid, hi) if w else (lo, mid - 1)
        else: lo, hi = (lo, mid) if w else (mid + 1, hi)
    return lo, pewne
budzet = int(sys.argv[1]); rr = [int(a) for a in sys.argv[2:]]
for r in rr:
    t0 = time.time(); a, pa = szukaj(r, False, budzet); b, pb = szukaj(r, True, budzet)
    print(f"(4,5) r={r}: e_min {a}{'' if pa else ' (niepewne: przekroczony budżet)'}, e_max {b}{'' if pb else ' (niepewne)'}, czas {time.time()-t0:.0f}s", flush=True)

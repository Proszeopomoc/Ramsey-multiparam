# Autor: Claude, 22.12.2026. Dokładne progi pięciokąta P(s,t).
# P(s,t) = najmniejsze n, przy którym każdy graf na n wierzchołkach bez K_s i bez zbioru niezależnego K_t
# zawiera indukowany C5 (w Lean: Pentagon / HasPent, PentFreeBound s t n).
# SAT: zmienna x_ij = krawędź czerwona. Zakazy: czerwona K_s, niebieska K_t, każdy indukowany C5 (12 etykietowań cyklu na 5-zbiorze).
# Użycie: python3 prog.py s t n [plik.drat] [--glucose] [--cnf] [--bez-sb]  ->  SAT (świadek w graph6) albo UNSAT, opcjonalnie dowód DRAT.
import sys, itertools, time, json
from pysat.solvers import Cadical153, Glucose4

args = [a for a in sys.argv[1:] if not a.startswith('--')]
s, t, n = map(int, args[:3]); proof = args[3] if len(args) > 3 else None   # opcjonalnie: plik na dowód DRAT
var = {}
for i in range(n):
    for j in range(i+1, n): var[(i, j)] = len(var) + 1
X = lambda a, b: var[(min(a, b), max(a, b))]
cl = []
for Q in itertools.combinations(range(n), s): cl.append([-X(a, b) for a, b in itertools.combinations(Q, 2)])
for Q in itertools.combinations(range(n), t): cl.append([X(a, b) for a, b in itertools.combinations(Q, 2)])
for Q in itertools.combinations(range(n), 5):
    a0 = Q[0]
    for p in itertools.permutations(Q[1:]):
        if p[0] > p[3]: continue                       # cykl i jego odwrócenie liczymy raz: 12 cykli
        cyc = (a0,) + p
        e = {frozenset((cyc[k], cyc[(k+1) % 5])) for k in range(5)}
        cl.append([(-X(a, b) if frozenset((a, b)) in e else X(a, b)) for a, b in itertools.combinations(Q, 2)])
# łamanie symetrii (bezpieczne): wierzchołek 0 ma największy czerwony stopień nie jest wymagane; ustalamy tylko
# kolor jednej krawędzi przy s == t (zamiana kolorów zachowuje zakazy, bo dopełnienie C5 to C5).
SB = '--bez-sb' not in sys.argv
top = len(var)
if SB:
    # Codish, Miller, Prosser, Stuckey (IJCAI 2013): sb_l jest poprawne (każdy graf ma izomorficzne etykietowanie,
    # w którym dla wszystkich i<j wiersz i <=lex wiersz j po usunięciu kolumn i, j).
    for i in range(n):
        for j in range(i+1, n):
            a = [X(i, k) for k in range(n) if k not in (i, j)]; b = [X(j, k) for k in range(n) if k not in (i, j)]
            prev = None
            for ak, bk in zip(a, b):
                g = [] if prev is None else [-prev]
                cl.append(g + [-ak, bk])                      # przy równym prefiksie: a_k <= b_k
                top += 1; e = top                             # e: prefiks równy do k włącznie
                cl.append(g + [ak, bk, e]); cl.append(g + [-ak, -bk, e])
                prev = e
elif s == t and n >= 2: cl.append([X(0, 1)])
t0 = time.time()
if '--cnf' in sys.argv:
    open(f"p{s}{t}_n{n}.cnf","w").write(f"p cnf {top} {len(cl)}\n"+"".join(" ".join(map(str,c))+" 0\n" for c in cl))
S = Glucose4 if '--glucose' in sys.argv else Cadical153
sol = S(bootstrap_with=cl, with_proof=bool(proof))
res = sol.solve()
out = {"s": s, "t": t, "n": n, "zmiennych": len(var), "klauzul": len(cl), "czas_s": round(time.time()-t0, 2),
       "wynik": "SAT" if res else "UNSAT", "solver": S.__name__}
if res:
    m = set(l for l in sol.get_model() if l > 0)
    bits = [1 if X(i, j) in m else 0 for j in range(1, n) for i in range(j)]
    bits += [0] * (-len(bits) % 6)
    out["graph6"] = chr(n+63) + "".join(chr(63 + int("".join(map(str, bits[k:k+6])), 2)) for k in range(0, len(bits), 6))
elif proof:
    open(proof, "w").write("\n".join(sol.get_proof()) + "\n")
    out["dowod_drat"] = proof
print(json.dumps(out), flush=True)

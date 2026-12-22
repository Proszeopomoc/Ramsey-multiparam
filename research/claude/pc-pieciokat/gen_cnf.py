# Autor: Claude, 22.12.2026. Sam generator CNF z prog.py (bez pysat), do uruchomienia na PC.
# Daje bajt w bajt ten sam CNF co `prog.py s t n --cnf`. Użycie: python gen_cnf.py s t n [plik.cnf]
import sys, itertools, time, json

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
if True:
    open(args[3] if len(args) > 3 else f"p{s}{t}_n{n}.cnf","w",newline="\n").write(f"p cnf {top} {len(cl)}\n"+"".join(" ".join(map(str,c))+" 0\n" for c in cl))

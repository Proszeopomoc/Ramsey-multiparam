# Claude, 29.12.2026: „grafen” — kolorowania warstwowe. Wierzchołki: b warstw po m (Z_m działa obrotem w każdej warstwie
# jednocześnie) + a wierzchołków szczytowych (stałych). Kolor zależy tylko od (warstwa i, warstwa j, różnica mod m), a dla
# szczytu od (szczyt, warstwa). To bloki cykliczne (metoda rekordu R(4,8) ≥ 59 Exoo–Tatarevic). SAT (CaDiCaL przez PySAT):
# czy istnieje dobre (s,t)-kolorowanie takiej postaci? Klauzule: każda K_s czerwona / K_t niebieska zabroniona
# (wystarczą kliki zawierające wierzchołek 0 dowolnej warstwy lub szczyt — z symetrii Z_m).
import sys, itertools, time
from pysat.solvers import Cadical153
def zmienna(m, b, a):
    idx = {}
    def v(x, y):
        if x > y: x, y = y, x
        if x >= b * m and y >= b * m: key = ('ss', x, y)              # szczyt-szczyt
        elif y >= b * m: key = ('s', y, x // m)                     # szczyt y – warstwa x
        else:
            i, p = divmod(x, m); j, q = divmod(y, m); d = (q - p) % m
            if i == j: d = min(d, m - d); key = ('w', i, d)
            else: key = ('m', i, j, d)
        return idx.setdefault(key, len(idx) + 1)
    return v, idx
def sprawdz(s, t, m, b, a, limit):
    n = m * b + a; v, idx = zmienna(m, b, a); S = Cadical153(); start = time.time()
    rep = [i * m for i in range(b)] + list(range(b * m, n))   # reprezentanci orbit
    seen = set(); kl = 0
    for k, znak in ((s, -1), (t, 1)):
        for r in rep:
            for rest in itertools.combinations([u for u in range(n) if u != r], k - 1):
                C = tuple(sorted((r,) + rest))
                if C in seen and k == s and s == t: pass
                cl = sorted({znak * v(x, y) for x, y in itertools.combinations(C, 2)})
                cl = tuple(cl)
                if (k, cl) in seen: continue
                seen.add((k, cl)); S.add_clause(list(cl)); kl += 1
            if time.time() - start > limit: return n, len(idx), kl, 'PRZEKROCZONY CZAS (budowa)'
    # czerwone = zmienna prawdziwa: zakaz czerwonego K_s to klauzula z ujemnych literałów
    S.conf_budget(2 * 10 ** 8); w = S.solve_limited()
    if w is None: return n, len(idx), kl, 'NIEROZSTRZYGNIĘTE (budżet konfliktów)'
    if not w: return n, len(idx), kl, 'BRAK (UNSAT)'
    M = set(x for x in S.get_model() if x > 0); bits = []
    for y in range(1, n):
        for x in range(y): bits.append(1 if v(x, y) in M else 0)
    bits += [0] * (-len(bits) % 6); g = chr(63 + n) + ''.join(chr(63 + int(''.join(map(str, bits[i:i + 6])), 2)) for i in range(0, len(bits), 6))
    return n, len(idx), kl, 'ISTNIEJE g6=' + g
if __name__ == '__main__':
    for arg in sys.argv[1:]:
        s, t, m, b, a = map(int, arg.split(','))
        n, nv, kl, wyn = sprawdz(s, t, m, b, a, 3000)
        print(f"({s},{t}) n={n} = {b}×{m} + {a}: zmiennych {nv}, klauzul {kl}: {wyn}", flush=True)

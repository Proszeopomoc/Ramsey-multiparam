# Claude, 29.12.2026: punkt wyjścia metody wnęk: oszacowanie „wyżarzone” (pierwszy moment, kliki niezależne).
# log E ≈ max_p [C(n,2)·H(p) − C(n,s)p^C(s,2) − C(n,t)(1−p)^C(t,2)] (kliki niezależne, gęstość czerwieni p).
# Próg n₁: największe n z log E > 0. Porównanie z prawdziwym R−1: poprawka na korelacje = (R−1) − n₁.
from math import comb, log
def logE(n, s, t):   # max po gęstości p: m·H(p) − μ_p (w natach), krawędzie czerwone niezależnie z prawd. p
    m = comb(n, 2); best = -1e18
    for i in range(1, 200):
        p = i / 200; H = -(p * log(p) + (1 - p) * log(1 - p))
        best = max(best, m * H - comb(n, s) * p ** comb(s, 2) - comb(n, t) * (1 - p) ** comb(t, 2))
    return best
def n1(s, t):
    n = 2
    while logE(n + 1, s, t) > 0: n += 1
    return n
znane = {(3, 3): 6, (3, 4): 9, (3, 5): 14, (3, 6): 18, (3, 7): 23, (3, 8): 28, (3, 9): 36, (4, 4): 18, (4, 5): 25}
przedz = {(3, 10): (40, 41), (3, 11): (47, 50), (4, 6): (36, 40), (4, 7): (49, 58), (5, 5): (43, 46), (5, 6): (59, 85)}
print("para | n₁ (wyżarzone) | R−1 prawdziwe | poprawka (R−1) − n₁ | (R−1)/n₁")
for k, R in znane.items(): a = n1(*k); print(f"  {k} | {a} | {R-1} | {R-1-a} | {(R-1)/a:.3f}")
for k, (lo, hi) in przedz.items(): a = n1(*k); print(f"  {k} | {a} | {lo-1}–{hi-1} | {lo-1-a}–{hi-1-a} | {(lo-1)/a:.3f}–{(hi-1)/a:.3f}")

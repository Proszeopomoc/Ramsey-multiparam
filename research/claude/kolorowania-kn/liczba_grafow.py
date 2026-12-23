# Autor: Claude, 23.12.2026. Dokładna liczba grafów nieizomorficznych na n wierzchołkach (twierdzenie Pólyi,
# suma po podziałach n) oraz rozkład liczby dla n = 43 na czynniki (częściowy). Użycie: python3 liczba_grafow.py
from math import gcd, factorial
from fractions import Fraction
from sympy import factorint, isprime
def parts(n, m=None):
    if m is None: m = n
    if n == 0: yield []; return
    for k in range(min(n, m), 0, -1):
        for p in parts(n-k, k): yield [k]+p
def count(n):
    tot = Fraction(0)
    for p in parts(n):
        c = {}
        for x in p: c[x] = c.get(x, 0) + 1
        z = 1
        for k, m in c.items(): z *= k**m * factorial(m)
        e = sum(k//2 for k in p) + sum(gcd(a, b) for i, a in enumerate(p) for b in p[i+1:])
        tot += Fraction(2**e, z)
    assert tot.denominator == 1
    return tot.numerator
print("n=1..10:", [count(n) for n in range(1, 11)])   # OEIS A000088: 1,2,4,11,34,156,1044,12346,274668,12005168
N = count(43); print("n=43:", N, f"({len(str(N))} cyfr)")
f = factorint(N, limit=10**7); print("czynniki do 10^7:", {p: e for p, e in f.items() if p < 10**12})
C = N
for p, e in f.items():
    if p < 10**12: C //= p**e
print("reszta:", len(str(C)), "cyfr, pierwsza:", isprime(C))

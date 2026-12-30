# Claude, 30.12.2026: sąsiedztwa w znanym (5,5,42) jako grafy (4,5,d). Wypisuje każde czerwone sąsiedztwo (graf czerwonych
# krawędzi na czerwonych sąsiadach) i każde niebieskie (dopełnienie: graf niebieskich krawędzi na niebieskich sąsiadach, czyli
# też graf (4,5)), bez powtórzeń klas, z liczbą wystąpień. Wyjście: plik g6 klas i plik z licznikami.
# Użycie: python sasiedztwa55.py data/r55_42some.g6 klasy.g6 liczniki.txt
import sys, collections
import pynauty

def g6(line):
    b = [ord(c) - 63 for c in line.strip()]; n = b[0]; bits = []
    for x in b[1:]: bits += [(x >> (5 - i)) & 1 for i in range(6)]
    A = [0] * n; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: A[i] |= 1 << j; A[j] |= 1 << i
            k += 1
    return n, A

def do_g6(n, A):
    bits = [(A[i] >> j) & 1 for j in range(1, n) for i in range(j)]
    bits += [0] * (-len(bits) % 6)
    return chr(63 + n) + "".join(chr(63 + int("".join(map(str, bits[k:k + 6])), 2)) for k in range(0, len(bits), 6))

def podgraf(A, idx):
    pos = {u: k for k, u in enumerate(idx)}; B = [0] * len(idx)
    for u in idx:
        for w in idx:
            if w != u and A[u] >> w & 1: B[pos[u]] |= 1 << pos[w]
    return B

klasy = {}; licz = collections.Counter(); strona = collections.Counter()
for l in open(sys.argv[1]):
    if not l.strip(): continue
    n, A = g6(l); full = (1 << n) - 1
    C = [(full ^ A[i]) & ~(1 << i) for i in range(n)]
    for kolor, M in (("czerwone", A), ("niebieskie", C)):
        for v in range(n):
            idx = [u for u in range(n) if M[v] >> u & 1]
            B = podgraf(M, idx); m = len(idx)
            c = pynauty.certificate(pynauty.Graph(m, adjacency_dict={i: [j for j in range(m) if B[i] >> j & 1] for i in range(m)}))
            if c not in klasy: klasy[c] = do_g6(m, B)
            licz[c] += 1; strona[(kolor, m)] += 1
with open(sys.argv[2], "w") as f:
    for c, s in klasy.items(): f.write(s + "\n")
with open(sys.argv[3], "w") as f:
    for c, s in klasy.items(): f.write(f"{s} {licz[c]}\n")
print("sąsiedztw (strona, d) → ile:", dict(sorted(strona.items())))
print("różnych klas grafów (4,5,d):", len(klasy), "| według d:", dict(sorted(collections.Counter(ord(s[0]) - 63 for s in klasy.values()).items())))

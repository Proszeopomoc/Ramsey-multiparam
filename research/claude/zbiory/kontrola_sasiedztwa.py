# Claude, 31.12.2026: kontrola generatora sklejanie24.py — czerwone sąsiedztwo wierzchołka stopnia d w pierwszym grafie (5,5,42).
import sys
def g6(line):
    b = [ord(c) - 63 for c in line.strip()]; n = b[0]; bits = []
    for x in b[1:]: bits += [(x >> (5 - i)) & 1 for i in range(6)]
    M = [[0] * n for _ in range(n)]; k = 0
    for j in range(1, n):
        for i in range(j):
            M[i][j] = M[j][i] = bits[k]; k += 1
    return n, M
def do_g6(n, M):
    bits = [M[i][j] for j in range(1, n) for i in range(j)]; bits += [0] * (-len(bits) % 6)
    return chr(63 + n) + "".join(chr(63 + int("".join(map(str, bits[k:k + 6])), 2)) for k in range(0, len(bits), 6))
if __name__ == "__main__":
  n, M = g6(open(sys.argv[1]).readline()); d = int(sys.argv[2])
  v = next(u for u in range(n) if sum(M[u]) == d)
  R = [u for u in range(n) if M[v][u]]
  print(do_g6(d, [[M[a][b] for b in R] for a in R]))

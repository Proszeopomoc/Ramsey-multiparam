# Dane do RamseyCore/Ext656.lean (Claude, 28.12.2026).
# kat.txt: 656 grafów (5,5,42) w graph6: 328 klas z data/r55_42some.g6 (gałąź claude/krzywa-przezycia), potem ich dopełnienia.
# dowody.lrat: dla każdego grafu dowód LRAT (CaDiCaL), że nie da się dodać wierzchołka bez jednokolorowej K5;
# dowody rozdzielone linią "@". Klauzule w tej samej kolejności co `extCNF` w Lean: czwórki a<b<c<d leksykograficznie,
# czerwona K4 -> (¬a ∨ ¬b ∨ ¬c ∨ ¬d), niebieska K4 -> (a ∨ b ∨ c ∨ d); zmienna i = kolor krawędzi (nowy, i), prawda = czerwony.
# Użycie: python3 gen.py r55_42some.g6 ścieżka_do_cadical
import sys, itertools, subprocess, os, tempfile
src, cad = sys.argv[1], sys.argv[2]
def dec(l):
    n = ord(l[0]) - 63; bits = []
    for ch in l[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    A = [[0]*n for _ in range(n)]; k = 0
    for j in range(1, n):
        for i in range(j): A[i][j] = A[j][i] = bits[k]; k += 1
    return n, A
def enc(n, A):
    bits = [A[i][j] for j in range(1, n) for i in range(j)]
    bits += [0] * (-len(bits) % 6)
    return chr(63 + n) + ''.join(chr(63 + int(''.join(map(str, bits[i:i+6])), 2)) for i in range(0, len(bits), 6))
L = [l.strip() for l in open(src) if l.strip()]
G = [dec(l) for l in L]
G += [(n, [[1 - A[i][j] if i != j else 0 for j in range(n)] for i in range(n)]) for n, A in G]
kat = [enc(n, A) for n, A in G]
assert all(dec(s)[1] == A for s, (n, A) in zip(kat, G))
open('kat.txt', 'w').write('\n'.join(kat) + '\n')
out = []
with tempfile.TemporaryDirectory() as d:
    for k, (n, A) in enumerate(G):
        cl = []
        for S in itertools.combinations(range(n), 4):
            cs = [A[a][b] for a, b in itertools.combinations(S, 2)]
            if all(cs): cl.append([-(x + 1) for x in S])
            elif not any(cs): cl.append([x + 1 for x in S])
        f = os.path.join(d, 'g.cnf'); p = os.path.join(d, 'g.lrat')
        open(f, 'w').write(f"p cnf {n} {len(cl)}\n" + ''.join(' '.join(map(str, c)) + ' 0\n' for c in cl))
        r = subprocess.run([cad, '-q', f, '--lrat=true', '--no-binary', p], capture_output=True, text=True)
        assert r.returncode == 20, (k, r.stdout)
        out.append(open(p).read().strip())
open('dowody.lrat', 'w').write('\n@\n'.join(out))
print('grafów', len(kat), 'bajtów dowodów', sum(map(len, out)))

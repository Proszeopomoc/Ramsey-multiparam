# Claude, 30.12.2026: dane do RamseyCore/Energia2.lean. Dla grafu k katalogu (kat.txt z r55ext) formuła „najwyżej jedna zła K5
# przez nowy wierzchołek” w zmiennych Lean (DIMACS = Lean + 1):
#   x_i = i (i < 42, kolor krawędzi do nowego wierzchołka), r_q = 42 + code(q), code(a,b,c,d) = ((a*42+b)*42+c)*42+d,
#   b_l = 42 + 3111696 + l (l < 22).
# Dla każdej czwórki a<b<c<d (porządek leksykograficzny, jak `quads` w Lean) jednobarwnej w G: klauzula C_q ∨ r_q,
# potem 22 klauzule (¬r_q ∨ ±b_l) (znak = bit l kodu). Dowody LRAT (CaDiCaL) rozdzielone linią "@".
# Użycie: python3 gen.py kat.txt cadical od do > plik
import sys, itertools, subprocess, os, tempfile
kat = [l.strip() for l in open(sys.argv[1]) if l.strip()]; cad = sys.argv[2]; od, do = int(sys.argv[3]), int(sys.argv[4])
def dec(s):
    n = ord(s[0]) - 63; bits = []
    for ch in s[1:]: v = ord(ch) - 63; bits += [(v >> q) & 1 for q in range(5, -1, -1)]
    A = [[0]*n for _ in range(n)]; k = 0
    for j in range(1, n):
        for i in range(j): A[i][j] = A[j][i] = bits[k]; k += 1
    return A
NV = 42 + 3111696 + 22
out = []
with tempfile.TemporaryDirectory() as d:
    for k in range(od, do):
        A = dec(kat[k]); cl = []
        for S in itertools.combinations(range(42), 4):
            cs = [A[a][b] for a, b in itertools.combinations(S, 2)]
            if all(cs) or not any(cs):
                pol = 1 if not any(cs) else 0          # niebieska K4: (a∨b∨c∨d); czerwona: (¬a∨…)
                a, b, c, e = S; code = ((a * 42 + b) * 42 + c) * 42 + e; r = 42 + code + 1
                cl.append([(x + 1) if pol else -(x + 1) for x in S] + [r])
                for l in range(22): cl.append([-r, (42 + 3111696 + l + 1) if (code >> l) & 1 else -(42 + 3111696 + l + 1)])
        f = os.path.join(d, 'g.cnf'); p = os.path.join(d, 'g.lrat')
        open(f, 'w').write(f"p cnf {NV} {len(cl)}\n" + ''.join(' '.join(map(str, c)) + ' 0\n' for c in cl))
        rr = subprocess.run([cad, '-q', '--plain', f, '--lrat=true', '--no-binary', p], capture_output=True, text=True)
        assert rr.returncode == 20, (k, rr.stdout)
        out.append(open(p).read().strip())
        print(k, len(out[-1]), file=sys.stderr, flush=True)
sys.stdout.write('\n@\n'.join(out))

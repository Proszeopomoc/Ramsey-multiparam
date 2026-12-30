# Claude, 30.12.2026: fazy sąsiedztw (4,5,d) znanego (5,5,42): dla każdego d — klasy, wystąpienia, lód (klasy i wystąpienia), gwiazdki.
import sys, collections
klasy = [l.split() for l in open(sys.argv[1]) if l.strip()]
gw = {}
for l in open(sys.argv[2]):
    if l.startswith("G "): _, i, L1, g = l.split(); gw[int(i)] = (int(L1), int(g))
D = collections.defaultdict(lambda: [0, 0, 0, 0, collections.Counter()])
for i, (s, c) in enumerate(klasy):
    d = ord(s[0]) - 63; m = d * (d - 1) // 2; L1, g = gw[i]; z = D[d]
    z[0] += 1; z[1] += int(c)
    if g < m: z[2] += 1; z[3] += int(c)
    z[4][m - g] += 1
for d in sorted(D):
    z = D[d]
    print(f"d = {d}: klas {z[0]}, wystąpień {z[1]} | lód: klas {z[2]} ({z[2] / z[0]:.4f}), wystąpień {z[3]} ({z[3] / z[1]:.4f}) | "
          f"krawędzi zamrożonych (ile → klas): {dict(sorted(z[4].items())[:12])}")

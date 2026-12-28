# Dopisuje łamanie symetrii do CNF z gen24: wiersze sąsiedztwa wierzchołków N_b (24..40) z N_r (0..23)
# uporządkowane leksykograficznie nierosnąco (permutacja wierzchołków N_b zachowuje wszystkie więzy).
import sys
src = open(sys.argv[1]).read().split('\n', 1)
nv, ncl = map(int, src[0].split()[2:])
var = {}; k = 0
for j in range(24, 41):
    for i in range(j): k += 1; var[(i, j)] = k
cl = []
for r in range(24, 40):
    a = [var[(c, r)] for c in range(24)]; b = [var[(c, r + 1)] for c in range(24)]
    e = [None] * 25
    for t in range(25): nv += 1; e[t] = nv
    cl.append([e[0]])
    for t in range(24):
        cl.append([-e[t], a[t], -b[t]])
        cl.append([-e[t], -a[t], -b[t], e[t + 1]])
        cl.append([-e[t], a[t], b[t], e[t + 1]])
sys.stdout.write(f"p cnf {nv} {ncl + len(cl)}\n" + src[1] + ''.join(' '.join(map(str, c)) + ' 0\n' for c in cl))

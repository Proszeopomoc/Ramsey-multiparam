# Claude, 31.12.2026: łączy wiersze "S stopien graf kolor v" z wynikami tau_k4 (n tau beta liczbaK4) i podsumowuje według |B|.
import sys, collections
S = [l.split() for l in open(sys.argv[1]) if l.startswith('S ')]
T = [l.split() for l in open(sys.argv[2])]
assert len(S) == len(T), (len(S), len(T))
po = collections.defaultdict(collections.Counter); k4 = collections.defaultdict(list)
for s, t in zip(S, T):
    n, tau, beta, nk = map(int, t); po[n][beta] += 1; k4[n].append(nk)
print("|B|  stopien  wierzch.  beta(B) = najwiekszy podzbior B bez czerwonej K4 -> ile   (granica R(4,4)-1 = 17)   srednio K4 w B")
for n in sorted(po):
    print(f"{n:3d}  {41-n:6d}  {sum(po[n].values()):8d}  {dict(sorted(po[n].items()))}   max beta = {max(po[n])}, zapas 17-max = {17-max(po[n])}   {sum(k4[n])/len(k4[n]):.1f}")

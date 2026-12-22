# Autor: Claude, 22.12.2026. Audyt kodowania z prog.py bez łamania symetrii (--bez-sb), niezależnie od SAT.
# Sprawdza, że klauzule zakazują DOKŁADNIE: czerwonej K_s, niebieskiej K_t i indukowanego C5 (każdego z 12 na 5-zbiorze).
# Użycie: python3 audyt_kodowania.py s t n
import sys, itertools, subprocess, os, collections
s, t, n = map(int, sys.argv[1:4])
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'prog.py')).read().split("S = Glucose4")[0]
sys.argv = ['prog.py', str(s), str(t), str(n), '--bez-sb']; exec(src)
inv = {v: e for e, v in var.items()}
kl = collections.Counter(); bad = 0
for c in cl:
    if s == t and len(c) == 1: kl['kolor 01'] += 1; continue   # łamanie symetrii kolorów, tylko bez sb
    ed = [inv[abs(l)] for l in c]; V = sorted({x for e in ed for x in e})
    full = {(a, b) for a, b in itertools.combinations(V, 2)}
    if set(ed) != full or len(ed) != len(full): bad += 1; continue  # klauzula musi obejmować wszystkie pary zbioru
    red = {e for e, l in zip(ed, c) if l < 0}                      # zakazany wzór: krawędzie z literałem ujemnym są czerwone
    if len(V) == s and len(red) == len(full): kl['K_s czerwona'] += 1
    elif len(V) == t and not red: kl['K_t niebieska'] += 1
    elif len(V) == 5 and len(red) == 5 and all(sum(x in e for e in red) == 2 for x in V): kl['C5'] += 1
    else: bad += 1
from math import comb
oczek = {'K_s czerwona': comb(n, s), 'K_t niebieska': comb(n, t), 'C5': 12 * comb(n, 5)}
print(dict(kl), "niepoprawnych:", bad, "oczekiwane:", oczek)
ok = bad == 0 and len(set(map(frozenset, cl))) == len(cl) and all(kl[k] == v for k, v in oczek.items())
print("KODOWANIE OK" if ok else "KODOWANIE BLAD")

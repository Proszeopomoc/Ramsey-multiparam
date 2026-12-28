# Claude, 28.12.2026: test "wzoru szkła" (próg Kauzmanna): czy brzeg R-1 leży tam, gdzie entropia konfiguracyjna s(n) = 0?
# Dane: dokładne s(n) z przebiegu Actions 52335859189 (entropia.py, pełne warstwy McKaya) oraz s na brzegu z brzeg.py.
import re, sys
txt = open(sys.argv[1]).read()
war = {}
for m in re.finditer(r"\((\d),(\d)\) n=(\d+): .*?konfiguracyjna ([+-]\d\.\d+) bit", txt):
    war.setdefault((int(m[1]), int(m[2])), {})[int(m[3])] = float(m[4])
R = {(3, 4): 9, (3, 5): 14, (3, 6): 18, (4, 4): 18}
def zero(s):  # miejsce zerowe s(n) przez interpolację liniową między ostatnią warstwą s>0 a pierwszą s<=0, albo ekstrapolacja
    ns = sorted(s)
    for a, b in zip(ns, ns[1:]):
        if s[a] > 0 >= s[b]: return a + s[a] / (s[a] - s[b])
    a, b = ns[-2], ns[-1]; return b + s[b] / (s[a] - s[b])
print("A. Pełne dane: zero s(n) a prawdziwe R")
for k, s in war.items():
    z = zero(s); print(f"  {k}: s(n)=0 przy n* = {z:.2f};  R-1 = {R[k]-1};  R - n* = {R[k]-z:+.2f}")
print("B. Na ślepo: znamy tylko warstwy n <= R-1-m, ekstrapolujemy liniowo z dwóch ostatnich")
for m in (1, 2, 3):
    out = []
    for k, s in war.items():
        t = {n: v for n, v in s.items() if n <= R[k] - 1 - m}
        out.append(f"{k}: przewidziane R-n* = {R[k]-zero(t):+.2f}")
    print(f"  m={m}: " + "; ".join(out))
print("C. Entropia na samym brzegu R-1 (brzeg.py): (3,4) -0.043, (3,5) -0.073, (3,6) +0.014, (3,7) +0.032,")
print("   (3,8) +0.054, (3,9) -0.013, (4,4) -0.052, (4,5) +0.067; (5,5,42) katalog +0.0105 (dolne oszacowanie).")

# Autor: Claude, 22.12.2026. Wynik CaDiCaL (linie s/v) -> graph6 i niezależne sprawdzenie zwykłym przeglądem.
# Użycie: python dekoduj.py s t n wynik.txt
import sys, os, subprocess
s, t, n = map(int, sys.argv[1:4]); txt = open(sys.argv[4]).read().split("\n")
st = [l for l in txt if l.startswith("s ")]
if not st: print("brak wyniku"); sys.exit(1)
print(st[0])
if "UNSAT" in st[0]: sys.exit(0)
lits = {int(x) for l in txt if l.startswith("v ") for x in l[2:].split()}
var = {}
for i in range(n):
    for j in range(i+1, n): var[(i, j)] = len(var) + 1
bits = [1 if var[(i, j)] in lits else 0 for j in range(1, n) for i in range(j)]
bits += [0] * (-len(bits) % 6)
g = chr(n+63) + "".join(chr(63 + int("".join(map(str, bits[k:k+6])), 2)) for k in range(0, len(bits), 6))
print("graph6", g)
spr = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pieciokat-prog", "sprawdz.py")
print(subprocess.run([sys.executable, spr, str(s), str(t), g], capture_output=True, text=True).stdout.strip())

# Autor: Claude, 24.12.2026. Czy wewnątrz jednej grupy cechy przewidują liczbę przedłużeń? (Spearman)
# Użycie: python3 korelacja.py plik ile s t [C5]
import sys, random, subprocess, numpy as np
from scipy.stats import spearmanr
sys.argv += [] ; f, ile, s, t = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]; c5 = sys.argv[5] if len(sys.argv) > 5 else "0"
exec(open('cechy.py').read().split("fa, fb, ile")[0])
random.seed(3); L = list(dict.fromkeys(l.split()[0] for l in open(f) if l.strip())); random.shuffle(L); L = L[:ile]
out = subprocess.run(['/tmp/roz', s, t, '100000000', c5], input='\n'.join(L) + '\n', capture_output=True, text=True).stdout.split()
ext = [int(x.lstrip('>')) for x in out]
C = [cechy(dec(g)) for g in L]
print(f"{f}: {len(L)} grafów, przedłużeń: mediana {int(np.median(ext))}, zero: {sum(e == 0 for e in ext)}")
for k in ("odch_stopni", "trojkaty_mono", "K4_mono", "lambda_min", "lambda_max"):
    r, p = spearmanr([c[k] for c in C], ext); print(f"  {k:14s} rho = {r:+.3f}  (p = {p:.1e})")

# Claude, 29.12.2026: ładunek i namagnesowanie struktury. Wierzchołek v: luz czerwony a_v = R(s-1,t)-1 - deg_cz(v),
# luz niebieski b_v = R(s,t-1)-1 - deg_nb(v). a_v + b_v = w (stałe w warstwie). Ładunek/spin q_v = (b_v - a_v)/2:
# > 0 gdy wierzchołek bliżej nasycenia czerwieni. Namagnesowanie M = średnie q_v; „lokalne momenty” = rozrzut q_v.
# Dla (5,5): związek M z polaryzacją piezo d i ze skupiskami-domenami (z ferro.py).
import sys, gzip, random, numpy as np
exec(open('research/claude/audyt/ferro.py').read().split('L = [l.strip()')[0])
RR = {(2, 3): 3, (2, 4): 4, (2, 5): 5, (2, 6): 6, (2, 7): 7, (2, 8): 8, (2, 9): 9, (3, 3): 6, (3, 4): 9, (3, 5): 14, (3, 6): 18,
      (3, 7): 23, (3, 8): 28, (4, 4): 18, (4, 5): 25, (4, 3): 9, (5, 4): 25, (4, 6): 36}
def ladunki(A, s, t):
    n = len(A); dc = A.sum(1); dn = n - 1 - dc
    a = RR[(s - 1, t)] - 1 - dc; b = RR[(s, t - 1)] - 1 - dn; return (b - a) / 2.0
rng = random.Random(9); D = sys.argv[1]
print("rodzina (faza) | grafów | M śr. | |M| śr. | udział M>0 / M=0 / M<0 | rozrzut lokalnych q (śr. odch.) | zakres q")
for nm, f, s, t, faza in [('(3,5)', 'r35_13.g6', 3, 5, 'kryształ'), ('(3,6)', 'r36_17.g6', 3, 6, 'pośredni'), ('(3,7)', 'r37_22.g6', 3, 7, 'szkło'),
                          ('(3,8)', 'r38_27.g6.gz', 3, 8, 'szkło'), ('(4,4)', 'r44_17.g6', 4, 4, 'kryształ'), ('(4,5)', 'r45_24.g6.gz', 4, 5, 'szkło'),
                          ('(5,5)*', 'r55_42some.g6', 5, 5, 'szkło')]:
    L = [l.strip() for l in (gzip.open if f.endswith('.gz') else open)(f'{D}/{f}', 'rt') if l.strip()]
    if len(L) > 3000: L = rng.sample(L, 3000)
    Ms, sd, lo, hi = [], [], 99, -99
    for l in L:
        A = g6(l); q = ladunki(A, s, t); Ms.append(q.mean()); sd.append(q.std()); lo = min(lo, q.min()); hi = max(hi, q.max())
        if s == t:   # dla przekątnej także dopełnienie (bliźniak lustrzany)
            q2 = ladunki(1 - A - np.eye(len(A), dtype=A.dtype), s, t); Ms.append(q2.mean()); sd.append(q2.std())
    Ms = np.array(Ms)
    print(f"{nm} ({faza}) | {len(Ms)} | {Ms.mean():+.3f} | {np.abs(Ms).mean():.3f} | {100*np.mean(Ms>1e-9):.0f}% / {100*np.mean(np.abs(Ms)<1e-9):.0f}% / {100*np.mean(Ms<-1e-9):.0f}% | {np.mean(sd):.3f} | {lo:+.1f}..{hi:+.1f}", flush=True)
# (5,5): domeny magnetyczne a domeny piezo
L = [l.strip() for l in open(f'{D}/r55_42some.g6') if l.strip()]
G = []
for l in L: A = g6(l); G.append(A); G.append(1 - A - np.eye(len(A), dtype=np.int64))
M = np.array([ladunki(A, 5, 5).mean() for A in G]); Dp = np.array([piezo(A) for A in G])
print(f"\n(5,5): korelacja namagnesowania M z polaryzacją piezo d: {np.corrcoef(M, Dp)[0,1]:+.3f}")
print(f"       zgodność znaków M i d: {100*np.mean(np.sign(M) == np.sign(Dp)):.1f}% (M = 0 u {int(np.sum(np.abs(M) < 1e-9))} klas)")
print(f"       liczba czerwonych krawędzi: od {min(int(A.sum()//2) for A in G)} do {max(int(A.sum()//2) for A in G)} (połowa = 430.5)")

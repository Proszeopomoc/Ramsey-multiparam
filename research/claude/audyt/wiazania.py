# Claude, 29.12.2026: energia wiązania = ładunek c(s,t) = R(s-1,t) + R(s,t-1) - R(s,t) (defekt masy rekurencji),
# baza R(2,t) = t. Wzór typu Weizsäckera: c ≈ a0 + a1·V + a2·S + a3·A + a4·P, V = R(s-1,t)+R(s,t-1) ("objętość"),
# S = V^(2/3) ("powierzchnia"), A = (s-t)^2 ("asymetria"), P = [oba R atomów parzyste] (parzystość; twierdzenie: P ⇒ c ≥ 1).
# Dane: wszystkie dokładnie znane R. Test zostaw-jeden; przewidywanie c(5,5) (R(5,5) = 50 - c).
import itertools, numpy as np
R = {(2, t): t for t in range(2, 12)}
for t, v in zip(range(3, 10), [6, 9, 14, 18, 23, 28, 36]): R[(3, t)] = v
R[(4, 4)] = 18; R[(4, 5)] = 25
for (a, b), v in list(R.items()): R[(b, a)] = v
rows = []
for (s, t), v in sorted(R.items()):
    if s < 3 or s > t or (s - 1, t) not in R or (s, t - 1) not in R: continue
    a, b = R[(s - 1, t)], R[(s, t - 1)]; c = a + b - v
    rows.append(dict(st=(s, t), c=c, V=a + b, S=(a + b) ** (2 / 3), A=(s - t) ** 2, P=int(a % 2 == 0 and b % 2 == 0), R=v))
print("para | R | atomy R(s-1,t), R(s,t-1) | c (energia wiązania) | c/R | parzystość P")
for r in rows: print(f"  {r['st']} | {r['R']} | {r['V']} | {r['c']} | {r['c']/r['R']:.3f} | {r['P']}")
T = dict(V=50, S=50 ** (2 / 3), A=0, P=0)   # (5,5): atomy R(4,5) = 25 dwa razy
print("\nmodel | błąd zostaw-jeden (śr. |Δc|) | c(5,5) | R(5,5) = 50 - c")
for k in (1, 2, 3):
    for F in itertools.combinations(['V', 'S', 'A', 'P'], k):
        X = lambda r: [1] + [r[f] for f in F]; e = []
        for i in range(len(rows)):
            tr = rows[:i] + rows[i + 1:]; b, *_ = np.linalg.lstsq(np.array([X(r) for r in tr]), np.array([r['c'] for r in tr]), rcond=None)
            e.append(abs(np.dot(b, X(rows[i])) - rows[i]['c']))
        b, *_ = np.linalg.lstsq(np.array([X(r) for r in rows]), np.array([r['c'] for r in rows]), rcond=None)
        c55 = float(np.dot(b, X(T))); print(f"  {'+'.join(F):8s} | {np.mean(e):.2f} | {c55:.2f} | {50 - c55:.1f}")
print(f"\nodniesienie: zgadywanie średniej c daje błąd {np.mean([abs(r['c'] - np.mean([q['c'] for q in rows])) for r in rows]):.2f}")

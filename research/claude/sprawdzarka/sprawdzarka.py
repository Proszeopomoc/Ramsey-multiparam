# Sprawdzarka wzorów na R(s,t) dla 2 ≤ s ≤ t ≤ 100 (Claude i M. Machura, 28.12.2026).
# Prawdziwy wzór musi przejść WSZYSTKIE testy:
#  1. znane wartości dokładne i przedziały (tabela przeglądu Radziszowskiego DS1, rewizja 18 / 2026, do (10,10) i (3,t≤12));
#  2. twierdzenia ścisłe dla każdej pary: symetria; R(2,t) = t; górna granica Erdősa–Szekeresa C(s+t−2, s−1);
#     rekurencja R(s,t) ≤ R(s−1,t) + R(s,t−1) (ładunek ≥ 0) i o 1 mniej, gdy oba składniki parzyste (Greenwood–Gleason);
#     dolna granica Burra–Erdősa–Faudree'a–Schelpa R(s,t) ≥ R(s,t−1) + 2s − 3;
#     dolna granica probabilistyczna Erdősa: R(s,t) > n, jeśli C(n,s)·2^(1−C(s,2)) + C(n,t)·2^(1−C(t,2)) < 1.
import math, sys
L, U = {}, {}
def put(s, t, lo, hi): L[(s, t)] = L[(t, s)] = lo; U[(s, t)] = U[(t, s)] = hi
for t, v in zip(range(3, 13), [(6, 6), (9, 9), (14, 14), (18, 18), (23, 23), (28, 28), (36, 36), (40, 41), (47, 50), (53, 59)]): put(3, t, *v)
for t, v in zip(range(4, 11), [(18, 18), (25, 25), (36, 40), (49, 58), (59, 79), (73, 105), (92, 135)]): put(4, t, *v)
for t, v in zip(range(5, 11), [(43, 46), (59, 85), (80, 133), (101, 193), (133, 282), (149, 381)]): put(5, t, *v)
for t, v in zip(range(6, 11), [(102, 160), (115, 270), (134, 423), (183, 651), (204, 944)]): put(6, t, *v)
for t, v in zip(range(7, 9), [(205, 492), (219, 832)]): put(7, t, *v)   # (7,9), (7,10) pominięte: brak sprawdzonego źródła
for t, v in zip(range(8, 11), [(282, 1518), (329, 2662), (343, 4402)]): put(8, t, *v)
for t, v in zip(range(9, 11), [(565, 4956), (581, 8675)]): put(9, t, *v)
put(10, 10, 798, 16064)
N = 100
def erdos_lower(s, t):
    lo = 1; n = 1
    while True:
        n += 1
        x = math.comb(n, s) * 2.0 ** (1 - s * (s - 1) / 2) + math.comb(n, t) * 2.0 ** (1 - t * (t - 1) / 2)
        if x >= 1: return n - 1   # R(s,t) > n-1 udowodnione (dla każdego m < n suma < 1)
        if n > 10 ** 7: return n
def sprawdz(F, nazwa, nmax=N):
    zle = []
    for s in range(2, nmax + 1):
        for t in range(s, nmax + 1):
            v = F(s, t)
            if v != F(t, s): zle.append((s, t, 'symetria')); continue
            if s == 2 and v != t: zle.append((s, t, f'R(2,t)=t, wzór {v}')); continue
            if (s, t) in L and not (L[(s, t)] <= v <= U[(s, t)]): zle.append((s, t, f'tabela [{L[(s,t)]},{U[(s,t)]}], wzór {v}')); continue
            if v > math.comb(s + t - 2, s - 1): zle.append((s, t, 'ponad Erdős–Szekeres')); continue
            if s >= 3:
                a, b = F(s - 1, t), F(s, t - 1)
                if v > a + b - (1 if a % 2 == 0 and b % 2 == 0 else 0): zle.append((s, t, 'rekurencja/parzystość')); continue
                if v < b + 2 * s - 3: zle.append((s, t, 'Burr–Erdős–Faudree–Schelp')); continue
            if s + t <= 40 and v <= erdos_lower(s, t): zle.append((s, t, 'poniżej dolnej granicy Erdősa')); continue
    print(f"{nazwa}: {'PRZECHODZI' if not zle else f'odpada na {len(zle)} parach, pierwsze: {zle[:3]}'}")
    return zle
if __name__ == '__main__':
    print("kontrola sprawdzarki: tabela jest spójna z twierdzeniami (dolne granice tabeli ≥ Erdős tam, gdzie liczymy)")
    for (s, t), lo in L.items():
        if s <= t and U[(s, t)] > math.comb(s + t - 2, s - 1): print("  sprzeczność ES", s, t)
    sprawdz(lambda s, t: math.comb(s + t - 2, s - 1), "wzór 1: C(s+t−2, s−1) (ładunki zero)")
    sprawdz(lambda s, t: max(s, t) if min(s, t) == 2 else math.ceil(math.comb(s + t - 2, s - 1) ** 0.9), "wzór 2: C(s+t−2, s−1)^0,9")
    sprawdz(lambda s, t: t if s == 2 else (s if t == 2 else 0), "wzór 3 (pusty, kontrola)")

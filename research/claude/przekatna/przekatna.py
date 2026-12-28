# Przekątna R(n,n) (Claude, 28.12.2026): ile z granicy Erdősa–Szekeresa C(2n-2,n-1) „zjadają” ładunki,
# test wklęsłości log R(n,n) i zamrożenie grafu Paleya P101 (świadek R(6,6) >= 102).
# Granice: tabela z Wikipedii (wg przeglądu Radziszowskiego DS1), odczyt 2026.
import math, itertools
D = {2: (2, 2), 3: (6, 6), 4: (18, 18), 5: (43, 46), 6: (102, 160), 7: (205, 492), 8: (282, 1518), 9: (565, 4956), 10: (798, 16064)}
for n, (lo, hi) in D.items():
    b = math.comb(2 * n - 2, n - 1)
    print(f"R({n},{n}) ∈ [{lo},{hi}], C(2n-2,n-1) = {b}, ładunki zjadają {100*(1-hi/b):.1f}%–{100*(1-lo/b):.1f}%")
print("ilorazy R(n,n)/R(n-1,n-1): 2→3: 3, 3→4: 3, 4→5:", f"{43/18:.3f}–{46/18:.3f}")
print("wklęsłość log R ⇒ R(6,6) ≤ R(5,5)²/R(4,4):", {r: round(r * r / 18, 2) for r in (43, 44, 45, 46)})
print("R(6,6) ≥ 102 i wklęsłość ⇒ R(5,5) ≥", round(math.sqrt(102 * 18), 3))
row = [6, 9, 14, 18, 23, 28, 36]
print("kontrola: wiersz R(3,t), t=3..9, ilorazy", [round(row[i + 1] / row[i], 3) for i in range(len(row) - 1)], "(nie maleją monotonicznie)")
p = 101; Q = {(x * x) % p for x in range(1, p)}
red = lambda a, b: ((a - b) % p) in Q
def k4(S, col):
    return any(all(red(x, y) == col for x, y in itertools.combinations(c, 2)) for c in itertools.combinations(S, 4))
nr = next(x for x in range(1, p) if x not in Q)
cb = [x for x in range(2, p) if not red(0, x) and not red(1, x)]
cr = [x for x in range(1, p) if x != nr and red(0, x) and red(nr, x)]
print(f"P101 (krawędzie przechodnie, samodopełniający): zmiana czerwonej krawędzi tworzy niebieską K6: {k4(cb, False)}; "
      f"zmiana niebieskiej tworzy czerwoną K6: {k4(cr, True)} ⇒ P101 jest rozwiązaniem izolowanym")

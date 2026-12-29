# Krawędzie miękkie: twierdzenie i pomiar (Claude, 29.12.2026)

## Twierdzenie (Lean, `lean/RamseyCore/Miekkie.lean`, gałąź claude/lean-pieciokaty, CI zielone)
Niech c będzie dobrym (S,T)-kolorowaniem zbioru V (brak czerwonej K_S i niebieskiej K_T), uv krawędź czerwona,
W = wspólne niebieskie sąsiedztwo u i v.
- `twarda_z_kliki`: niebieska K_{T−2} w W ⇒ po przełożeniu uv jest niebieska K_T.
- `klika_z_twardej`: po przełożeniu jest niebieska K_T ⇒ w W jest niebieska K_{T−2}.
- `miekka_iff`: **uv jest miękka ⇔ W nie ma niebieskiej K_{T−2}**, tzn. W jest dobrym kolorowaniem rodziny wewnętrznej (S, T−2).
- `twarda_z_ramseya`: jeśli R(S, T−2) ≤ m i |W| ≥ m, to uv jest twarda.
Dla krawędzi niebieskich to samo przez zamianę kolorów, z rodziną wewnętrzną (S−2, T). Dla (5,5): czerwona krawędź jest
miękka ⇔ jej wspólne niebieskie sąsiedztwo nie ma niebieskiego trójkąta; ma ono wtedy najwyżej R(5,3) − 1 = 13 wierzchołków.

## Sprawdzenie i pomiar (`miekkie.py`, przebieg Actions 52523677975, wynik `wynik_52523677975.txt`)
- Kryterium z sąsiedztwa porównane z bezpośrednim przełożeniem na losowej próbce krawędzi wszystkich warstw: **zgodne w 100%**
  (np. (5,5,42): 5287/5287, (3,8): 2090/2090).
- Wypełnienie wewnętrzne κ = |W| / R_wewn: monotoniczne w każdej rodzinie, ale **nie skleja rodzin** (błąd/rozrzut 0.575,
  a φ w zmiennej x: 0.259). Odwrócenie κ(x) trafia (3,7), (3,8), (3,9), myli (4,5) (31 zamiast 25), a dla (5,5) daje 49:
  średnie κ nie jest uniwersalne (w (3,t) dominują krawędzie niebieskie z trywialną rodziną wewnętrzną (1,T)).
  Wynik negatywny dla tej normalizacji.
- (5,5,42): φ = 0.0072, κ średnie 0.731, tylko 4.1% krawędzi twardych „z samego rozmiaru”: twardość (5,5) pochodzi z trójkątów
  w małych wspólnych sąsiedztwach, nie z ich rozmiaru.

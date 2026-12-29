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

## Prawo pola średniego dla krawędzi miękkich (`krzywa.py`, przebieg 52529319431, wynik `krzywa_52529319431.txt`)

Z twierdzenia: krawędź jest miękka ⇔ jej wspólne sąsiedztwo W jest dobre dla rodziny wewnętrznej I. Gdyby W było losowe,
szansa wynosiłaby g_I(k) = (liczba dobrych kolorowań K_k w rodzinie I) / 2^C(k,2), liczone dokładnie z pełnych katalogów
McKaya (Σ k!/|Aut|) lub przeglądem dla k ≤ 6. **Przewidywanie pola średniego: φ ≈ Σ_k N_k · g_I(k) / Σ_k N_k**, N_k = liczba
krawędzi ze wspólnym sąsiedztwem rozmiaru k.

| warstwa | φ zmierzone | φ przewidziane | stosunek |
|---|---|---|---|
| (4,5) n=24 (szkło) | 0.0367 | 0.0418 | 0.88 |
| (4,6)* n=35 | 0.0089 | 0.0057 | 1.57 |
| **(5,5)* n=42** | **0.0072** | **0.0063** | **1.14** |
| (3,5) n=11 | 0.2879 | 0.3279 | 0.88 |
| (3,6) n=15 / 17 | 0.266 / 0.049 | 0.092 / 0.005 | 2.9 / 10 |
| (3,7), (3,8) brzegi | 0.051 / 0.038 | ≈ 0 | — |
| (3,5) n=13 (kryształ) | 0 | 0.0117 | 0 |

Zmierzone:
- W szkłach z s ≥ 4 ((4,5), (4,6), (5,5)) wspólne sąsiedztwa zachowują się względem rodziny wewnętrznej **prawie jak losowe**:
  prawo pola średniego trafia w czynnik 0.9–1.6. Frakcję krawędzi miękkich (5,5) przewiduje więc pełny katalog **mniejszej**
  rodziny (3,5) i rozkład rozmiarów wspólnych sąsiedztw, bez znajomości reszty struktury.
- W wierszu (3,t) prawo zawodzi: sąsiedztwa są silnie skorelowane (do 10⁷ razy częściej dobre niż losowe na brzegach).
- W krysztale prawo zawodzi w drugą stronę (przewiduje miękkie krawędzie, których nie ma): symetria wyklucza przypadek.
- Ograniczenie: prawo wyjaśnia wielkość φ, ale samo nie wyznacza progu R (szkła mają φ > 0 na brzegu).

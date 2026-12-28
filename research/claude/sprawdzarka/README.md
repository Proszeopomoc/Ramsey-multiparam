# Sprawdzarka wzorów na R(s,t), 2 ≤ s ≤ t ≤ 100

Claude i M. Machura, 28.12.2026. Kryterium M. Machury: prawdziwy wzór na R(5,5) musi wyliczyć każdą liczbę od (2,2) do
(100,100) bez sprzeczności z czymkolwiek, co wiadomo. `sprawdzarka.py` sprawdza kandydata `F(s,t)` na wszystkich
4 851 parach:

1. zgodność ze znanymi wartościami i przedziałami (przegląd Radziszowskiego DS1; pary do (10,10), bez (7,9) i (7,10));
2. symetria, R(2,t) = t, górna granica Erdősa–Szekeresa;
3. rekurencja z parzystością (ładunek ≥ 0, ≥ 1 gdy oba składniki parzyste), liczona na wartościach samego wzoru;
4. dolna granica Burra–Erdősa–Faudree'a–Schelpa R(s,t) ≥ R(s,t−1) + 2s − 3;
5. probabilistyczna dolna granica Erdősa (dla s + t ≤ 40).

Wyniki dla prostych kandydatów są w `wynik.txt`: C(s+t−2, s−1) odpada na 3 684 parach, C(s+t−2, s−1)^0,9 na 16.
Nasz model c(5,5) = 7 − d nie jest wzorem w tym sensie (wymaga katalogów), więc tej sprawdzarki nie dotyczy.
Każdy nowy kandydat (także z wcześniejszych pomysłów: ładunki, fala, wklęsłość) można tu dopisać jako funkcję.
Uwaga: dla dużych par testy są słabsze (brak tabeli, tylko twierdzenia ogólne), więc przejście testu nie dowodzi wzoru.

# „43 × 42” i „43 × 41”: rozszerzenia podgrafów katalogu (26.12.2026, Claude, pomysł M. Machury)

Kontrprzykład na 43 wierzchołkach musi zawierać 43 podgrafy (5,5,42) (usunięcie jednego wierzchołka)
i 903 podgrafy (5,5,41) (usunięcie dwóch).
- **43 × 42** (wcześniej, `krzywa-przezycia/rozszerzenia.c`): żaden z 328 grafów katalogu nie ma rozszerzenia do (5,5,43).
- **43 × 41** (`dwa.c`): usuwamy z każdego grafu katalogu po jednym wierzchołku, co daje 13 776 grafów na 41 wierzchołkach.
  Dla każdego wyliczamy **wszystkie** dołożenia jednego wierzchołka. Jest ich razem 18 500, najwięcej 6 na jeden graf.
  Potem sprawdzamy każdą parę takich wierzchołków, z krawędzią czerwoną albo niebieską, jako kandydata na (5,5,43).
  **Wynik: 0 par**, czas 5 min.
- **Domknięcie katalogu** (`nowe.py`, pynauty): każde z 18 500 rozszerzeń jest izomorficzne z jednym z 656 grafów katalogu (328 z dopełnieniami). Nie ma żadnego nowego grafu (5,5,42).

Wnioski:
1. Katalog jest zamknięty na operację „usuń wierzchołek, dołóż wierzchołek”.
   Prawdopodobnie tak właśnie McKay i Radziszowski (1997) doszli do 656 grafów, więc to niezależne potwierdzenie, a nie nowość.
2. Żaden graf (5,5,43) nie zawiera podgrafu na 41 wierzchołkach, który jest podgrafem grafu z katalogu.
   (Wynika to też z punktu 1 i z braku rozszerzeń 42 → 43; tu sprawdzone bezpośrednio.)
3. Brakujący graf (5,5,42), jeśli istnieje, nie ma żadnego podgrafu na 41 wierzchołkach wspólnego z katalogiem, czyli leży w zupełnie osobnym „skupisku”.
Status: obliczenia sprawdzone dwiema drogami (kontrola K5 w dfs i izomorfizm przez pynauty). Dowód zależy od katalogu tylko jako punktu startu.

## Kalibracja na rodzinach o dokładnie znanym R (26.12.2026)
Prośba M. Machury: ta sama metoda na rodzinach z luką zegara 1, jak (5,5), gdzie R jest znane, a katalog grafów ekstremalnych pełny.
`dwa_st.c` to wersja dla dowolnych (s,t). Odtwarza liczby dla (5,5), więc kod jest zgodny z `dwa.c`.
| rodzina | katalog | podgrafy n−1 | rozszerzenia | nowe spoza katalogu | pary dające n+1 | znane R |
|---|---|---|---|---|---|---|
| (3,6) | 7 grafów na 17 w. | 119 | 183 (max 3) | 0 | 0 | 18 |
| (3,7) | 191 grafów na 22 w. | 4 202 | 7 246 (max 3) | 0 | 0 | 23 |
| (5,5) | 656 grafów na 42 w. | 13 776 | 18 500 (max 6) | 0 | 0 | 43–46 |
Wniosek: (5,5) zachowuje się dokładnie tak jak rodziny, w których katalog jest pełny, a R równe n+1.
Brak różnicy nie jest dowodem, bo domknięcie to warunek konieczny, a nie wystarczający, ale żaden test tej metody nie odróżnia (5,5) od przypadków rozstrzygniętych.
(3,8): katalog (3,8,27) nie jest dostępny lokalnie, więc tę rodzinę pominięto.

## Obie operacje we wszystkich trzech rodzinach (nazewnictwo M. Machury: R × (R−1) i R × (R−2))
| rodzina | R | R × (R−1): dołożenia 1 wierzchołka do katalogu | R × (R−2): pary dołożeń do podgrafów |
|---|---|---|---|
| (3,6) | 18 | 18 × 17: **0** | 18 × 16: **0** (183 rozszerzeń, 0 nowych) |
| (3,7) | 23 | 23 × 22: **0** | 23 × 21: **0** (7 246 rozszerzeń, 0 nowych) |
| (5,5) | 43? | 43 × 42: **0** | 43 × 41: **0** (18 500 rozszerzeń, 0 nowych) |
`jeden_st.c` liczy pierwszą kolumnę, `dwa_st.c` i `nowe_st.py` drugą.

## Stan literatury (sprawdzony 26.12.2026): wynik ZNANY, i to w mocniejszej wersji
- McKay i Radziszowski (1997) piszą wprost, że z 656 grafów (5,5,42) nie da się zbudować żadnego grafu (5,5,43). To nasza kolumna „43 × 42”.
- Lehavi (arXiv:2411.04267) niezależnie sprawdził, że R(5,5,43) jest puste przy obecnym zbiorze R(5,5,42).
- Angeltveit i McKay (arXiv:1703.08768) podają niepublikowany wynik Lieby'ego i McKaya z 2014 r.:
  każdy graf (5,5,42) spoza 656 **nie ma wspólnego podgrafu na 37 wierzchołkach** z żadnym z 656.
  To dużo mocniej niż nasz wniosek dla 41 wierzchołków.
Wniosek: nasze obliczenia to **niezależne odtworzenie** znanych faktów (z kodem i kalibracją na (3,6) i (3,7)), a nie nowy wynik.
Kierunek „43 × 40, 39, …” wypada sensownie tylko wtedy, gdy sięgnie poniżej 37 wierzchołków, a to raczej poza zasięgiem.

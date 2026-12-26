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

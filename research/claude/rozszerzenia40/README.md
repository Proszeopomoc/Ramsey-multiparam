# Krok 40+2 (powtórzenie początku drogi Lieby–McKay), GitHub Actions
Dla każdego z 328 grafów (5,5,42) i każdej pary usuniętych wierzchołków (861 kawałków 40-punktowych) wyliczamy SAT-em **wszystkie** sposoby dołożenia 2 wierzchołków bez jednokolorowej K5.
Każdy wynik sprawdzamy (certyfikat pynauty), czy jest w katalogu 656.
Jeśli wszystkie wyniki są w katalogu, żaden graf (5,5,42) spoza katalogu nie ma wspólnego 40-wierzchołkowego podgrafu z żadnym z 656.
Uruchomienie: `.github/workflows/ext40.yml`, 20 równoległych zadań. Próba lokalna, graf 1: 861 kawałków, 2996 rozszerzeń, 0 spoza katalogu, 37 s.

## Wynik (run 52130683354, 27.12.2026, 20/20 zadań zakończonych sukcesem)
- Wszystkie 328 grafów: **282 408 kawałków 40-wierzchołkowych, 1 002 454 rozszerzeń** (liczone jako różne przypisania krawędzi, nie z dokładnością do izomorfizmu).
- **Spoza katalogu: 0.**
- Wiersze per graf są w `wynik_40plus2.txt` (odzyskane z logów zadań; artefakty były niedostępne przez sieć sesji).

**Twierdzenie (obliczeniowe):** każdy graf (5,5,42), który ma wspólny 40-wierzchołkowy podgraf indukowany z którymś z 656 znanych, sam należy do katalogu.
To niezależne, publiczne powtórzenie słabszej wersji niepublikowanego wyniku Lieby'ego i McKaya (2014), który mówi o 37 wierzchołkach. Wynik jest z nim zgodny.
Zastrzeżenia: brak certyfikatu DRAT dla wyliczania wszystkich rozwiązań. Poprawność zależy od CaDiCaL 1.9.5 (pysat) i pynauty.

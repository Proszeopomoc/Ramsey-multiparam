# Krok 40+2 (powtórzenie początku drogi Lieby–McKay), GitHub Actions
Dla każdego z 328 grafów (5,5,42) i każdej pary usuniętych wierzchołków (861 kawałków 40-punktowych) wyliczamy SAT-em **wszystkie** sposoby dołożenia 2 wierzchołków bez jednokolorowej K5.
Każdy wynik sprawdzamy (certyfikat pynauty), czy jest w katalogu 656.
Jeśli wszystkie wyniki są w katalogu, żaden graf (5,5,42) spoza katalogu nie ma wspólnego 40-wierzchołkowego podgrafu z żadnym z 656.
Uruchomienie: `.github/workflows/ext40.yml`, 20 równoległych zadań. Próba lokalna, graf 1: 861 kawałków, 2996 rozszerzeń, 0 spoza katalogu, 37 s.

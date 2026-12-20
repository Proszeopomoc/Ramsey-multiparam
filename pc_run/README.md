# Uruchomienie na PC (Windows): dokładne r* dla rodziny (3,7)

Pliki: `silnik.exe` (skompilowany z `analysis/silnik_st.c`, suma w `SHA256.txt`), `r37_male_wyspy.g6`
(12 grafów spoza głównej wyspy przy r ≤ 6, indeksy w `r37_male_wyspy_indeksy.txt`), `uruchom.ps1`.
Polecenie: `powershell -ExecutionPolicy Bypass -File uruchom.ps1 -D 7` (potem 8, 9).
Wyniki: `wyniki_dD\g<indeks>.txt` — każda linia to zbiór zmienionych krawędzi dający poprawny graf (3,7);
przynależność do wysp liczy `analysis/wyspy_st.py` po przeniesieniu wyników.

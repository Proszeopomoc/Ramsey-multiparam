# Droga do zera: liczba możliwych 43. wierzchołków

- `ogolna.py`: granica dla każdego dobrego grafu na 42 wierzchołkach. M. Machura i GPT: 29 856 604 192; z liczeniem trójkątów i czwórek: 24 939 399 781 (−16,5%). Obliczenie zmiennoprzecinkowe (LP, HiGHS) z zapasem, bez certyfikatu dokładnego.
- `rozbite.cpp`: ta sama metoda na trzech prawdziwych grafach (szacunek losowy): ok. 2,4·10^8; z pełnymi trójkątami ok. 10^6; z zamkniętymi polami ok. 2·10^5. Prawda: 0. Metoda zlicza zbiór pusty, gdy istnieje choć jedno rozszerzenie, więc sama nie da zera.
- `drzewo.cpp`: długość dowodu na znanych grafach (drzewo decyzji z propagacją).
- `pelne.py`: pełnych trójkątów ≥ 4·M4 − 3·T.

# Droga do zera: liczba możliwych 43. wierzchołków

- `ogolna.py`: granica dla każdego dobrego grafu na 42 wierzchołkach. M. Machura i GPT: 29 856 604 192; z liczeniem trójkątów i czwórek: 24 939 399 781 (−16,5%). Obliczenie zmiennoprzecinkowe (LP, HiGHS) z zapasem, bez certyfikatu dokładnego.
- `rozbite.cpp`: ta sama metoda na trzech prawdziwych grafach (szacunek losowy): ok. 2,4·10^8; z pełnymi trójkątami ok. 10^6; z zamkniętymi polami ok. 2·10^5. Prawda: 0. Metoda zlicza zbiór pusty, gdy istnieje choć jedno rozszerzenie, więc sama nie da zera.
- `drzewo.cpp`: długość dowodu na znanych grafach (drzewo decyzji z propagacją).
- `pelne.py`: pełnych trójkątów ≥ 4·M4 − 3·T.
- Spostrzeżenie M. Machury: liczby są podkręcone przez szacunki, których nie spełnia żaden prawdziwy graf.
  - `przedzialy.py`: zwężenie samych przedziałów stopni do wartości z katalogu prawie nic nie zmienia (< 0,1%); wyniki warunkowe.
  - `r44max.cpp`, `prawdziwe.py`: pełne listy McKaya (4,4,n), 3 432 184 grafy, zamiast szacunków: 24 218 601 836 (−18,9%).
  - `ogolna_listy.py`: razem z liczeniem trójkątów i czwórek: 20 081 995 703 (−32,7%). LP zmiennoprzecinkowe, zależy od pełności list (4,4,n).
  - `najw.cpp`: największy zbiór bez jednokolorowej czwórki w próbce 9 znanych grafów: 14–15 (dowód: ≤ 17).

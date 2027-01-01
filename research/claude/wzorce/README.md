# Wspólne wzorce blokujące 43. wierzchołek

Pomysł certyfikatu częściowego: GPT, na podstawie przemyśleń M. Machury i wyników tej pracy. Obliczenia: Claude.

- `wspolne.py`: dla każdej z 6 rodzin jeden wzorzec (543–565 z 861 krawędzi) wyklucza rozszerzenie; razem 328 klas, z zamianą kolorów 656. Wzorce: `wzorce_rodzin.json`.
- `laczenie.py`: próba jednego wzorca dla kilku rodzin (`wynik_laczenie.txt`).
- `poza.py`: po ustaleniu tylko krawędzi wzorca SAT wypisuje WSZYSTKIE dobre uzupełnienia; dla każdego z 6 wzorców są to dokładnie klasy jego rodziny, 0 nowych (`wynik_poza.txt`).
- `schodzenie.py`: losowe f krawędzi zarodka ustalone; lokalnie f = 450 i 400 (rodzina 48): tylko klasy katalogu. Niżej: workflow `schodzenie`.

To lokalna pełność wokół znanych grafów, nie pełność katalogu.
- `wyspa.py`: JEDEN wzorzec (522 krawędzie) dla całej wyspy 280 klas; wszystkie jego dobre uzupełnienia to 296 kolorowań z tych 280 klas, 0 spoza katalogu (`wzorzec_wyspa280.json`). Razem z wyspą 48 dwa wzorce obejmują 656 grafów.

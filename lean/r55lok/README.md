# Pełność lokalna wokół 6 zarodków (5,5,42) — dane do `RamseyCore/Lokalna656.lean`

`gen.py` (Claude, 31.12.2026): dla 6 zarodków (klasy 0, 23, 25, 39, 173, 190 z `../r55ext/kat.txt`, po jednym na składową zmian
miękkich krawędzi; ich kostki obejmują wszystkie 328 klas) i każdego z 2^k podzbiorów krawędzi wolnych (k = 6, 8, 7, 4, 6, 2;
razem 532) zapisuje albo świadka jednobarwnej K5 (wiersz `Z`, 172 razy), albo izomorfizm z grafem katalogu (wiersz `I`, 360 razy).
Krawędzie wolne = gwiazdki wybielania (`research/claude/luz/wybielanie.c -s` na gałęzi claude/krzywa-przezycia).
Lean sprawdza każdy wiersz (`native_decide`); generatorowi nie trzeba ufać.

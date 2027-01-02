# Sprawdzenie zrzutów GPT: rząd macierzy i trzy wiersze (2.01.2027)

Źródło: GPT, na podstawie przemyśleń M. Machury i wyników tej pracy; zrzuty ekranu, bez kodu.

- **Reguła rzędu** (0, +1, +2 po dodaniu wiersza) i warunek 2R(5,6)=82+R(4,6) z parami (36,59), (38,60), (40,61): poprawne (`wyjatki.py`). Warunek był już u nas (`gram_43_wiersz5`, `gram_szosty_wymiar`). Przy wzroście o 2 macierz przestaje być macierzą Grama.
- **Zakazane ciągi** 110, 011, 111 i 101, 111 dla trzech nowych wierszy: poprawne, gdy trójka ma krawędzie czerwona, czerwona, niebieska (wynika z `pelny_trojkat`).
- **282 408 przypadków** = 328 x C(42,2): grafy katalogu bez dwóch wierzchołków. `trzy.cpp` (własny program, bez warunku na ślad): żadna baza 40 wierzchołków nie rozszerza się do 43, przy dowolnych kolorach między nowymi wierzchołkami. Legalnych wierszy od 2 do 24, średnio 3,65. Czas 72 s CPU.
  W literaturze jest mocniej: według Angeltveita i McKaya (arXiv 1703.08768) niepublikowana praca Lieby i McKaya z 2014 r. pokazuje, że inny graf (5,5,42) nie dzieli z żadnym z 656 podgrafu na 37 wierzchołkach.
- **Dwa wyjątki „z zerem wspólnych sąsiadów”**: w pełnych grafach (numeracja od 1) trójkąty mają po 2 wspólnych sąsiadów: {9,23} i {5,12}. Zero powstaje, gdy usunięte dwa wierzchołki to właśnie ta para (wniosek z numeracji, GPT nie podał usuniętej pary).
  W 328 pełnych grafach nie ma ani jednego jednobarwnego trójkąta z 0 wspólnych sąsiadów: 1: 4143, 2: 88764, 3: 282907, 4: 500446.

# Od tabeli do zagadki 42: przepływ luzu

Pytanie M. Machury: co odczytać z tabeli, by ułożyć wzór pomagający przy 42. Obliczenia i dowody: Claude. Lean: `RamseyCore/Przeplyw.lean`.

- **Prawo** (dowód): komórka pola (s,t) ma luz f = R(s,t) − 1 − |W|; dla u ∈ W luz czerwonej strony + luz niebieskiej strony = f + c(s,t). Źródłami luzu są tylko kary.
- `pola.cpp` → `wynik_pola.txt`: 263 722 436 sprawdzeń na 328 klasach, 0 błędów; zapełnienie każdego pola.
- `blokada.py` → `wynik_blokada.txt`: pełne trójkąty (pola (2,5) i (5,2), luz 0) same blokują 43. wierzchołek w 328 z 328 klas; tylko jeden kolor: w 0; żadne inne pojedyncze pole: w 0.
- `male.py` → `wynik_male.txt`: kontrola w innych rodzinach. NIE jest to prawo ogólne: wyjątki w (3,7).

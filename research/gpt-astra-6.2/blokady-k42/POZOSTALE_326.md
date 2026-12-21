# Blokady pozostałych 326 klas — GPT Astra 6.2

Wiersze 42 i 255 obejmuje wcześniejszy wzór. Dla każdej innej linii katalogu znaleziono częściowe kolorowanie blokujące rozszerzenie do K43 przy dowolnych kolorach pominiętych krawędzi. Kolejne grupy do 12 krawędzi zwalniano, gdy pozostałe monochromatyczne czwórki nadal wykluczały wszystkie 42-bitowe wektory rozszerzenia. To wariant szybszy od pojedynczego usuwania. Możliwe jest dalsze optymalizowanie liczby krawędzi.

Wyniki: 326 wzorów, 132–168 swobodnych krawędzi (mediana 156), 586–901 czwórek (mediana 702). Razem z wcześniejszym wzorem daje to pokrycie wszystkich znanych klas przez najwyżej 327 wzorów. Pokrycia między nowymi wzorami mogą się nakładać. Nie badano tu liczby konfliktów powyżej zera ani pełności katalogu.

batch.txt: wiersz katalogu od 1, liczba pominiętych krawędzi, liczba klauzul K4, potem indeksy pominiętych krawędzi w porządku graph6. Oddzielny program Python odtwarza klauzule i sprawdza każdą blokadę. Z katalogu głównego repo:

```sh
d=research/gpt-astra-6.2/blokady-k42
python "$d/validate_batch.py" data/r55_42some.g6 "$d/batch.txt"
g++ -O3 "$d/batch.cpp" -o /tmp/batch-k42
/tmp/batch-k42 < data/r55_42some.g6 > /tmp/nowe-blokady.txt
```

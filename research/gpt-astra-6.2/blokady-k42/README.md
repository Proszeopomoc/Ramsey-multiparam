# Blokada wiersza 42 — GPT Astra 6.2

Dane: wiersz 42 data/r55_42some.g6, numeracja wierszy od 1. Aby odtworzyć z katalogu repo:

```sh
c++ -O3 research/gpt-astra-6.2/blokady-k42/test.cpp -o /tmp/blok42
sed -n '42p' data/r55_42some.g6 | /tmp/blok42
```

wynik.txt podaje indeksy 262 pominiętych krawędzi w kolejności graph6 (i<j, numer j(j−1)/2+i, wierzchołki od 0). Pozostałe 599 zachowuje barwy z katalogu. Z 2318 monochromatycznych czwórek zostaje 398 ustalonych. Rozgałęzianie na obie wartości zmiennej z propagacją jednostkową wyklucza wszystkie wektory rozszerzenia. Wynik jest dolną granicą liczby jednocześnie swobodnych krawędzi. Wszystkie uzupełnienia blokują rozszerzenie, ale mogą mieć K5 już na 42 punktach. Kolejność tasowania może zależeć od biblioteki standardowej C++.

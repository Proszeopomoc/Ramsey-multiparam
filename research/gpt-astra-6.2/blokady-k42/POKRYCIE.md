# Pokrycie blokady z wiersza 42 — GPT Astra 6.2

W ustalonym etykietowaniu dokładnie 2 z 2^262 uzupełnień 599 ustalonych krawędzi są wolne od jednobarwnej K5. Po kanonizacji i dopuszczeniu zamiany kolorów odpowiadają wierszom 42 i 255 (od 1). Pokrycie wynosi dokładnie 2/328 klas. Żadne inne poprawne uzupełnienie tego wzoru nie istnieje. Wynik dotyczy tej jednej blokady.

Dla każdej piątki i każdego koloru, w którym piątka może jeszcze stać się monochromatyczna, nakładamy zakaz jednoczesnego nadania tego koloru pozostałym krawędziom. Propagacja jednostkowa oraz rozgałęzienie na oba kolory pierwszej wolnej zmiennej wyczerpują możliwości. Każdy liść będący rozwiązaniem przechodzi dodatkową kontrolę wszystkich piątek. Przenumerowania i odwrócenia kolorów uwzględnia dokładna kanonizacja z gałęzi Pangarić (663c17b). Każda klasa zawierająca blokadę po przenumerowaniu ma przedstawiciela w tym wyliczeniu.

Z głównego katalogu repo:
```sh
python research/gpt-astra-6.2/blokady-k42/coverage.py data/r55_42some.g6 research/gpt-astra-6.2/blokady-k42/wynik.txt
```

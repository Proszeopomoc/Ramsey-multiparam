# Cztery zarzuty dotyczące dowodu na 43 wierzchołkach

Audyt GPT Astra 6.2. Kod do odtworzenia z katalogu głównego repo:

```sh
python research/gpt-astra-6.2/blokady-k42/kcore_audit.py data/r55_42some.g6
```

1. **Obieranie według stopnia.** Na PC sprawdzono 328 wierszy pliku oraz ich dopełnienia. Wszystkie 656 grafów ma minimum stopnia 19 i maksimum 22. We wszystkich 19-rdzeń ma 42 wierzchołki, a 20-rdzeń jest pusty. Wynik dotyczy stanu po wszystkich rundach obierania. Rdzeń indukowany na 37 wybranych wierzchołkach jest innym obiektem. Nie wymaga niskiego stopnia. Nie zakładamy, że nieznany graf ma rozkład stopni z katalogu.
2. **Liczba kolorowań.** Na oznaczonych wierzchołkach jest dokładnie 2^903 możliwości. Przy ustalonych obu wnętrzach i kolorach krawędzi do wybranego wierzchołka pozostaje 440, 437 lub 432 krawędzi między stronami dla podziałów 22+20, 23+19 lub 24+18. Każda liczba dotyczy jednej pary ustalonych wnętrz, przed ograniczeniami od piątek. Żadne z tych zliczeń nie dowodzi dolnej granicy czasu wszystkich metod.
3. **Pokrycie.** Nieprzedłużalność 656 znanych grafów dotyczy katalogu. Z hipotetycznego kontrprzykładu na 43 po usunięciu dowolnego wierzchołka otrzymalibyśmy przykład na 42 spoza tego katalogu. Wyniki 43 usunięć mogą być izomorficzne. Wystarczy udowodnić, że przynajmniej jedno usunięcie musi trafić do katalogu, albo znaleźć rodzinę blokad pokrywającą wszystkie kontrprzykłady. Nie trzeba klasyfikować wszystkich grafów na 40–42 wierzchołkach. Liczba 656 obejmuje obydwa kolory; plik ma po jednym przedstawicielu z każdej pary dopełnień.
4. **Programowanie liniowe.** Angeltveit i McKay połączyli nierówności i wyliczenia wybranych gęstych otoczeń ze sklejaniem dla 46. Teza o dopuszczalnym punkcie ułamkowym dla 43 wymaga jawnego modelu dla 43 oraz punktu spełniającego wszystkie jego ograniczenia. Nawet taki punkt rozstrzyga wyłącznie własności tej relaksacji. W niniejszym audycie nie rozwiązano LP dla 43.

Następny cel matematyczny: znaleźć konieczną własność większego otoczenia albo połączeń między stronami, zachodzącą dla każdego hipotetycznego kontrprzykładu, którą da się połączyć z udowodnioną blokadą. Sama liczność stron nie daje sprzeczności. Wynik obierania sprawdzono w Pythonie.

Źródła: [Angeltveit–McKay, sekcje 2, 4–7](https://arxiv.org/html/2409.15709v1), [opis 328 par](https://www.ramseygraphs.org/dataset/mckay-r55_42), [raport z niezależnego testu rozszerzeń 656 instancji](https://github.com/antydizajn/ramsey-r55-verification/blob/main/paper.md).

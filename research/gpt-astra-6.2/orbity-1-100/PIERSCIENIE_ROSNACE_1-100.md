# Rosnące pierścienie dla 1–100 wierzchołków

Michał Machura — pomysł parowania przez środek i wymaganie, by większa liczba wierzchołków zachowywała wcześniejsze pierścienie. GPT Astra 6.2 — reguła dokładania par, pełna tabela i sprawdzenie rachunkowe, 21 grudnia 2026.

## Reguła budowy

1. Dla 1 rysujemy punkt w środku. W każdej parze `2k ↔ 2k+1` pierścienie są identyczne. Środek jest pusty dla liczby parzystej i zajęty dla nieparzystej.
2. Pierwsze dwa punkty poza środkiem leżą naprzeciw siebie. Kolejna para dopełnia kwadrat. W układzie dla 5 środek i kwadrat tworzą piątkę na kostce.
3. Po otwarciu pierścienia dokładamy kolejne pary po jednej na każdy istniejący pierścień, kolejno od zewnętrznego do wewnętrznego, włącznie z nowym. Po zakończeniu tej rundy wkładamy nowy pierścień z dwoma punktami **wewnątrz** dotychczasowych i zaczynamy kolejną rundę. Numer 1 w tabeli zawsze oznacza aktualny pierścień wewnętrzny.
4. Przy przejściu od liczby nieparzystej do parzystej środek się opróżnia, a liczba punktów na pierścieniach rośnie o dwa. Łączna liczba punktów rośnie o jeden. Tabela określa obsadę pierścieni przed rysowaniem krawędzi. Można je rysować jako współśrodkowe okręgi z równomiernie rozmieszczonymi punktami, zaczynając od kąta 45°. Każdy punkt poza środkiem ma wówczas partnera naprzeciwko. Między kolejnymi parami liczb pozycje kątowe na powiększanym pierścieniu mogą się zmienić.

## Kontrola reguły

Dla liczby n niech m będzie liczbą punktów poza środkiem. Liczba pierścieni k jest największą liczbą całkowitą spełniającą k(k+1) ≤ m. Podstawowa obsada to 2, 4, …, 2k. Do każdego z (m−k(k+1))/2 najbardziej zewnętrznych pierścieni dodajemy po dwa punkty. Ten wzór i procedura dokładania par dały te same wyniki we wszystkich 100 wierszach.

Nowe pierścienie pojawiają się przy **2, 6, 12, 20, 30, 42, 56, 72, 90**. Liczba pierścieni nigdy nie maleje. Różnica obsad sąsiednich pierścieni wynosi 2, z wyjątkiem co najwyżej jednej granicy w trakcie rundy, gdzie wynosi 4. Przykładowo od 46 do 48 rośnie tylko czwarty pierścień (z 8 do 10), a liczba pierścieni pozostaje równa 6.

## Tabela

| Wierzchołki | Punkt w środku | Obsada od środka na zewnątrz | Liczba pierścieni | Zmiana względem poprzedniego wiersza |
|---:|:---:|---|---:|---|
| 1 | tak | — | 0 | Dodanie środka |
| 2 | nie | 2 | 1 | Otwarcie wewnętrznego pierścienia |
| 3 | tak | 2 | 1 | Dodanie środka |
| 4 | nie | 4 | 1 | Para na pierścień 1 |
| 5 | tak | 4 | 1 | Dodanie środka |
| 6 | nie | 2 + 4 | 2 | Otwarcie wewnętrznego pierścienia |
| 7 | tak | 2 + 4 | 2 | Dodanie środka |
| 8 | nie | 2 + 6 | 2 | Para na pierścień 2 |
| 9 | tak | 2 + 6 | 2 | Dodanie środka |
| 10 | nie | 4 + 6 | 2 | Para na pierścień 1 |
| 11 | tak | 4 + 6 | 2 | Dodanie środka |
| 12 | nie | 2 + 4 + 6 | 3 | Otwarcie wewnętrznego pierścienia |
| 13 | tak | 2 + 4 + 6 | 3 | Dodanie środka |
| 14 | nie | 2 + 4 + 8 | 3 | Para na pierścień 3 |
| 15 | tak | 2 + 4 + 8 | 3 | Dodanie środka |
| 16 | nie | 2 + 6 + 8 | 3 | Para na pierścień 2 |
| 17 | tak | 2 + 6 + 8 | 3 | Dodanie środka |
| 18 | nie | 4 + 6 + 8 | 3 | Para na pierścień 1 |
| 19 | tak | 4 + 6 + 8 | 3 | Dodanie środka |
| 20 | nie | 2 + 4 + 6 + 8 | 4 | Otwarcie wewnętrznego pierścienia |
| 21 | tak | 2 + 4 + 6 + 8 | 4 | Dodanie środka |
| 22 | nie | 2 + 4 + 6 + 10 | 4 | Para na pierścień 4 |
| 23 | tak | 2 + 4 + 6 + 10 | 4 | Dodanie środka |
| 24 | nie | 2 + 4 + 8 + 10 | 4 | Para na pierścień 3 |
| 25 | tak | 2 + 4 + 8 + 10 | 4 | Dodanie środka |
| 26 | nie | 2 + 6 + 8 + 10 | 4 | Para na pierścień 2 |
| 27 | tak | 2 + 6 + 8 + 10 | 4 | Dodanie środka |
| 28 | nie | 4 + 6 + 8 + 10 | 4 | Para na pierścień 1 |
| 29 | tak | 4 + 6 + 8 + 10 | 4 | Dodanie środka |
| 30 | nie | 2 + 4 + 6 + 8 + 10 | 5 | Otwarcie wewnętrznego pierścienia |
| 31 | tak | 2 + 4 + 6 + 8 + 10 | 5 | Dodanie środka |
| 32 | nie | 2 + 4 + 6 + 8 + 12 | 5 | Para na pierścień 5 |
| 33 | tak | 2 + 4 + 6 + 8 + 12 | 5 | Dodanie środka |
| 34 | nie | 2 + 4 + 6 + 10 + 12 | 5 | Para na pierścień 4 |
| 35 | tak | 2 + 4 + 6 + 10 + 12 | 5 | Dodanie środka |
| 36 | nie | 2 + 4 + 8 + 10 + 12 | 5 | Para na pierścień 3 |
| 37 | tak | 2 + 4 + 8 + 10 + 12 | 5 | Dodanie środka |
| 38 | nie | 2 + 6 + 8 + 10 + 12 | 5 | Para na pierścień 2 |
| 39 | tak | 2 + 6 + 8 + 10 + 12 | 5 | Dodanie środka |
| 40 | nie | 4 + 6 + 8 + 10 + 12 | 5 | Para na pierścień 1 |
| 41 | tak | 4 + 6 + 8 + 10 + 12 | 5 | Dodanie środka |
| 42 | nie | 2 + 4 + 6 + 8 + 10 + 12 | 6 | Otwarcie wewnętrznego pierścienia |
| 43 | tak | 2 + 4 + 6 + 8 + 10 + 12 | 6 | Dodanie środka |
| 44 | nie | 2 + 4 + 6 + 8 + 10 + 14 | 6 | Para na pierścień 6 |
| 45 | tak | 2 + 4 + 6 + 8 + 10 + 14 | 6 | Dodanie środka |
| 46 | nie | 2 + 4 + 6 + 8 + 12 + 14 | 6 | Para na pierścień 5 |
| 47 | tak | 2 + 4 + 6 + 8 + 12 + 14 | 6 | Dodanie środka |
| 48 | nie | 2 + 4 + 6 + 10 + 12 + 14 | 6 | Para na pierścień 4 |
| 49 | tak | 2 + 4 + 6 + 10 + 12 + 14 | 6 | Dodanie środka |
| 50 | nie | 2 + 4 + 8 + 10 + 12 + 14 | 6 | Para na pierścień 3 |
| 51 | tak | 2 + 4 + 8 + 10 + 12 + 14 | 6 | Dodanie środka |
| 52 | nie | 2 + 6 + 8 + 10 + 12 + 14 | 6 | Para na pierścień 2 |
| 53 | tak | 2 + 6 + 8 + 10 + 12 + 14 | 6 | Dodanie środka |
| 54 | nie | 4 + 6 + 8 + 10 + 12 + 14 | 6 | Para na pierścień 1 |
| 55 | tak | 4 + 6 + 8 + 10 + 12 + 14 | 6 | Dodanie środka |
| 56 | nie | 2 + 4 + 6 + 8 + 10 + 12 + 14 | 7 | Otwarcie wewnętrznego pierścienia |
| 57 | tak | 2 + 4 + 6 + 8 + 10 + 12 + 14 | 7 | Dodanie środka |
| 58 | nie | 2 + 4 + 6 + 8 + 10 + 12 + 16 | 7 | Para na pierścień 7 |
| 59 | tak | 2 + 4 + 6 + 8 + 10 + 12 + 16 | 7 | Dodanie środka |
| 60 | nie | 2 + 4 + 6 + 8 + 10 + 14 + 16 | 7 | Para na pierścień 6 |
| 61 | tak | 2 + 4 + 6 + 8 + 10 + 14 + 16 | 7 | Dodanie środka |
| 62 | nie | 2 + 4 + 6 + 8 + 12 + 14 + 16 | 7 | Para na pierścień 5 |
| 63 | tak | 2 + 4 + 6 + 8 + 12 + 14 + 16 | 7 | Dodanie środka |
| 64 | nie | 2 + 4 + 6 + 10 + 12 + 14 + 16 | 7 | Para na pierścień 4 |
| 65 | tak | 2 + 4 + 6 + 10 + 12 + 14 + 16 | 7 | Dodanie środka |
| 66 | nie | 2 + 4 + 8 + 10 + 12 + 14 + 16 | 7 | Para na pierścień 3 |
| 67 | tak | 2 + 4 + 8 + 10 + 12 + 14 + 16 | 7 | Dodanie środka |
| 68 | nie | 2 + 6 + 8 + 10 + 12 + 14 + 16 | 7 | Para na pierścień 2 |
| 69 | tak | 2 + 6 + 8 + 10 + 12 + 14 + 16 | 7 | Dodanie środka |
| 70 | nie | 4 + 6 + 8 + 10 + 12 + 14 + 16 | 7 | Para na pierścień 1 |
| 71 | tak | 4 + 6 + 8 + 10 + 12 + 14 + 16 | 7 | Dodanie środka |
| 72 | nie | 2 + 4 + 6 + 8 + 10 + 12 + 14 + 16 | 8 | Otwarcie wewnętrznego pierścienia |
| 73 | tak | 2 + 4 + 6 + 8 + 10 + 12 + 14 + 16 | 8 | Dodanie środka |
| 74 | nie | 2 + 4 + 6 + 8 + 10 + 12 + 14 + 18 | 8 | Para na pierścień 8 |
| 75 | tak | 2 + 4 + 6 + 8 + 10 + 12 + 14 + 18 | 8 | Dodanie środka |
| 76 | nie | 2 + 4 + 6 + 8 + 10 + 12 + 16 + 18 | 8 | Para na pierścień 7 |
| 77 | tak | 2 + 4 + 6 + 8 + 10 + 12 + 16 + 18 | 8 | Dodanie środka |
| 78 | nie | 2 + 4 + 6 + 8 + 10 + 14 + 16 + 18 | 8 | Para na pierścień 6 |
| 79 | tak | 2 + 4 + 6 + 8 + 10 + 14 + 16 + 18 | 8 | Dodanie środka |
| 80 | nie | 2 + 4 + 6 + 8 + 12 + 14 + 16 + 18 | 8 | Para na pierścień 5 |
| 81 | tak | 2 + 4 + 6 + 8 + 12 + 14 + 16 + 18 | 8 | Dodanie środka |
| 82 | nie | 2 + 4 + 6 + 10 + 12 + 14 + 16 + 18 | 8 | Para na pierścień 4 |
| 83 | tak | 2 + 4 + 6 + 10 + 12 + 14 + 16 + 18 | 8 | Dodanie środka |
| 84 | nie | 2 + 4 + 8 + 10 + 12 + 14 + 16 + 18 | 8 | Para na pierścień 3 |
| 85 | tak | 2 + 4 + 8 + 10 + 12 + 14 + 16 + 18 | 8 | Dodanie środka |
| 86 | nie | 2 + 6 + 8 + 10 + 12 + 14 + 16 + 18 | 8 | Para na pierścień 2 |
| 87 | tak | 2 + 6 + 8 + 10 + 12 + 14 + 16 + 18 | 8 | Dodanie środka |
| 88 | nie | 4 + 6 + 8 + 10 + 12 + 14 + 16 + 18 | 8 | Para na pierścień 1 |
| 89 | tak | 4 + 6 + 8 + 10 + 12 + 14 + 16 + 18 | 8 | Dodanie środka |
| 90 | nie | 2 + 4 + 6 + 8 + 10 + 12 + 14 + 16 + 18 | 9 | Otwarcie wewnętrznego pierścienia |
| 91 | tak | 2 + 4 + 6 + 8 + 10 + 12 + 14 + 16 + 18 | 9 | Dodanie środka |
| 92 | nie | 2 + 4 + 6 + 8 + 10 + 12 + 14 + 16 + 20 | 9 | Para na pierścień 9 |
| 93 | tak | 2 + 4 + 6 + 8 + 10 + 12 + 14 + 16 + 20 | 9 | Dodanie środka |
| 94 | nie | 2 + 4 + 6 + 8 + 10 + 12 + 14 + 18 + 20 | 9 | Para na pierścień 8 |
| 95 | tak | 2 + 4 + 6 + 8 + 10 + 12 + 14 + 18 + 20 | 9 | Dodanie środka |
| 96 | nie | 2 + 4 + 6 + 8 + 10 + 12 + 16 + 18 + 20 | 9 | Para na pierścień 7 |
| 97 | tak | 2 + 4 + 6 + 8 + 10 + 12 + 16 + 18 + 20 | 9 | Dodanie środka |
| 98 | nie | 2 + 4 + 6 + 8 + 10 + 14 + 16 + 18 + 20 | 9 | Para na pierścień 6 |
| 99 | tak | 2 + 4 + 6 + 8 + 10 + 14 + 16 + 18 + 20 | 9 | Dodanie środka |
| 100 | nie | 2 + 4 + 6 + 8 + 12 + 14 + 16 + 18 + 20 | 9 | Para na pierścień 5 |

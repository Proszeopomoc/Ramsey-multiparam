# Układ orbit dla 1–100 wierzchołków

Drugi schemat: [rosnące pierścienie dla 1–100 wierzchołków](PIERSCIENIE_ROSNACE_1-100.md). W tym wariancie liczba pierścieni nigdy nie maleje.

Pomysł parowania przez środek: Michał Machura. Reguła wyboru spośród kilku rozkładów, tabela i kontrola rachunkowa: GPT Astra 6.2, 21 grudnia 2026.

## Obserwacja

Dla pary `2k ↔ 2k+1` położenia wszystkich `2k` punktów zewnętrznych są identyczne. Jedyną zmianą jest dodanie albo usunięcie środka. Przykład 4 ↔ 5 daje kwadrat i piątkę na kostce. Przykład 42 ↔ 43 daje siedem tych samych wielokątów, od trójkąta do dziewięciokąta. Przy przejściu od 43 do 44 zaczyna się następna para i układ zewnętrzny może się zmienić.

## Jednoznaczna reguła rysowania

1. Dla liczby n zarezerwuj środek, gdy n jest nieparzyste. Na pierścienie przypada m = n − (n mod 2).
2. Rozłóż m na sumę kolejnych liczb całkowitych od a do a+t−1, gdzie a ≥ 3. Spośród rozwiązań wybierz największe t. To przyjęta tutaj konwencja: daje najwięcej pełnych wielokątów bez pominięcia żadnego rozmiaru. Sprawdza się równanie 2m = t(2a+t−1). Przy ustalonym t początek a jest jednoznaczny. Dla m ≥ 4 zawsze możliwy jest co najmniej jeden wielokąt.
3. Dwa wyjątki początkowe: dla m = 0 pierścieni brak, dla m = 2 rysujemy jedną parę punktów po przeciwnych stronach środka.
4. Pierścienie numerujemy od środka, począwszy od 1. Na promieniu j rysujemy j-ty wielokąt foremny. Pierwszy punkt każdego pierścienia leży na półprostej pod kątem 45° względem dodatniej osi poziomej, kolejne rozmieszczamy równomiernie przeciwnie do ruchu wskazówek zegara. Dzięki temu para 4 ↔ 5 ma rogi poziomo ustawionego kwadratu.

„Orbita” oznacza tu pierścień rysunku. Krawędzie i ich kolory zapisuje się niezależnie od położeń. Przy rozszerzeniu konkretnego kolorowania K42 do K43 zachowuje się 861 dotychczasowych krawędzi i wybiera kolory 42 nowych. Sam układ punktów nie przesądza, czy da się uniknąć jednobarwnej K5.

## Wszystkie przypadki

| Liczba wierzchołków | Punkt w środku | Obsada orbit od wewnątrz | Liczba orbit poza środkiem |
|---:|:---:|---|---:|
| 1 | tak | — | 0 |
| 2 | nie | 2 | 1 |
| 3 | tak | 2 | 1 |
| 4 | nie | 4 | 1 |
| 5 | tak | 4 | 1 |
| 6 | nie | 6 | 1 |
| 7 | tak | 6 | 1 |
| 8 | nie | 8 | 1 |
| 9 | tak | 8 | 1 |
| 10 | nie | 10 | 1 |
| 11 | tak | 10 | 1 |
| 12 | nie | 3 + 4 + 5 | 3 |
| 13 | tak | 3 + 4 + 5 | 3 |
| 14 | nie | 14 | 1 |
| 15 | tak | 14 | 1 |
| 16 | nie | 16 | 1 |
| 17 | tak | 16 | 1 |
| 18 | nie | 3 + 4 + 5 + 6 | 4 |
| 19 | tak | 3 + 4 + 5 + 6 | 4 |
| 20 | nie | 20 | 1 |
| 21 | tak | 20 | 1 |
| 22 | nie | 4 + 5 + 6 + 7 | 4 |
| 23 | tak | 4 + 5 + 6 + 7 | 4 |
| 24 | nie | 7 + 8 + 9 | 3 |
| 25 | tak | 7 + 8 + 9 | 3 |
| 26 | nie | 5 + 6 + 7 + 8 | 4 |
| 27 | tak | 5 + 6 + 7 + 8 | 4 |
| 28 | nie | 28 | 1 |
| 29 | tak | 28 | 1 |
| 30 | nie | 4 + 5 + 6 + 7 + 8 | 5 |
| 31 | tak | 4 + 5 + 6 + 7 + 8 | 5 |
| 32 | nie | 32 | 1 |
| 33 | tak | 32 | 1 |
| 34 | nie | 7 + 8 + 9 + 10 | 4 |
| 35 | tak | 7 + 8 + 9 + 10 | 4 |
| 36 | nie | 11 + 12 + 13 | 3 |
| 37 | tak | 11 + 12 + 13 | 3 |
| 38 | nie | 8 + 9 + 10 + 11 | 4 |
| 39 | tak | 8 + 9 + 10 + 11 | 4 |
| 40 | nie | 6 + 7 + 8 + 9 + 10 | 5 |
| 41 | tak | 6 + 7 + 8 + 9 + 10 | 5 |
| 42 | nie | 3 + 4 + 5 + 6 + 7 + 8 + 9 | 7 |
| 43 | tak | 3 + 4 + 5 + 6 + 7 + 8 + 9 | 7 |
| 44 | nie | 44 | 1 |
| 45 | tak | 44 | 1 |
| 46 | nie | 10 + 11 + 12 + 13 | 4 |
| 47 | tak | 10 + 11 + 12 + 13 | 4 |
| 48 | nie | 15 + 16 + 17 | 3 |
| 49 | tak | 15 + 16 + 17 | 3 |
| 50 | nie | 8 + 9 + 10 + 11 + 12 | 5 |
| 51 | tak | 8 + 9 + 10 + 11 + 12 | 5 |
| 52 | nie | 3 + 4 + 5 + 6 + 7 + 8 + 9 + 10 | 8 |
| 53 | tak | 3 + 4 + 5 + 6 + 7 + 8 + 9 + 10 | 8 |
| 54 | nie | 12 + 13 + 14 + 15 | 4 |
| 55 | tak | 12 + 13 + 14 + 15 | 4 |
| 56 | nie | 5 + 6 + 7 + 8 + 9 + 10 + 11 | 7 |
| 57 | tak | 5 + 6 + 7 + 8 + 9 + 10 + 11 | 7 |
| 58 | nie | 13 + 14 + 15 + 16 | 4 |
| 59 | tak | 13 + 14 + 15 + 16 | 4 |
| 60 | nie | 4 + 5 + 6 + 7 + 8 + 9 + 10 + 11 | 8 |
| 61 | tak | 4 + 5 + 6 + 7 + 8 + 9 + 10 + 11 | 8 |
| 62 | nie | 14 + 15 + 16 + 17 | 4 |
| 63 | tak | 14 + 15 + 16 + 17 | 4 |
| 64 | nie | 64 | 1 |
| 65 | tak | 64 | 1 |
| 66 | nie | 15 + 16 + 17 + 18 | 4 |
| 67 | tak | 15 + 16 + 17 + 18 | 4 |
| 68 | nie | 5 + 6 + 7 + 8 + 9 + 10 + 11 + 12 | 8 |
| 69 | tak | 5 + 6 + 7 + 8 + 9 + 10 + 11 + 12 | 8 |
| 70 | nie | 7 + 8 + 9 + 10 + 11 + 12 + 13 | 7 |
| 71 | tak | 7 + 8 + 9 + 10 + 11 + 12 + 13 | 7 |
| 72 | nie | 4 + 5 + 6 + 7 + 8 + 9 + 10 + 11 + 12 | 9 |
| 73 | tak | 4 + 5 + 6 + 7 + 8 + 9 + 10 + 11 + 12 | 9 |
| 74 | nie | 17 + 18 + 19 + 20 | 4 |
| 75 | tak | 17 + 18 + 19 + 20 | 4 |
| 76 | nie | 6 + 7 + 8 + 9 + 10 + 11 + 12 + 13 | 8 |
| 77 | tak | 6 + 7 + 8 + 9 + 10 + 11 + 12 + 13 | 8 |
| 78 | nie | 18 + 19 + 20 + 21 | 4 |
| 79 | tak | 18 + 19 + 20 + 21 | 4 |
| 80 | nie | 14 + 15 + 16 + 17 + 18 | 5 |
| 81 | tak | 14 + 15 + 16 + 17 + 18 | 5 |
| 82 | nie | 19 + 20 + 21 + 22 | 4 |
| 83 | tak | 19 + 20 + 21 + 22 | 4 |
| 84 | nie | 7 + 8 + 9 + 10 + 11 + 12 + 13 + 14 | 8 |
| 85 | tak | 7 + 8 + 9 + 10 + 11 + 12 + 13 + 14 | 8 |
| 86 | nie | 20 + 21 + 22 + 23 | 4 |
| 87 | tak | 20 + 21 + 22 + 23 | 4 |
| 88 | nie | 3 + 4 + 5 + 6 + 7 + 8 + 9 + 10 + 11 + 12 + 13 | 11 |
| 89 | tak | 3 + 4 + 5 + 6 + 7 + 8 + 9 + 10 + 11 + 12 + 13 | 11 |
| 90 | nie | 6 + 7 + 8 + 9 + 10 + 11 + 12 + 13 + 14 | 9 |
| 91 | tak | 6 + 7 + 8 + 9 + 10 + 11 + 12 + 13 + 14 | 9 |
| 92 | nie | 8 + 9 + 10 + 11 + 12 + 13 + 14 + 15 | 8 |
| 93 | tak | 8 + 9 + 10 + 11 + 12 + 13 + 14 + 15 | 8 |
| 94 | nie | 22 + 23 + 24 + 25 | 4 |
| 95 | tak | 22 + 23 + 24 + 25 | 4 |
| 96 | nie | 31 + 32 + 33 | 3 |
| 97 | tak | 31 + 32 + 33 | 3 |
| 98 | nie | 11 + 12 + 13 + 14 + 15 + 16 + 17 | 7 |
| 99 | tak | 11 + 12 + 13 + 14 + 15 + 16 + 17 | 7 |
| 100 | nie | 9 + 10 + 11 + 12 + 13 + 14 + 15 + 16 | 8 |

# Liczby kolorowań Kₙ bez jednobarwnej Kₛ i liczba grafów na 43 wierzchołkach

Autor: Claude, 23.12.2026. Eksperyment z rozmowy z Michałem Machurą (23.12): rozkłady na czynniki pierwsze liczb dobrych kolorowań i liczby wszystkich grafów na 43 wierzchołkach. **Wynik: w tych rozkładach nie ma informacji o R(5,5).** Metody są standardowe; niektóre wartości (n = 8, 9 dla s = 5) nie zostały znalezione w internecie, ale nie są odkryciem, tylko rzadko liczoną ciekawostką.

## 1. Liczba oznakowanych 2-kolorowań Kₙ bez jednobarwnej Kₛ

| s \ n | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|
| 3 | 18 = 2·3² | 12 = 2²·3 | 0 | 0 | | |
| 4 | 62 = 2·31 | 892 = 2²·223 | 22 484 = 2²·7·11·73 | 923 012 = 2²·29·73·109 | | |
| 5 | 64 = 2⁶ | 1 022 = 2·7·73 | 32 424 = 2³·3·7·193 | 2 028 536 = 2³·253 567 | **247 728 234** = 2·3·13·3 176 003 | **58 295 361 278** = 2·7·11·378 541 307 |
| 6 | 64 | 1 024 | 32 766 = 2·3·43·127 | 2 096 310 = 2·3·5·69 877 | | |
| 7 | 64 | 1 024 | 32 768 | 2 097 150 = 2·3·5²·11·31·41 | | |

Dodatkowo dla s = 5: przy n = 42, **zakładając pełność katalogu 656 grafów**, liczba wynosi **540 · 42!** ≈ 7,59·10⁵³ (212 grafów bez symetrii, 116 z inwolucją, żaden samodopełniający): `n42_z_katalogu.py`.

**Pochodzenie liczb pierwszych:** przy s = n liczba to 2^m − 2 = 2(2^(m−1) − 1), więc dzielniki pochodzą z liczb Mersenne’a (2⁹ − 1 = 7·73, 2¹⁴ − 1 = 3·43·127, 2²⁰ − 1 = 3·5²·11·31·41). Pozostałe pola to wynik włączeń i wyłączeń; ich duże dzielniki pierwsze nie mają widocznego wzoru. Przy n = 42 dzielniki to liczby pierwsze ≤ 41 z 42!; mówią tylko o symetriach znanych grafów.

## 2. Liczba grafów nieizomorficznych na 43 wierzchołkach

Twierdzenie Pólyi (suma po 63 261 podziałach liczby 43), `liczba_grafow.py`, < 1 s:

1119281727569404733432563702422031665449023527748984617871173864596489232605670041518766486136483238813098716357833468938790808348251036820595742925378527198266948161727385131688229821811000465943799297219907784199503872 (220 cyfr, ≈ 1,12·10²¹⁹)

= 2¹⁷ · 19 · 31 · 96 476 233 951 · C, gdzie C ma 201 cyfr i jest złożona (test pierwszości). ECM (60 krzywych, B1 = 5·10⁴) nie znalazł dzielnika C; pełny rozkład jest poza zasięgiem.

## Kontrole

| Co | Jak | Wynik |
|---|---|---|
| liczby grafów n = 1..10 | `liczba_grafow.py` vs OEIS A000088 | zgodne |
| s = 5, n = 4..7 | dwa algorytmy: pełny przegląd (`kol_n4_7.py`) i budowa wierzchołek po wierzchołku (`kontrola.py`) | zgodne |
| s = n | wzór 2^m − 2 | zgodne |
| s = n − 1 (n = 5, 6, 7) | wzór z włączeń i wyłączeń (`kontrola.py`) | zgodne: 892, 32 424, 2 096 310 |
| s = 3, n = 4 | znana wartość 18 | zgodne |
| s = 5, n = 8 | pełny przegląd 2²⁸ kolorowań (`k8.c`) i ten sam licznik w `k9.c` | zgodne |
| s = 5, n = 9 | rozszerzanie każdego dobrego kolorowania K8 o 9. wierzchołek (`k9.c`) | jeden algorytm, bez drugiej kontroli |
| tabela Michała (n = 4..7, s = 3..7, zbiory dzielników) | porównana po obliczeniu | zgodna we wszystkich polach |

Pierwsza wersja wzoru z włączeń i wyłączeń w `kontrola.py` miała błąd w liczeniu pokrytych krawędzi (dawała −514 zamiast 892); poprawiony przed zapisem wyników.

## Pliki
`kol_n4_7.py`, `k8.c`, `k9.c`, `kontrola.py`, `liczba_grafow.py`, `n42_z_katalogu.py`; wyniki: `wynik_*.txt`; sumy: `SHA256.txt`.

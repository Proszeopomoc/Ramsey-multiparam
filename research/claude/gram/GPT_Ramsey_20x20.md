# Tabela Ramseya 20 × 20 w modelu czterowymiarowym

**Trzy warianty tego samego rachunku.** Każda z poniższych tabel zawiera 400 pól. Wariant A zachowuje 40 w polu $(4,6)$ z ilustracji. Wariant B pozwala sprawdzić, co zmienia wymóg całkowitości, a wariant C pokazuje wrażliwość wyniku na wybór danych wejściowych.

**Ważne ograniczenie.** W każdym wariancie pole $(5,5)$ ma wartość 43, ponieważ wszystkie trzy używają tych samych danych do indeksu 5 i tego samego założenia o rzędzie macierzy. To jedno obliczenie. W polu $(6,6)$ każdy wariant daje wynik poniżej udowodnionej granicy 102. Liczby w dalszej części tabel to wyniki eksperymentu matematycznego.

## Jak czytać tabele

- Pierwsze cztery wiersze oraz symetryczne kolumny są danymi wejściowymi. Pierwsze dwa wiersze to $1$ i $n$. W trzecim wierszu liczby do $n=9$ są dokładne, w czwartym do $n=5$.
- Blok od $(5,5)$ do $(20,20)$ zawiera **256 obliczonych pól**. Wyróżniono przekątną. Przecinek oznacza część dziesiętną. Wszystkie wartości są zapisane bez zaokrąglania.
- Warianty A i C wykorzystują odpowiednio górne i dolne oszacowania jako dane. Ich wyniki nie wyznaczają granic dla rzeczywistych liczb Ramseya.

## Porównanie przekątnych

| $n$ | A · górne dane | B · zgodna parzystość | C · dolne dane | Porównanie z DS1.18 |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 1 | 1 | 1 |
| 2 | 2 | 2 | 2 | 2 |
| 3 | 6 | 6 | 6 | 6 |
| 4 | 18 | 18 | 18 | 18 |
| 5 | 43 | 43 | 43 | 43–46 |
| 6 | 100 | 100 | 84 | 102–160 |
| 7 | 227,25 | 218 | 162 | 205–492 |
| 8 | 459,25 | 444 | 249,25 | 282–1518 |
| 9 | 867 | 867 | 451 | 565–4956 |
| 10 | 1558,25 | 1527 | 644 | 798–16 064 |
| 11 | 2582,25 | 2542 | 867,25 | — |
| 12 | 4122 | 4122 | 1311 | — |
| 13 | 6416,25 | 6350 | 1666 | — |
| 14 | 9642,25 | 9559 | 1966 | — |
| 15 | 14067,25 | 13965 | 2391 | — |
| 16 | 24604,25 | 24463 | 2948 | — |
| 17 | 40073,25 | 39889 | 4010,25 | — |
| 18 | 62271 | 62271 | 4647,25 | — |
| 19 | 92582,25 | 92294 | 5186 | — |
| 20 | 133050,25 | 132702 | 5802 | — |

Kreska oznacza, że w tym zestawieniu nie podano przedziału porównawczego. Przedziały dla indeksów 5–10 pochodzą z tabel Ia i Ib przeglądu [1].

## Reguła obliczeń

Niech $a_n$ i $b_n$ oznaczają dane w polach $(3,n)$ i $(4,n)$. Z pierwszych czterech iloczynów skalarnych otrzymujemy

$$
v_n=\left(1,\ n-1,\ a_n-2n+1,\ \frac{b_n+n-2a_n}{2}\right).
$$

Każde pole obliczamy według tej samej reguły

$$
\widehat R(i,j)=v_i\cdot v_j.
$$

Na przekątnej daje to

$$
\widehat R(n,n)=1+(n-1)^2+(a_n-2n+1)^2+
\frac{(b_n+n-2a_n)^2}{4}.
$$

Wariant A daje $v_5=(1,4,5,1)$, $v_6=(1,5,7,5)$ i $v_7=(1,6,10,9{,}5)$. Stąd $\widehat R(5,6)=61$, $\widehat R(6,6)=100$ i $\widehat R(7,7)=227{,}25$.

Z samego kwadratu 5 × 5 nie da się ustalić pozostałych danych. Dla $n=6,\ldots,20$ potrzeba jeszcze 15 wartości czwartego wiersza oraz 11 wartości trzeciego wiersza dla $n=10,\ldots,20$. Cztery wartości $a_6,\ldots,a_9$ są znane dokładnie.

## Dane do odtworzenia obliczeń

| $n$ | $a_n$ A i B | $b_n$ A | $b_n$ B | $a_n$ C | $b_n$ C |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 3 | 4 | 4 | 3 | 4 |
| 3 | 6 | 9 | 9 | 6 | 9 |
| 4 | 9 | 18 | 18 | 9 | 18 |
| 5 | 14 | 25 | 25 | 14 | 25 |
| 6 | 18 | 40 | 40 | 18 | 36 |
| 7 | 23 | 58 | 57 | 23 | 49 |
| 8 | 28 | 79 | 78 | 28 | 59 |
| 9 | 36 | 105 | 105 | 36 | 73 |
| 10 | 41 | 135 | 134 | 40 | 92 |
| 11 | 50 | 170 | 169 | 47 | 102 |
| 12 | 59 | 210 | 210 | 53 | 128 |
| 13 | 68 | 256 | 255 | 61 | 139 |
| 14 | 77 | 307 | 306 | 67 | 148 |
| 15 | 87 | 364 | 363 | 74 | 159 |
| 16 | 97 | 461 | 460 | 82 | 170 |
| 17 | 109 | 570 | 569 | 92 | 200 |
| 18 | 120 | 690 | 690 | 100 | 205 |
| 19 | 132 | 822 | 821 | 106 | 213 |
| 20 | 145 | 967 | 966 | 111 | 234 |

## A · Dane z górnych granic

Dla trzeciego wiersza przyjęto wartości dokładne i górne granice z tabel Ia i IIa [1]. Dla czwartego wiersza do $n=15$ użyto wartości dokładnych i granic z tabeli Ib, w tym 40 dla $(4,6)$. Dalej przyjęto robocze oszacowanie $b_n=b_{n-1}+a_n$, zgodne z klasyczną nierównością rekurencyjną. Od $b_{15}=364$ daje to kolejno 461, 570, 690, 822 i 967. Zmiana sposobu ustalania danych przy $n=16$ wpływa na widoczny skok przekątnej.

**Rząd macierzy wynosi 4.** Liczba pól ułamkowych wynosi 187 z 400, licząc obie symetryczne połowy.

| $i\backslash j$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | **1** | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 1 | **2** | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| 3 | 1 | 3 | **6** | 9 | 14 | 18 | 23 | 28 | 36 | 41 | 50 | 59 | 68 | 77 | 87 | 97 | 109 | 120 | 132 | 145 |
| 4 | 1 | 4 | 9 | **18** | 25 | 40 | 58 | 79 | 105 | 135 | 170 | 210 | 256 | 307 | 364 | 461 | 570 | 690 | 822 | 967 |
| 5 | 1 | 5 | 14 | 25 | **43** | 61 | 84,5 | 109,5 | 149 | 178,5 | 226,5 | 277 | 330,5 | 386,5 | 449,5 | 532,5 | 629,5 | 728 | 836,5 | 955,5 |
| 6 | 1 | 6 | 18 | 40 | 61 | **100** | 148,5 | 204,5 | 279 | 357,5 | 456,5 | 568 | 694,5 | 833,5 | 989,5 | 1245,5 | 1535,5 | 1851 | 2198,5 | 2580,5 |
| 7 | 1 | 7 | 23 | 58 | 84,5 | 148,5 | **227,25** | 320,25 | 438,5 | 574,25 | 735,75 | 921 | 1134,75 | 1372,25 | 1638,75 | 2095,25 | 2609,75 | 3176 | 3799,75 | 4485,75 |
| 8 | 1 | 8 | 28 | 79 | 109,5 | 204,5 | 320,25 | **459,25** | 629,5 | 838,25 | 1075,75 | 1352 | 1674,75 | 2036,25 | 2441,75 | 3157,25 | 3960,75 | 4852 | 5833,75 | 6913,75 |
| 9 | 1 | 9 | 36 | 105 | 149 | 279 | 438,5 | 629,5 | **867** | 1152,5 | 1482,5 | 1865 | 2310,5 | 2808,5 | 3367,5 | 4346,5 | 5447,5 | 6666 | 8008,5 | 9485,5 |
| 10 | 1 | 10 | 41 | 135 | 178,5 | 357,5 | 574,25 | 838,25 | 1152,5 | **1558,25** | 2004,75 | 2530 | 3149,75 | 3848,25 | 4631,75 | 6045,25 | 7628,75 | 9395 | 11340,75 | 13481,75 |
| 11 | 1 | 11 | 50 | 170 | 226,5 | 456,5 | 735,75 | 1075,75 | 1482,5 | 2004,75 | **2582,25** | 3261 | 4061,25 | 4962,75 | 5974,25 | 7795,75 | 9837,25 | 12113 | 14620,25 | 17379,25 |
| 12 | 1 | 12 | 59 | 210 | 277 | 568 | 921 | 1352 | 1865 | 2530 | 3261 | **4122** | 5139 | 6286 | 7573 | 9900 | 12507 | 15416 | 18621 | 22148 |
| 13 | 1 | 13 | 68 | 256 | 330,5 | 694,5 | 1134,75 | 1674,75 | 2310,5 | 3149,75 | 4061,25 | 5139 | **6416,25** | 7859,75 | 9479,25 | 12428,75 | 15730,25 | 19421 | 23487,25 | 27962,25 |
| 14 | 1 | 14 | 77 | 307 | 386,5 | 833,5 | 1372,25 | 2036,25 | 2808,5 | 3848,25 | 4962,75 | 6286 | 7859,75 | **9642,25** | 11641,75 | 15311,25 | 19414,75 | 24011 | 29074,75 | 34647,75 |
| 15 | 1 | 15 | 87 | 364 | 449,5 | 989,5 | 1638,75 | 2441,75 | 3367,5 | 4631,75 | 5974,25 | 7573 | 9479,25 | 11641,75 | **14067,25** | 18542,75 | 23544,25 | 29154 | 35334,25 | 42136,25 |
| 16 | 1 | 16 | 97 | 461 | 532,5 | 1245,5 | 2095,25 | 3157,25 | 4346,5 | 6045,25 | 7795,75 | 9900 | 12428,75 | 15311,25 | 18542,75 | **24604,25** | 31363,75 | 38977 | 47363,75 | 56594,75 |
| 17 | 1 | 17 | 109 | 570 | 629,5 | 1535,5 | 2609,75 | 3960,75 | 5447,5 | 7628,75 | 9837,25 | 12507 | 15730,25 | 19414,75 | 23544,25 | 31363,75 | **40073,25** | 49906 | 60737,25 | 72659,25 |
| 18 | 1 | 18 | 120 | 690 | 728 | 1851 | 3176 | 4852 | 6666 | 9395 | 12113 | 15416 | 19421 | 24011 | 29154 | 38977 | 49906 | **62271** | 75891 | 90883 |
| 19 | 1 | 19 | 132 | 822 | 836,5 | 2198,5 | 3799,75 | 5833,75 | 8008,5 | 11340,75 | 14620,25 | 18621 | 23487,25 | 29074,75 | 35334,25 | 47363,75 | 60737,25 | 75891 | **92582,25** | 110955,25 |
| 20 | 1 | 20 | 145 | 967 | 955,5 | 2580,5 | 4485,75 | 6913,75 | 9485,5 | 13481,75 | 17379,25 | 22148 | 27962,25 | 34647,75 | 42136,25 | 56594,75 | 72659,25 | 90883 | 110955,25 | **133050,25** |

## B · Dane o zgodnej parzystości

Pozostawiono trzeci wiersz z A. Dla $n\ge5$ zmniejszono $b_n$ z A o 1 tylko tam, gdzie $b_n$ i $n$ mają różną parzystość. To wybór eksperymentalny. W tym modelu warunek $b_n\equiv n\pmod 2$ jest konieczny i wystarczający do uzyskania całkowitej przekątnej, bo ostatnia współrzędna jest całkowita albo połówkowa. Gdy wszystkie współrzędne są całkowite, także wszystkie iloczyny skalarne są całkowite. Żadnego wyniku nie zaokrąglano.

**Rząd macierzy wynosi 4.** Liczba pól ułamkowych wynosi 0 z 400, licząc obie symetryczne połowy.

| $i\backslash j$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | **1** | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 1 | **2** | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| 3 | 1 | 3 | **6** | 9 | 14 | 18 | 23 | 28 | 36 | 41 | 50 | 59 | 68 | 77 | 87 | 97 | 109 | 120 | 132 | 145 |
| 4 | 1 | 4 | 9 | **18** | 25 | 40 | 57 | 78 | 105 | 134 | 169 | 210 | 255 | 306 | 363 | 460 | 569 | 690 | 821 | 966 |
| 5 | 1 | 5 | 14 | 25 | **43** | 61 | 84 | 109 | 149 | 178 | 226 | 277 | 330 | 386 | 449 | 532 | 629 | 728 | 836 | 955 |
| 6 | 1 | 6 | 18 | 40 | 61 | **100** | 146 | 202 | 279 | 355 | 454 | 568 | 692 | 831 | 987 | 1243 | 1533 | 1851 | 2196 | 2578 |
| 7 | 1 | 7 | 23 | 57 | 84 | 146 | **218** | 308 | 428 | 554 | 711 | 895 | 1097 | 1326 | 1583 | 2020 | 2513 | 3059 | 3651 | 4307 |
| 8 | 1 | 8 | 28 | 78 | 109 | 202 | 308 | **444** | 619 | 815 | 1048 | 1326 | 1634 | 1987 | 2383 | 3079 | 3861 | 4735 | 5682 | 6732 |
| 9 | 1 | 9 | 36 | 105 | 149 | 279 | 428 | 619 | **867** | 1142 | 1472 | 1865 | 2300 | 2798 | 3357 | 4336 | 5437 | 6666 | 7998 | 9475 |
| 10 | 1 | 10 | 41 | 134 | 178 | 355 | 554 | 815 | 1142 | **1527** | 1969 | 2504 | 3101 | 3791 | 4565 | 5959 | 7521 | 9278 | 11181 | 13292 |
| 11 | 1 | 11 | 50 | 169 | 226 | 454 | 711 | 1048 | 1472 | 1969 | **2542** | 3235 | 4008 | 4901 | 5903 | 7705 | 9725 | 11996 | 14456 | 17185 |
| 12 | 1 | 12 | 59 | 210 | 277 | 568 | 895 | 1326 | 1865 | 2504 | 3235 | **4122** | 5113 | 6260 | 7547 | 9874 | 12481 | 15416 | 18595 | 22122 |
| 13 | 1 | 13 | 68 | 255 | 330 | 692 | 1097 | 1634 | 2300 | 3101 | 4008 | 5113 | **6350** | 7785 | 9395 | 12325 | 15605 | 19304 | 23310 | 27755 |
| 14 | 1 | 14 | 77 | 306 | 386 | 831 | 1326 | 1987 | 2798 | 3791 | 4901 | 6260 | 7785 | **9559** | 11549 | 15199 | 19281 | 23894 | 28889 | 34432 |
| 15 | 1 | 15 | 87 | 363 | 449 | 987 | 1583 | 2383 | 3357 | 4565 | 5903 | 7547 | 9395 | 11549 | **13965** | 18421 | 23401 | 29037 | 35139 | 41911 |
| 16 | 1 | 16 | 97 | 460 | 532 | 1243 | 2020 | 3079 | 4336 | 5959 | 7705 | 9874 | 12325 | 15199 | 18421 | **24463** | 31201 | 38860 | 47149 | 56350 |
| 17 | 1 | 17 | 109 | 569 | 629 | 1533 | 2513 | 3861 | 5437 | 7521 | 9725 | 12481 | 15605 | 19281 | 23401 | 31201 | **39889** | 49789 | 60501 | 72393 |
| 18 | 1 | 18 | 120 | 690 | 728 | 1851 | 3059 | 4735 | 6666 | 9278 | 11996 | 15416 | 19304 | 23894 | 29037 | 38860 | 49789 | **62271** | 75774 | 90766 |
| 19 | 1 | 19 | 132 | 821 | 836 | 2196 | 3651 | 5682 | 7998 | 11181 | 14456 | 18595 | 23310 | 28889 | 35139 | 47149 | 60501 | 75774 | **92294** | 110637 |
| 20 | 1 | 20 | 145 | 966 | 955 | 2578 | 4307 | 6732 | 9475 | 13292 | 17185 | 22122 | 27755 | 34432 | 41911 | 56350 | 72393 | 90766 | 110637 | **132702** |

## C · Dane z dolnych granic

Wykorzystano wartości dokładne i dolne granice z tabel Ia do $n=15$ oraz IIa dla $n=16,\ldots,20$ [1]. To stały zestaw porównawczy z przeglądu z 2026 r. W tym wariancie $b_6=36$, co świadomie zmienia wartość 40 z ilustracji. Pozwala to zmierzyć wpływ założeń na wynik.

**Rząd macierzy wynosi 4.** Liczba pól ułamkowych wynosi 88 z 400, licząc obie symetryczne połowy.

| $i\backslash j$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | **1** | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 1 | **2** | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| 3 | 1 | 3 | **6** | 9 | 14 | 18 | 23 | 28 | 36 | 40 | 47 | 53 | 61 | 67 | 74 | 82 | 92 | 100 | 106 | 111 |
| 4 | 1 | 4 | 9 | **18** | 25 | 36 | 49 | 59 | 73 | 92 | 102 | 128 | 139 | 148 | 159 | 170 | 200 | 205 | 213 | 234 |
| 5 | 1 | 5 | 14 | 25 | **43** | 59 | 80 | 99,5 | 133 | 153 | 180,5 | 212 | 244 | 267 | 295 | 327 | 376,5 | 405,5 | 428 | 453 |
| 6 | 1 | 6 | 18 | 36 | 59 | **84** | 116 | 143,5 | 189 | 226 | 261,5 | 317 | 358 | 388 | 425 | 466 | 543,5 | 575,5 | 604 | 648 |
| 7 | 1 | 7 | 23 | 49 | 80 | 116 | **162** | 200,5 | 264 | 320 | 368,5 | 452 | 508 | 549 | 600 | 656 | 769,5 | 810,5 | 849 | 915 |
| 8 | 1 | 8 | 28 | 59 | 99,5 | 143,5 | 200,5 | **249,25** | 331,5 | 397,5 | 461,25 | 561,5 | 635,5 | 689 | 755,5 | 829,5 | 970,75 | 1028,25 | 1079 | 1158 |
| 9 | 1 | 9 | 36 | 73 | 133 | 189 | 264 | 331,5 | **451** | 527 | 622,5 | 744 | 856 | 935 | 1033 | 1145 | 1332,5 | 1429,5 | 1506 | 1601 |
| 10 | 1 | 10 | 40 | 92 | 153 | 226 | 320 | 397,5 | 527 | **644** | 741,5 | 917 | 1030 | 1112 | 1215 | 1328 | 1565,5 | 1645,5 | 1722 | 1860 |
| 11 | 1 | 11 | 47 | 102 | 180,5 | 261,5 | 368,5 | 461,25 | 622,5 | 741,5 | **867,25** | 1052,5 | 1199,5 | 1304 | 1434,5 | 1581,5 | 1851,75 | 1970,25 | 2070 | 2215 |
| 12 | 1 | 12 | 53 | 128 | 212 | 317 | 452 | 561,5 | 744 | 917 | 1052,5 | **1311** | 1468 | 1582 | 1726 | 1883 | 2227,5 | 2333,5 | 2439 | 2642 |
| 13 | 1 | 13 | 61 | 139 | 244 | 358 | 508 | 635,5 | 856 | 1030 | 1199,5 | 1468 | **1666** | 1807 | 1984 | 2182 | 2564,5 | 2717,5 | 2851 | 3061 |
| 14 | 1 | 14 | 67 | 148 | 267 | 388 | 549 | 689 | 935 | 1112 | 1304 | 1582 | 1807 | **1966** | 2165 | 2390 | 2800 | 2983 | 3135 | 3352 |
| 15 | 1 | 15 | 74 | 159 | 295 | 425 | 600 | 755,5 | 1033 | 1215 | 1434,5 | 1726 | 1984 | 2165 | **2391** | 2649 | 3094,5 | 3313,5 | 3488 | 3715 |
| 16 | 1 | 16 | 82 | 170 | 327 | 466 | 656 | 829,5 | 1145 | 1328 | 1581,5 | 1883 | 2182 | 2390 | 2649 | **2948** | 3431,5 | 3697,5 | 3900 | 4134 |
| 17 | 1 | 17 | 92 | 200 | 376,5 | 543,5 | 769,5 | 970,75 | 1332,5 | 1565,5 | 1851,75 | 2227,5 | 2564,5 | 2800 | 3094,5 | 3431,5 | **4010,25** | 4297,75 | 4525 | 4817 |
| 18 | 1 | 18 | 100 | 205 | 405,5 | 575,5 | 810,5 | 1028,25 | 1429,5 | 1645,5 | 1970,25 | 2333,5 | 2717,5 | 2983 | 3313,5 | 3697,5 | 4297,75 | **4647,25** | 4907 | 5188 |
| 19 | 1 | 19 | 106 | 213 | 428 | 604 | 849 | 1079 | 1506 | 1722 | 2070 | 2439 | 2851 | 3135 | 3488 | 3900 | 4525 | 4907 | **5186** | 5471 |
| 20 | 1 | 20 | 111 | 234 | 453 | 648 | 915 | 1158 | 1601 | 1860 | 2215 | 2642 | 3061 | 3352 | 3715 | 4134 | 4817 | 5188 | 5471 | **5802** |

## Testy spójności

1. **Rząd i symetria.** Wszystkie trzy macierze są symetryczne i mają rząd dokładnie 4. Ich lewy górny blok 4 × 4 ma wyznacznik 4. Wszystkie większe kwadraty główne mają wyznacznik zero z samej konstrukcji. Kolejne zera nie są niezależnymi potwierdzeniami hipotezy o $R(5,5)$.
2. **Przeszkoda przy 6.** Dla $a_6=18$ otrzymujemy $\widehat R(6,6)=75+(b_6-30)^2/4$. Przy $36\le b_6\le40$ wyniki wynoszą kolejno 84, 87,25, 91, 95,25 i 100. Żaden nie osiąga 102. Nawet przy słabszej granicy $b_6\le41$ dodatkowa możliwość daje 105,25, czyli ułamek.
3. **Monotoniczność.** W A pole $(4,20)$ ma wartość 967, a $(5,20)$ ma 955,5. W B analogicznie otrzymujemy 966 i 955. Liczba Ramseya nie może maleć przy zwiększaniu pierwszego parametru.
4. **Ładunek.** W B dla $(4,18)$ mamy $c=120+569-690=-1$. Jest to sprzeczne z nierównością $R(s,t)\le R(s-1,t)+R(s,t-1)$. Sama całkowitość nie wystarcza do zapewnienia zgodności z regułami Ramseya.

**Wniosek.** Już pierwszych sześć indeksów wyklucza opis całej rzeczywistej tabeli za pomocą czterech wymiarów. Rachunek pozostawia otwartą możliwość, że sam blok 5 × 5 ma rząd 4.

## Źródła i zakres danych

1. Stanisław P. Radziszowski, [Small Ramsey Numbers](https://www.cs.rit.edu/~spr/ElJC/sur.pdf), *Electronic Journal of Combinatorics*, DS1.18, 2026. Tabele Ia, Ib i IIa oraz nierówność 2.3.a. Tabela Ib uwzględnia wyniki przekazane autorowi przed publikacją. Dane w eksperymencie odnoszą się do wskazanej wersji zestawienia.
2. Vigleik Angeltveit i Brendan D. McKay, [R(5,5) ≤ 46](https://doi.org/10.1002/jgt.70029), *Journal of Graph Theory*.
3. [Ramsey Graph Repository, R(4,6)](https://www.ramseygraphs.org/cell/4/6) omawia pochodzenie granic 40 i 41.

Obliczenia zweryfikowano na liczbach wymiernych. Dla każdej macierzy sprawdzono 400 pól również przez mnożenie bloków $M_{:,1:4} A^{-1} M_{1:4,:}$, gdzie $A$ oznacza pierwsze cztery wiersze i kolumny, a zapis $1:4$ obejmuje indeksy od 1 do 4.

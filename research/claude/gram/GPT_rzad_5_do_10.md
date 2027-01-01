# Rząd tabeli liczb Ramseya od 5 × 5 do 10 × 10

**Wynik bez zakładania wartości 43.** Blok 6 × 6 rzeczywistej tabeli Ramseya musi mieć rząd co najmniej 5. Wynika to z jednego niezerowego minora, który w ogóle nie zawiera piątego wiersza ani piątej kolumny.

**Wynik warunkowy.** Jeżeli w tabeli przyjąć jednocześnie $R(6,6)=102$, $R(7,7)=205$ i $R(8,8)=282$, to przy granicach z tabel Ia i Ib [1] rząd bloku 8 × 8 musi wynosić co najmniej 6. Wniosek nie wymaga przyjęcia $R(5,5)=43$. Gdy pozostawimy 102 i 205 oraz ograniczymy rząd do 5, najmniejszą dopuszczalną przez sprawdzone warunki wartością dla $(8,8)$ jest 283.

**Zakres.** W całym tekście $M_n$ oznacza kwadrat o indeksach od 1 do $n$. Przykładowe uzupełnienia sprawdzono względem tabel Ia i Ib [1], symetrii, ścisłej monotoniczności poza pierwszym wierszem i kolumną oraz rekurencyjnego ograniczenia górnego. Zgodność z tymi testami nie wystarcza do ustalenia rzeczywistych liczb Ramseya. Dolne granice na przekątnej wykorzystano jako założenia do eksperymentu.

## 1. Rozmiar tabeli a wymiar

Macierz 6 × 6 ma sześć wierszy. Rząd to liczba liniowo niezależnych wierszy. Gdy macierz jest dodatnio półokreślona, jej rząd jest najmniejszym wymiarem rzeczywistej przestrzeni, w której da się ją zapisać jako macierz iloczynów skalarnych. Wymóg całkowitych współrzędnych jest dodatkowym ograniczeniem.

Pierwsze cztery wiersze i kolumny tworzą blok

$$
A=\begin{pmatrix}
1&1&1&1\\
1&2&3&4\\
1&3&6&9\\
1&4&9&18
\end{pmatrix},\qquad \det A=4.
$$

Dla $k>4$ niech $a_k=M_{3k}$, $b_k=M_{4k}$ i $d_k=M_{kk}$. Współrzędne rzutu na cztery początkowe kierunki wynikają z tego bloku

$$
p_k=\left(1,k-1,a_k-2k+1,\frac{b_k+k-2a_k}{2}\right).
$$

Jeżeli $M_n$ rozbijemy na bloki $A,B,B^T,C$, dopełnienie Schura to $S=C-B^TA^{-1}B$. Daje ono

$$
S_{ij}=M_{ij}-p_i\cdot p_j,\qquad
\operatorname{rank} M_n=4+\operatorname{rank}S.
$$

Tożsamość dla rzędu obowiązuje także bez założenia dodatniej półokreśloności. W dalszych obliczeniach oznaczamy $D_k=4S_{kk}$.

## 2. Dlaczego cztery wymiary odpadają przy 6 × 6

Dla $a_6=18$ otrzymujemy

$$
p_6=\left(1,5,7,\frac{b_6-30}{2}\right),\qquad
D_6=4d_6-300-(b_6-30)^2.
$$

Liczba $D_6$ jest wyznacznikiem podmacierzy o indeksach $1,2,3,4,6$. Przy $36\le b_6\le40$ i $d_6\ge102$ zachodzi

$$
D_6\ge408-300-100=8>0.
$$

Zatem $\operatorname{rank}M_6\ge5$. Nawet jeśli dopuścimy $b_6=41$ według starszej granicy z tabeli Ia, wyznacznik $4d_6-421$ nie może być zerem dla całkowitego $d_6$.

Przy $b_6=40$ wektor $p_6$ ma kwadrat długości 100. Dla założonego $d_6=102$ wystarczy dopisać jedną współrzędną $\sqrt 2$. Równoważnie można użyć dwóch współrzędnych 1 i 1. Dwie identyczne kolumny w macierzy współrzędnych dają jeden niezależny kierunek. W obu zapisach liczba 102 jest założeniem. Sam dodatkowy kierunek nie wyznacza jej wartości.

## 3. Test piątego wiersza

Niech $x=M_{55}$, $y=M_{46}$, $z=M_{56}$ i $t=M_{66}$. Dokładny wzór brzmi

$$
\det M_6=(x-43)\big[4t-300-(y-30)^2\big]-(2z-y-82)^2.
$$

Dla $x=43$ mamy $\det M_6=-(2z-y-82)^2$. Przy tym założeniu rząd 5 zachodzi dokładnie wtedy, gdy $2z=y+82$. Jeśli ta równość zawodzi, rząd wynosi 6 i macierz ma ujemny wyznacznik, co wyklucza reprezentację Grama w przestrzeni euklidesowej dowolnego wymiaru.

| $M_{46}$ | Wymagane $M_{56}$ przy $x=43$ i rzędzie 5 |
|---:|---:|
| 36 | 59 |
| 38 | 60 |
| 40 | 61 |

Wartości nieparzyste $y$ wymagałyby niecałkowitego $z$. W szczególności przy $y=40$ dane $x=43$, $z=61$ pozwalają uzyskać zarówno $t=102$, jak i $t=103$ przy takim samym rzędzie 5.

## 4. Test rzędu 5 na indeksach 7 i 8

Przyjmijmy testowo $d_6=102$, $d_7=205$ i $d_8=282$. Wówczas $a_6=18$, $a_7=23$, $a_8=28$ dają

$$
D_6=108-(b_6-30)^2,\quad
D_7=272-(b_7-39)^2,\quad
D_8=252-(b_8-48)^2.
$$

Gdyby rząd wynosił 5, dopełnienie Schura miałoby rząd 1. Ponieważ $D_6>0$, każdy $D_k$ byłby nieujemny i zachodziłoby

$$
D_6 D_k=(4S_{6k})^2.
$$

Liczba $4S_{6k}$ jest całkowita. Wystarczy zatem wykluczyć odpowiednie kwadraty liczb całkowitych. Dla $36\le b_6\le40$, $49\le b_7\le58$ i $59\le b_8\le79$ poniżej podano wszystkie możliwości przechodzące ten konieczny test. Znak „—” oznacza brak możliwości.

| $b_6$ | $D_6$ | $b_7$ dla 205 | $b_8$ dla 282 | $b_8$ dla 283 |
| ---: | ---: | ---: | ---: | ---: |
| 36 | 72 | 51 | — | 64 |
| 37 | 59 | — | — | 64 |
| 38 | 44 | — | — | 64 |
| 39 | 27 | — | 60, 63 | 64 |
| 40 | 8 | 51 | — | 64 |

Dla 205 pozostają tylko $b_6=36$ lub $40$ oraz $b_7=51$. Dla 282 jedyny pozostający wiersz ma $b_6=39$. Nie ma wspólnego wiersza. W konsekwencji rząd 5 odpada, nawet jeśli pominiemy w całości indeks 5.

Po zmianie $d_8$ na 283 we wzorze na $D_8$ zamiast 252 występuje 256. Pojawia się wspólne rozwiązanie z $b_8=64$. Gdy dodatkowo $x=43$, rząd 5 wymusza $M_{57}=81$ i $M_{58}=102$ przez zależność $2M_{5k}=4-11k+8a_k+b_k$.

## 5. Dwa jawne uzupełnienia 10 × 10

Przyjęto dolne granice z tabeli Ia na przekątnej od indeksu 5 do 10, z jednym odstępstwem w wariancie B dla indeksu 8. Poniższe wektory tworzą wariant A. W wariancie B zmienia się wyłącznie ósmy wektor, na $(1,7,13,8,0,0,0)$. Wartości każdej macierzy to iloczyny skalarne wektorów.

| Indeks | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1 | 2 | 1 | 0 | 0 | 0 | 0 |
| 4 | 1 | 3 | 2 | 2 | 0 | 0 | 0 |
| 5 | 1 | 4 | 5 | 1 | 0 | 0 | 0 |
| 6 | 1 | 5 | 7 | 5 | 1 | 1 | 0 |
| 7 | 1 | 6 | 10 | 6 | 4 | 4 | 0 |
| 8 | 1 | 7 | 13 | 7 | 3 | 2 | 1 |
| 9 | 1 | 8 | 19 | 11 | 3 | 3 | 0 |
| 10 | 1 | 9 | 21 | 15 | 5 | 5 | 0 |

### Wariant A · rząd 6

| $i\backslash j$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | **1** | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 1 | **2** | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| 3 | 1 | 3 | **6** | 9 | 14 | 18 | 23 | 28 | 36 | 40 |
| 4 | 1 | 4 | 9 | **18** | 25 | 40 | 51 | 62 | 85 | 100 |
| 5 | 1 | 5 | 14 | 25 | **43** | 61 | 81 | 101 | 139 | 157 |
| 6 | 1 | 6 | 18 | 40 | 61 | **102** | 139 | 167 | 235 | 278 |
| 7 | 1 | 7 | 23 | 51 | 81 | 139 | **205** | 235 | 329 | 395 |
| 8 | 1 | 8 | 28 | 62 | 101 | 167 | 235 | **282** | 396 | 467 |
| 9 | 1 | 9 | 36 | 85 | 139 | 235 | 329 | 396 | **565** | 667 |
| 10 | 1 | 10 | 40 | 100 | 157 | 278 | 395 | 467 | 667 | **798** |

Rzędy kolejnych bloków od 1 × 1 do 10 × 10 wynoszą **1, 2, 3, 4, 4, 5, 5, 6, 6, 6**.

### Wariant B · rząd 5

| $i\backslash j$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | **1** | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 1 | **2** | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| 3 | 1 | 3 | **6** | 9 | 14 | 18 | 23 | 28 | 36 | 40 |
| 4 | 1 | 4 | 9 | **18** | 25 | 40 | 51 | 64 | 85 | 100 |
| 5 | 1 | 5 | 14 | 25 | **43** | 61 | 81 | 102 | 139 | 157 |
| 6 | 1 | 6 | 18 | 40 | 61 | **102** | 139 | 167 | 235 | 278 |
| 7 | 1 | 7 | 23 | 51 | 81 | 139 | **205** | 221 | 329 | 395 |
| 8 | 1 | 8 | 28 | 64 | 102 | 167 | 221 | **283** | 392 | 457 |
| 9 | 1 | 9 | 36 | 85 | 139 | 235 | 329 | 392 | **565** | 667 |
| 10 | 1 | 10 | 40 | 100 | 157 | 278 | 395 | 457 | 667 | **798** |

Rzędy kolejnych bloków od 1 × 1 do 10 × 10 wynoszą **1, 2, 3, 4, 4, 5, 5, 5, 5, 5**.

W obu wariantach wszystkie 100 pól spełnia sprawdzone warunki. Wariant A pokazuje, że przy zadanej przekątnej rząd 6 wystarcza w tym eksperymencie, a test kwadratów dowodzi jego minimalności. Wariant B realizuje rząd 5 po zmianie wartości $(8,8)$ na 283 i zmianach w ósmym wierszu oraz kolumnie.

**Kontrola jednoznaczności.** W obu wariantach można podmienić $v_5$ na $(1,4,5,1,1,1,0)$. Otrzymujemy wtedy 45 w polu $(5,5)$ i zmiany w części piątego wiersza i kolumny. Rząd całego bloku 10 × 10 w każdym wariancie pozostaje ten sam. Obie zmodyfikowane macierze również przechodzą wymienione testy. Sama minimalizacja rzędu większej macierzy nie wyróżnia więc 43.

## 6. Powtórzenie testu kwadratów w Pythonie

Kod wymaga wyłącznie biblioteki standardowej.

~~~python
from math import isqrt

def mozliwe(b6, od, do, stala, przesuniecie):
    d6 = 108 - (b6 - 30)**2
    wyniki = []
    for b in range(od, do + 1):
        iloczyn = d6 * (stala - (b - przesuniecie)**2)
        if iloczyn >= 0 and isqrt(iloczyn)**2 == iloczyn:
            wyniki.append(b)
    return wyniki

for b6 in range(36, 41):
    dla205 = mozliwe(b6, 49, 58, 272, 39)
    dla282 = mozliwe(b6, 59, 79, 252, 48)
    dla283 = mozliwe(b6, 59, 79, 256, 48)
    assert not (dla205 and dla282)
    print(b6, dla205, dla282, dla283)
~~~

## Źródła i ograniczenia

1. Stanisław P. Radziszowski, [Small Ramsey Numbers](https://www.cs.rit.edu/~spr/ElJC/sur.pdf), DS1.18, 2026, tabele Ia i Ib. Wykorzystano wartości dokładne i dolne granice z Ia oraz górne z Ib tam, gdzie je podano. Tabela Ib zawiera też wyniki przekazane autorowi przed publikacją.
2. [Ramsey Graph Repository, R(6,6)](https://www.ramseygraphs.org/cell/6/6), [R(7,7)](https://www.ramseygraphs.org/cell/7/7) oraz [R(8,8)](https://www.ramseygraphs.org/cell/8/8). Konstrukcje uzasadniają dolne granice. Nie dowodzą równości.

Weryfikacja obejmuje arytmetykę dokładną na macierzach i podane testy liczbowe. Brakuje twierdzenia, które wiązałoby minimalny rząd z rzeczywistymi kolorowaniami. W szczególności liczby 282 i 283 pozostają tu danymi dwóch scenariuszy.

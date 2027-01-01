# Liczby Ramseya i wyznacznik tabeli 5 × 5

**Wynik.** Po zastąpieniu ostatniego pola tabeli przez $x$ otrzymujemy $\det M(x)=4(x-43)$. Liczba **43** jest jedyną wartością, dla której dołączenie piątego wiersza i piątej kolumny zachowuje rząd macierzy równy 4.

**Status matematyczny.** To ścisła własność podanej tabeli. Pozostaje wykazać, czy rzeczywiste liczby Ramseya spełniają warunek zachowania rzędu w tym kroku. Sam rachunek nie rozstrzyga hipotezy $R(5,5)=43$.

## 1. Dane i niewiadoma

Liczba $R(s,t)$ to najmniejsze $n$, dla którego każde czerwono-niebieskie kolorowanie krawędzi grafu pełnego $K_n$ zawiera czerwony $K_s$ lub niebieski $K_t$. Zamiana kolorów daje symetrię $R(s,t)=R(t,s)$.

Na ilustracji przyjęto $R(5,5)=43$. Aby sprawdzić, co wynika z pozostałych pól, oznaczmy tę jedną wartość przez $x$. Wszystkie pozostałe wpisy poniżej są znane dokładnie [1].

| $s$ / $t$ | 1 | 2 | 3 | 4 | 5 |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 1 | 2 | 3 | 4 | 5 |
| 3 | 1 | 3 | 6 | 9 | 14 |
| 4 | 1 | 4 | 9 | 18 | 25 |
| 5 | 1 | 5 | 14 | 25 | $x$ |

Według przywołanych źródeł [1, 2] zachodzi $43\le R(5,5)\le46$.

## 2. Skąd bierze się 43

Zapiszmy tabelę w postaci blokowej

$$
M(x)=\begin{pmatrix}A&b\\b^T&x\end{pmatrix},
\qquad
A=\begin{pmatrix}
1&1&1&1\\
1&2&3&4\\
1&3&6&9\\
1&4&9&18
\end{pmatrix},
\qquad
b=\begin{pmatrix}1\\5\\14\\25\end{pmatrix}.
$$

Ponieważ $\det A=4$, układ $Au=b$ ma dokładnie jedno rozwiązanie. Wynosi ono

$$
u=A^{-1}b=\begin{pmatrix}2\\-11/2\\4\\1/2\end{pmatrix}.
$$

Jeśli piąta kolumna ma być kombinacją liniową pierwszych czterech, jej współczynniki są już ustalone przez pierwsze cztery wiersze. W ostatnim wierszu ta sama kombinacja daje

$$
b^Tu=2-\frac{55}{2}+56+\frac{25}{2}=43.
$$

Odejmując od piątej kolumny tę kombinację pierwszych czterech kolumn, otrzymujemy kolumnę $(0,0,0,0,x-43)^T$. Taka operacja zachowuje wyznacznik. Rozwinięcie względem ostatniej kolumny daje

$$
\boxed{\det M(x)=\det A\,(x-b^TA^{-1}b)=4(x-43)=4x-172.}
$$

To samo obliczenie można wykonać za pomocą dopełnienia Schura. Wersja bez ułamków ma postać

$$
M(x)\begin{pmatrix}-4\\11\\-8\\-1\\2\end{pmatrix}
=\begin{pmatrix}0\\0\\0\\0\\2x-86\end{pmatrix}.
$$

Dla $x=43$ kolumny $C_i$ spełniają więc dokładnie zależność

$$
2C_5=4C_1-11C_2+8C_3+C_4.
$$

## 3. Związek z ładunkiem

Dla $s,t\ge2$ zdefiniujmy ładunek jako różnicę między sumą sąsiadów z góry i z lewej strony a wartością pola

$$
c(s,t)=R(s-1,t)+R(s,t-1)-R(s,t).
$$

Małe liczby ze znakiem minus na ilustracji oznaczają poprawkę $-c(s,t)$. Przykładowo $c(3,4)=4+6-9=1$ oraz $c(4,5)=14+18-25=7$.

Dla pola $(5,5)$ oba sąsiednie pola mają wartość 25. Stąd

$$
c(5,5)=50-x,\qquad
\boxed{\det M(x)=4\bigl(7-c(5,5)\bigr).}
$$

| $x$ | Ładunek $c(5,5)$ | Poprawka w tabeli | Wyznacznik | Rząd |
|---:|---:|---:|---:|---:|
| **43** | **7** | **−7** | **0** | **4** |
| 44 | 6 | −6 | 4 | 5 |
| 45 | 5 | −5 | 8 | 5 |
| 46 | 4 | −4 | 12 | 5 |

Rząd nie może spaść poniżej 4, ponieważ lewy górny blok $A$ ma niezerowy wyznacznik. Dla $x=R(5,5)$ otrzymujemy równoważność

$$
\boxed{
c(5,5)=7
\iff \det M(x)=0
\iff \operatorname{rank}M(x)=4
\iff R(5,5)=43.
}
$$

## 4. Interpretacja geometryczna

Macierz Grama zawiera iloczyny skalarne wektorów. Poszukajmy reprezentacji tabeli za pomocą reguły

$$
M_{ij}=v_i\cdot v_j=\sum_{k=1}^{4}v_{ik}v_{jk}.
$$

Dla pierwszych czterech wierszy można wybrać poniższe wektory. Ich iloczyny skalarne odtwarzają cały blok $A$.

| Wektor | Pierwsza współrzędna | Druga | Trzecia | Czwarta |
|---|---:|---:|---:|---:|
| $v_1$ | 1 | 0 | 0 | 0 |
| $v_2$ | 1 | 1 | 0 | 0 |
| $v_3$ | 1 | 2 | 1 | 0 |
| $v_4$ | 1 | 3 | 2 | 2 |

### Wyprowadzenie piątego wektora

Przyjmijmy, że $v_5=(a,b,c,d)$ leży w tej samej przestrzeni czterowymiarowej. Z wartości $1,5,14,25$ w piątej kolumnie wynikają kolejno

$$
\begin{aligned}
a&=1,\\
a+b&=5,\\
a+2b+c&=14,\\
a+3b+2c+2d&=25.
\end{aligned}
$$

Po podstawieniu otrzymujemy $a=1$, $b=4$, $c=5$, $d=1$. Zatem

$$
v_5=(1,4,5,1),\qquad
v_5\cdot v_5=1^2+4^2+5^2+1^2=\boxed{43}.
$$

| Para | Iloczyn skalarny | Wynik |
|---|---|---:|
| $(2,2)$ | $1+1$ | 2 |
| $(3,3)$ | $1+4+1$ | 6 |
| $(3,4)$ | $1+6+2$ | 9 |
| $(3,5)$ | $1+8+5$ | 14 |
| $(4,4)$ | $1+9+4+4$ | 18 |
| $(4,5)$ | $1+12+10+2$ | 25 |
| $(5,5)$ | $1+16+25+1$ | **43** |

### Dlaczego geometria dopuszcza także 44, 45 i 46

Dodajmy do każdego z pierwszych czterech wektorów piątą współrzędną równą zero. Wtedy dla dowolnego $x\ge43$ możemy wybrać

$$
v_5=(1,4,5,1,\sqrt{x-43}).
$$

Wszystkie znane iloczyny skalarne pozostają bez zmian, a kwadrat długości piątego wektora wynosi $x$. Przykładowo wektor $(1,4,5,1,1)$ daje 44 przy identycznych pozostałych wpisach.

**Wniosek.** Liczba 43 jest najmniejszą wartością zgodną z reprezentacją Grama oraz jedyną, która nie wymaga piątego wymiaru. Aby wykluczyć większe wartości, potrzeba argumentu wynikającego z własności kolorowań.

## 5. Sprawdzenie na mniejszych tabelach

Niech $M_n$ oznacza lewy górny kwadrat rozmiaru $n$ w tabeli. Wyznaczniki kolejnych bloków dla znanych wartości oraz założenia $x=43$ wynoszą

| Rozmiar | Wartość na przekątnej | Wyznacznik | Rząd |
|---:|---:|---:|---:|
| 1 × 1 | 1 | 1 | 1 |
| 2 × 2 | 2 | 1 | 2 |
| 3 × 3 | 6 | 1 | 3 |
| 4 × 4 | 18 | 4 | 4 |
| 5 × 5 | 43 (założenie) | 0 | 4 |

Pierwsze zero pojawia się w piątym kroku **pod warunkiem** $x=43$. Aby przetestować samą regułę, w każdym bloku niezależnie zastąpmy jego ostatnie pole przez $y$ i rozwiążmy równanie $\det M_n(y)=0$.

| Rozmiar | Wyznacznik z niewiadomą | Wynik reguły | Wartość znana lub zakres |
|---:|---:|---:|---:|
| 2 × 2 | $y-1$ | 1 | 2 |
| 3 × 3 | $y-5$ | 5 | 6 |
| 4 × 4 | $y-14$ | 14 | 18 |
| 5 × 5 | $4(y-43)$ | 43 | 43–46 |

Na trzech wcześniejszych etapach reguła zaniża znany wynik. Nie można więc przyjmować zerowego wyznacznika na każdym kolejnym poziomie.

## 6. Próba rozszerzenia do 6 × 6

Przyjmijmy warunkowo $R(5,5)=43$. Oznaczmy $R(4,6)=y$. Wartość 40 widoczna na ilustracji jest raportowaną górną granicą [3]. W tym teście wykorzystujemy znane wartości $R(1,6)=1$, $R(2,6)=6$ oraz $R(3,6)=18$.

Jeśli również szósty wektor ma pozostać w czterech wymiarach, to pierwsze cztery iloczyny skalarne wymuszają

$$
v_6=\left(1,5,7,\frac{y-30}{2}\right).
$$

W tym modelu otrzymujemy

$$
\widehat R(5,6)=41+\frac y2,\qquad
\widehat R(6,6)=75+\frac{(y-30)^2}{4}.
$$

Daszek oznacza przewidywanie modelu. Dla $y=40$ mamy $v_6=(1,5,7,5)$.

| Para | Wynik | Rola w obliczeniu |
|---|---:|---|
| $(1,6)$ | 1 | Dane |
| $(2,6)$ | 6 | Dane |
| $(3,6)$ | 18 | Dane |
| $(4,6)$ | 40 | Założenie |
| $(5,6)$ | 61 | Przewidywanie |
| $(6,6)$ | 100 | Przewidywanie sprzeczne ze znaną dolną granicą |

Co więcej, dla całego przedziału $36\le y\le40$ [3] model daje $\widehat R(6,6)\le100$. Istnieje kolorowanie na 101 wierzchołkach, które dowodzi $R(6,6)\ge102$ [1]. Zmiana wartości $y$ wewnątrz tego przedziału nie usuwa sprzeczności.

## 7. Co pozostaje do udowodnienia

Aby uzyskać dowód $R(5,5)=43$ tą drogą, wystarczyłoby wykazać z własności kolorowań, że rzeczywista macierz $M$ ma rząd co najwyżej 4. Równoważnym celem byłoby wykazanie $\det M\le0$, ponieważ znana dolna granica $R(5,5)\ge43$ już daje $\det M\ge0$.

Obliczenie wyznacznika nie korzysta z pełności katalogu 656 grafów. Pozostaje jednak zasadnicze pytanie, dlaczego akurat przy przejściu od 4 do 5 miałaby zachodzić zależność liniowa kolumn. Samo przepisanie tego warunku jako $2R(5,5)=86$ powtarza tezę. Potrzebny jest niezależny argument kombinatoryczny.

## 8. Kod do odtworzenia obliczeń

Poniższy skrypt w Pythonie wykorzystuje bibliotekę SymPy i dokładną arytmetykę. Sprawdza rachunki macierzowe oraz testy modelu. Nie przeszukuje kolorowań grafów.

~~~python
from sympy import Matrix, symbols, factor

x, y = symbols("x y")
M = Matrix([
    [1, 1, 1,  1,  1],
    [1, 2, 3,  4,  5],
    [1, 3, 6,  9, 14],
    [1, 4, 9, 18, 25],
    [1, 5, 14, 25, x],
])
A, b = M[:4, :4], M[:4, 4]
u = A.inv() * b
assert A.det() == 4
assert b.dot(u) == 43
assert M.det().expand() == 4*x - 172
assert M * Matrix([-4, 11, -8, -1, 2]) == Matrix([0, 0, 0, 0, 2*x-86])

for k in range(43, 47):
    T = M.subs(x, k)
    print(k, 50-k, T.det(), T.rank())
    assert T.rank() == (4 if k == 43 else 5)

for n in range(2, 6):
    T = M[:n, :n]
    T[n-1, n-1] = y
    print(n, factor(T.det()))

V = Matrix([[1, 0, 0, 0], [1, 1, 0, 0],
            [1, 2, 1, 0], [1, 3, 2, 2]])
v5 = V.inv() * b
assert v5 == Matrix([1, 4, 5, 1])
W = V.col_join(v5.T)
assert W * W.T == M.subs(x, 43)

v6 = V.inv() * Matrix([1, 6, 18, y])
assert (v5.dot(v6) - (41+y/2)).expand() == 0
assert (v6.dot(v6) - (75+(y-30)**2/4)).expand() == 0
assert v5.dot(v6).subs(y, 40) == 61
assert max(v6.dot(v6).subs(y, k) for k in range(36, 41)) == 100
~~~

## Źródła

1. Stanisław P. Radziszowski, [Small Ramsey Numbers](https://www.cs.rit.edu/~spr/ElJC/sur.pdf), *Electronic Journal of Combinatorics*, DS1, rewizja 18, 2026. Tabele wartości i granic dla dwóch kolorów oraz opis konstrukcji na 101 wierzchołkach.
2. Vigleik Angeltveit i Brendan D. McKay, [R(5,5) ≤ 46](https://doi.org/10.1002/jgt.70029), *Journal of Graph Theory*. Dowód górnej granicy 46 i omówienie dolnej granicy 43.
3. [Ramsey Graph Repository, R(4,6)](https://www.ramseygraphs.org/cell/4/6). Zestawienie granic 36 i 40. Repozytorium wskazuje komunikację prywatną jako źródło granicy 40 i rozróżnia ją od opublikowanej granicy 41.


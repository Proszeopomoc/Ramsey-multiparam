# Od obserwacji na grafikach do ograniczenia rzędu macierzy

**Michał Machura · 1 stycznia 2027 · notatka badawcza**  
Obserwacja i pytanie badawcze pochodzą od Michała Machury. Wyprowadzenia, kod i testy powstały we współpracy z ChatGPT.

## Skąd wziął się pomysł

Na grafikach z tabelą liczb Ramseya Michał Machura zauważył, że każdej parze $(s,t)$ odpowiada prostokąt złożony z pierwszych $s$ wierszy i $t$ kolumn. Na przekątnej widać kolejne kwadratowe plansze. Przejście od $(4,4)$ do $(5,5)$ dodaje jeden wiersz i jedną kolumnę, a cały wcześniejszy kwadrat zostaje na miejscu. To samo widać przy przejściu do $(6,6)$.

![Trzy kolejne kwadraty tabeli. Do znanego bloku 4 × 4 dochodzą cztery znane liczby z każdej strony oraz niewiadoma x w rogu.](plansze.svg)

*Schemat odtworzony na podstawie grafik autora. Kolor zielony wskazuje znane wpisy dodane do poprzedniego bloku. Różowy róg pozostaje niewiadomą.*

Pierwotne grafiki przedstawiały również liczenie dróg i lokalne poprawki w komórkach. Autor wskazał, że to układ plansz naprowadził go na pytanie o wymiar. **Czy przy dodaniu piątej kolumny rośnie liczba liniowo niezależnych kolumn?** Poniższe obliczenia wykorzystują macierze. Poprawki z grafik nie są ich danymi wejściowymi.

### Dlaczego właśnie 43?

Niech $A$ oznacza znany blok 4 × 4 z grafiki, a $b=(1,5,14,25)^T$ cztery znane wpisy piątej kolumny. Ponieważ $\det A=4$, istnieje dokładnie jedna kombinacja pierwszych czterech kolumn zgodna z $b$. Jej współczynniki i wartość w ostatnim polu to

$$
u=A^{-1}b=(2,-11/2,4,1/2)^T,\qquad
b^Tu=2-55/2+56+25/2=43.
$$

Zatem $x=43$ zachowuje rząd 4. Inne wartości $x$ zwiększają rząd do 5. Na dwóch mniejszych planszach ta sama próba zachowania rzędu daje 5 zamiast 6 oraz 14 zamiast 18. Te kontrole wyjaśniają, dlaczego samo dopasowanie kolumn nie wystarcza do dowodu. Obliczenia dla trzech plansz powtarza [test wyznaczników](../../analysis/rzad_macierzy/test_plansz.py).

Żeby sprawdzić, czy graf rzeczywiście wymusza zachowanie rzędu, trzeba rozstrzygnąć, czy do dobrego kolorowania na 42 wierzchołkach można dodać kolejny wierzchołek. Stąd druga macierz, $D_H$, która opisuje możliwe rozszerzenia konkretnego grafu. Związek między tymi dwiema macierzami wyjaśnia część 1.

## Co udało się wykazać

**Wynik dla wszystkich grafów.** Dla każdego dwukolorowania $H$ na 42 wierzchołkach bez jednobarwnej piątki otrzymujemy następującą granicę dla zdefiniowanej poniżej macierzy rozszerzeń.

$$
\dim\ker D_H\le 29\,856\,604\,192,\qquad
\operatorname{rank}D_H\ge 4\,368\,189\,906\,912.
$$

**Test większych tabel.** Cztery konkretne dodatnio półokreślone macierze 10 × 10 mają identyczne pierwsze cztery wiersze i minimalny rząd 5 przy testowanych warunkach, choć w polu $(5,5)$ mają kolejno 43, 44, 45 i 46. Wartość 43 wymagałaby dodatkowego argumentu. Ponadto gdyby była prawdziwa, reprezentacja Grama musiałaby przestać działać przy rozszerzaniu tabeli.

Obliczenia korzystają z wcześniejszych wartości liczb Ramseya, bez założenia pełności katalogu grafów na 42 wierzchołkach. Nie stanowią dowodu dokładnej wartości $R(5,5)$. Są to wyprowadzenia i testy obliczeniowe, bez formalizacji w Lean i bez roszczenia pierwszeństwa w literaturze.

## 1. Który rząd trzeba ograniczyć?

Niech $M_k=(R(i,j))_{1\le i,j\le k}$. Dla $x=R(5,5)$ wyznacznik bloku 5 × 5 wynosi $4(x-43)$, zaś wyznacznik bloku 4 × 4 wynosi 4. Szukamy więc **górnego** ograniczenia $\operatorname{rank}M_5\le4$.

W ustalonym dobrym kolorowaniu $H$ na 42 wierzchołkach wybierzmy zbiór $S$ czerwonych sąsiadów nowego wierzchołka. Pozostali są niebieskimi sąsiadami. Niech $D_H$ będzie macierzą diagonalną o $2^{42}$ pozycjach. W polu $S$ wpisujemy liczbę czerwonych czwórek w $S$ plus liczbę niebieskich czwórek w jego dopełnieniu. Jest to dokładnie liczba jednobarwnych piątek zawierających nowy wierzchołek. Wymiar jądra to liczba legalnych rozszerzeń.

Dla tej macierzy potrzebujemy **dolnego** ograniczenia równego pełnemu rozmiarowi $2^{42}=4\,398\,046\,511\,104$. Każde dobre kolorowanie na 43 wierzchołkach daje po usunięciu jednego wierzchołka pewne $H$ z niezerowym jądrem. Odwrotna implikacja zachodzi przez dodanie wierzchołka. W połączeniu z istnieniem dobrego grafu na 42 wierzchołkach [1] daje to

$$
\operatorname{rank}M_5=4
\quad\Longleftrightarrow\quad
\forall H\quad \dim\ker D_H=0.
$$

## 2. Redukcja do podzbiorów bez jednobarwnej czwórki

Niech $\mathcal F$ oznacza rodzinę dopuszczalnych zbiorów $S$. Na $\mathcal F$ rozpatrujemy funkcje $x_i(S)=1$ dla $i\in S$ i 0 w przeciwnym przypadku. Przestrzeń wszystkich funkcji rzeczywistych na tej rodzinie ma wymiar $|\mathcal F|$. Jednomiany $x_U=\prod_{i\in U}x_i$ rozpinają tę przestrzeń, ponieważ wskaźnik dowolnego pojedynczego przypisania można rozwinąć jako iloczyn czynników $x_i$ lub $1-x_i$.

- Jeśli $U$ zawiera czerwoną czwórkę, $x_U$ jest zerem na całej $\mathcal F$.
- Jeśli $U$ zawiera niebieską czwórkę $B$, zachodzi $\prod_{i\in B}(1-x_i)=0$. Po rozwinięciu i pomnożeniu przez $x_{U\setminus B}$ wyrażamy $x_U$ przez jednomiany ściśle niższego stopnia.

Po powtarzaniu tej redukcji wystarczają jednomiany na zbiorach bez jednobarwnej czwórki. Jest to również konsekwencja nierówności Pajora dla rodzin zbiorów [2]. Niech $N_k(H)$ liczy takie podzbiory rozmiaru $k$. Ponieważ $R(4,4)=18$ [1], otrzymujemy

$$
\dim\ker D_H=|\mathcal F|\le \sum_{k=0}^{17}N_k(H)
\le \sum_{k=0}^{17}\binom{42}k=615\,630\,279\,062.
$$

Pierwszy etap nie wymaga znajomości żadnej listy grafów. W drugim ograniczamy liczbę możliwych jednomianów dla każdego stopnia osobno.

## 3. Rekurencyjne liczenie z użyciem małych pól tabeli

Kolorowanie typu $(a,b)$ unika czerwonej kliki rozmiaru $a$ i niebieskiej rozmiaru $b$. Przez $F_{a,b}(n,k)$ oznaczamy liczone przez program górne ograniczenie liczby podzbiorów typu $(a,b)$ o rozmiarze $k$ w dowolnym grafie typu $(a+1,b+1)$ na $n$ wierzchołkach.

Dla dowolnego wierzchołka o czerwonym stopniu $d$ czerwone sąsiedztwo jest typu $(a,b+1)$, a niebieskie typu $(a+1,b)$. Stąd

$$
\max(0,n-R(a+1,b))\le d\le\min(n-1,R(a,b+1)-1).
$$

W interesującym nas przypadku $a=b=4$ i $n=42$ oznacza to $17\le d\le24$. Jeśli wierzchołek należy do liczonego zbioru, część tego zbioru w czerwonym sąsiedztwie musi być typu $(a-1,b)$, niebieska typu $(a,b-1)$. Ignorowanie ograniczeń między częściami może tylko zawyżyć wynik. Zliczamy pary złożone ze zbioru i wyróżnionego w nim wierzchołka. Każdy zbiór występuje $k$ razy. Dla $k>0$ wolno zatem użyć granicy

$$
\left\lfloor\frac{n}{k}\max_d
\sum_{j=0}^{k-1} F_{a-1,b}(d,j)
F_{a,b-1}(n-1-d,k-1-j)\right\rfloor.
$$

Na każdym poziomie bierzemy minimum z dostępnych granic. Oprócz $\binom nk$ uwzględniamy dla $1\le j<k$ także

$$
\left\lfloor F_{a,b}(n,j)\frac{\binom{n-j}{k-j}}{\binom{k}{j}}\right\rfloor .
$$

Ten wzór wynika z wyboru $j$-elementowego podzbioru wewnątrz zbioru $k$-elementowego. Gdy $k\ge R(a,b)$, zwracamy 0. Jako bezpieczny sufit techniczny dla grafu typu $(5,5)$ kod stosuje 50 z nierówności $R(5,5)\le 2R(4,5)$. Badany rozmiar 42 jest mniejszy od tego sufitu. Wynik nie wymaga założenia $R(5,5)=43$.

### Bazy i ulepszenia

1. Dla $(a,b)=(2,3)$ oraz $(2,4)$ szukane zbiory są niebieskimi klikami. Program generuje od pustego grafu wszystkie klasy grafów odpowiednio typu $(3,4)$ do 8 i $(3,5)$ do 13 wierzchołków. Każde rozszerzenie jest testowane. Odrzucenie izomorficznej kopii wymaga znalezienia pełnej bijekcji zachowującej krawędzie. Każdy graf na następnym poziomie można otrzymać w ten sposób, bo usunięcie wierzchołka zachowuje zakazy. Maksima liczymy osobno dla każdego rozmiaru kliki.
2. Dla $(a,b)=(3,3)$ w grafie typu $(4,4)$ liczba niejednobarwnych trójek jest równa $\frac12\sum_v d_v(n-1-d_v)$, gdyż każdy taki trójkąt ma dwa wierzchołki z krawędziami obu kolorów. Daje to ograniczenie $\lfloor n\lfloor (n-1)^2/4\rfloor/2\rfloor$.
3. Niech $m$ oznacza liczbę jednobarwnych trójkątów w tym samym grafie. Zajmują one co najmniej $m(n-6)$ różnych czwórek. Rzeczywiście, przed usunięciem powtórzeń mamy $m(n-3)$ par trójkąt–czwórka. Jeśli $t_e$ liczy jednobarwne trójkąty z krawędzią $e$, to $t_e\le3$. W przeciwnym razie cztery wspólne wierzchołki dopełniające tę krawędź byłyby połączone wyłącznie przeciwnym kolorem, co daje zakazaną czwórkę. Liczba powtórzeń jest więc co najwyżej $\sum_e\binom{t_e}2\le\sum_e t_e=3m$. Od $\binom n4$ odejmujemy dolną granicę na liczbę zajętych czwórek.
4. Zbiór pięciu wierzchołków bez jednobarwnego trójkąta musi tworzyć czerwony cykl $C_5$ oraz jego niebieskie dopełnienie. Każdy czerwony stopień w tym zbiorze wynosi 2. Stosujemy twierdzenie Lidickiego, Mattesa i Pfendera o maksymalnej liczbie indukowanych cykli $C_5$ [3]. Dla $5\le n\le17$ części zrównoważonego rozdmuchania mają mniej niż pięć wierzchołków. Dlatego dla $n=5q+r$ maksimum wynosi $q^{5-r}(q+1)^r$.

### Wynik liczbowy

| Stopień $k$ | Górna granica $N_k(H)$ | Stopień $k$ | Górna granica $N_k(H)$ |
|---:|---:|---:|---:|
| 0 | 1 | 9 | 321 546 852 |
| 1 | 42 | 10 | 878 475 931 |
| 2 | 861 | 11 | 1 987 467 193 |
| 3 | 11 480 | 12 | 3 697 277 738 |
| 4 | 111 930 | 13 | 5 570 957 706 |
| 5 | 842 377 | 14 | 6 618 906 360 |
| 6 | 5 044 137 | 15 | 5 905 106 356 |
| 7 | 24 496 674 | 16 | 3 589 337 839 |
| 8 | 97 612 000 | 17 | 1 159 408 715 |

Suma wynosi **29 856 604 192**. Dwie implementacje obliczeń, rekurencyjna i przez sploty od dołu, zgadzają się dla wszystkich użytych profili. Obie korzystają z tych samych małych baz. Ograniczenie rzędu wynosi co najmniej 99,3211% całego wymiaru. Procent dotyczy liczby wykluczonych przypisań dla ustalonego grafu. Nie mierzy stopnia ukończenia dowodu. Do rozstrzygnięcia trzeba wykluczyć nawet pojedyncze legalne przypisanie.

## 4. Cztery tabele o tym samym minimalnym rzędzie

Niech $P$ ma następujące wiersze.

$$
P=\begin{pmatrix}
1&0&0&0\\1&1&0&0\\1&2&1&0\\1&3&2&2\\
1&4&5&1\\1&5&7&5\\1&6&10&7\\1&7&13&8\\1&8&19&11\\1&9&21&15
\end{pmatrix}.
$$

W każdym wariancie $T=PP^T+d\,uu^T$. Wektor $u$ ma pierwsze cztery współrzędne zerowe. Tablica zawiera pozostałe sześć.

| $T_{55}$ | $d$ | $(u_5,\ldots,u_{10})$ | Rząd 5 × 5 | Rząd 10 × 10 |
|---:|---:|---|---:|---:|
| 43 | 1 | (0, 2, 5, 0, 5, 8) | 4 | 5 |
| 44 | 1 | (1, 2, 5, 0, 5, 8) | 5 | 5 |
| 45 | 2 | (1, 1, 4, 0, 3, 5) | 5 | 5 |
| 46 | 3 | (1, 1, 3, 0, 3, 5) | 5 | 5 |

Każdy wariant jest całkowitoliczbowy i dodatnio półokreślony. Dla każdego bloku od 6 × 6 do 10 × 10 jego rząd jest równy 5. Sprawdzono wartości i przedziały z tabel Ia i Ib [1], symetrię, wzrost poza pierwszym wierszem i kolumną, ograniczenie sumą sąsiadów z poprawką parzystości oraz test przyrostu $T_{i,j}-T_{i,j-1}\ge 2i-3$ dla $i\ge2$, $j\ge3$.

Rząd 5 jest minimalny przy tych testach. Minor główny o indeksach $1,2,3,4,6$ ma wyznacznik $4T_{66}-300-(T_{46}-30)^2\ge8$, ponieważ $T_{66}\ge102$ i $36\le T_{46}\le40$. Cztery macierze są świadkami niewystarczalności tych warunków. Nie są czterema konstrukcjami grafów Ramseya.

## 5. Dlaczego model Grama ma granicę stosowalności

Przy $R(5,5)=43$ pierwszych pięć wierszy i kolumn ma wektor zerowy $w=(-4,11,-8,-1,2)^T$. W dodatnio półokreślonej macierzy $M$ z $w^TMw=0$ wynika $Mw=0$ po dopełnieniu wektora zerami. Gdyby całą tabelę można było reprezentować jako macierz Grama, musiałoby więc zachodzić dla każdego $t$

$$
2R(5,t)=4-11t+8R(3,t)+R(4,t).
$$

Monotoniczność $R(5,t)\ge R(4,t)$ wymuszałaby $R(4,t)\le 4-11t+8R(3,t)=O(t^2)$, bo klasyczna rekurencja daje $R(3,t)\le\binom{t+1}{2}$. Jest to sprzeczne z twierdzeniem Mattheusa i Verstraëtego [4], według którego $R(4,t)=\Omega(t^3/\log^4 t)$.

Jeszcze dokładniej, po dołączeniu indeksu $t>5$ do pierwszych pięciu wyznacznik otrzymanego bloku 6 × 6 przy $R(5,5)=43$ wynosi

$$
-\big(2R(5,t)-R(4,t)-8R(3,t)+11t-4\big)^2.
$$

Wynika to z dopełnienia Schura względem pierwszych czterech indeksów. Dla wszystkich dostatecznie dużych $t$ wyznacznik jest ściśle ujemny. Argument nie wskazuje pierwszego takiego $t$. To ograniczenie modelu globalnego, a nie obalenie 43.

## 6. Co jeszcze można wykorzystać w macierzy

Redukcja z części 2 uwzględnia każdą czwórkę oddzielnie. Można wprowadzić dalsze ścisłe równania. Jeżeli czerwona czwórka $\{v\}\cup A$ i niebieska $\{v\}\cup B$ mają wspólny wierzchołek, na wszystkich legalnych rozszerzeniach zachodzi

$$
\prod_{i\in A} x_i\,\prod_{j\in B}(1-x_j)=0.
$$

Inaczej czerwone przypisanie do całego $A$ wymuszałoby $x_v=0$, a niebieskie do całego $B$ wymuszałoby $x_v=1$. Zatem także jednomiany zawierające $A\cup B$ można zastąpić jednomianami niższego stopnia. Tej dodatkowej redukcji nie wliczano do podanej granicy. Nawet przy takich redukcjach pozostaje jednomian stały. Aby dowieść braku rozszerzenia, potrzebna jest sprzeczność wymuszająca również zniknięcie funkcji stałej 1 na zbiorze rozwiązań.

## 7. Pliki i weryfikacja

Do uruchomienia wystarczy Python 3.10+ z biblioteką standardową. W głównym katalogu repozytorium wykonaj

~~~sh
python3 analysis/rzad_macierzy/test_plansz.py
python3 analysis/rzad_macierzy/rzad.py
python3 analysis/rzad_macierzy/modele.py
~~~

- [rzad.py](../../analysis/rzad_macierzy/rzad.py) sprawdza zgodność rekurencji i obliczeń od dołu. Korzysta z [buildmax.py](../../analysis/rzad_macierzy/buildmax.py) oraz [male.py](../../analysis/rzad_macierzy/male.py) do odtworzenia małych baz. [Wynik i ograniczenia według stopnia](wynik.txt).
- [modele.py](../../analysis/rzad_macierzy/modele.py) buduje cztery tabele i oblicza ich rzędy na ułamkach zwykłych. [Pełne macierze i rzędy bloków](modele.txt).

## Źródła

1. S. P. Radziszowski, [Small Ramsey Numbers](https://www.cs.rit.edu/~spr/ElJC/sur.pdf), DS1.18, 2026, tabele Ia i Ib. Wykorzystano oszacowania z tej konkretnej wersji, w tym raportowane w tabeli Ib.
2. [Notatki CPSC 516, twierdzenie Pajora](https://www.cs.ubc.ca/~will/516/notes/lec20.pdf). W części 2 podano własne wyprowadzenie potrzebnej nierówności.
3. B. Lidický, C. Mattes, F. Pfender, [C₅ is almost a fractalizer](https://arxiv.org/abs/2102.06773).
4. S. Mattheus, J. Verstraëte, [The asymptotics of r(4,t)](https://annals.math.princeton.edu/2024/199-2/p08), Annals of Mathematics 199 (2024).

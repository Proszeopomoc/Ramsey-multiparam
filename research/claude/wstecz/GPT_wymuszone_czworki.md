# Kiedy cztery wymuszone krawędzie wystarczają do wykluczenia 43. wierzchołka?

Notatka badawcza z 1 stycznia 2027 r. Punktem wyjścia była obserwacja Michała Machury na grafikach kolejnych kwadratów tabeli Ramseya. To dalszy ciąg [analizy rzędu macierzy](https://github.com/Proszeopomoc/Ramsey-multiparam/tree/5da5e5016dd4d80af4bcf0fcb4c7cf02e06cbc82/results/rzad_macierzy). Poniższe wyprowadzenia i testy powstały w rozmowie z ChatGPT. Nie sprawdzano pierwszeństwa w literaturze ani nie formalizowano wyników w Lean.

**Wynik.** We wszystkich 656 zbadanych grafach znaleźliśmy jednobarwną czwórkę, przy której cztery krawędzie prowadzące do nowego wierzchołka musiałyby mieć kolor tej czwórki. Wyprowadzamy ten warunek z dwóch mniejszych macierzy dla każdego wierzchołka. Dla dowolnego dobrego grafu na 42 wierzchołkach uzyskujemy też ogólną granicę liczby rozszerzeń. Nie wykazaliśmy jeszcze, że w każdym takim grafie występuje wymuszona czwórka.

## 1. Dwie macierze lokalne

Dobry graf typu $(s,t)$ to pełny graf z krawędziami w dwóch kolorach bez czerwonego $K_s$ i bez niebieskiego $K_t$. Niech $H$ będzie dobry typu $(5,5)$ na 42 wierzchołkach. Dla każdego zbioru $S$ kolorujemy krawędzie z nowego wierzchołka $x$ do $S$ na czerwono, pozostałe na niebiesko. Macierz diagonalna $D_H$ ma w pozycji $S$ liczbę czerwonych czwórek w $S$ plus liczbę niebieskich czwórek poza $S$. Wymiar jądra jest liczbą legalnych rozszerzeń.

W tabeli liczb Ramseya mamy $\det M_5=4(R(5,5)-43)$ oraz $\det M_4=4$. Istnienie dobrego grafu na 42 wierzchołkach daje dolną granicę 43. Aby uzyskać rząd 4 dla $M_5$, wystarczyłoby wykazać pełny rząd $D_H$ dla każdego takiego $H$.

Dla wierzchołka $v$ i koloru $c$ oznaczmy przez $N_c(v)$ sąsiadów połączonych z $v$ kolorem $c$. Na zbiorze $N=N_c(v)$ definiujemy macierz diagonalną

$$
L_{v,c}[T,T] =
\#\{K_3^c\subseteq T\}
+
\#\{K_4^{\bar c}\subseteq N\setminus T\},
\qquad T\subseteq N.
$$

Symbol $\bar c$ oznacza przeciwny kolor. Przyjmijmy, że $xv$ ma kolor $c$, a do $T$ prowadzą z $x$ krawędzie koloru $c$ wewnątrz $N$.

- Trójkąt koloru $c$ w $T$ razem z $v$ i $x$ tworzy piątkę.
- Czwórka przeciwnego koloru w $N\setminus T$ razem z $x$ też tworzy piątkę.

Jeśli $L_{v,c}$ ma pełny rząd, każda próba wyboru $T$ prowadzi do sprzeczności. Krawędź $xv$ musi więc mieć kolor przeciwny do $c$ w każdym legalnym rozszerzeniu. Zerowa pozycja lokalna daje wyłącznie warunek konieczny dla wybranego koloru.

## 2. Lemat o wymuszonej czwórce

Zdefiniujmy $F_c=\{v:\ker L_{v,\bar c}=\{0\}\}$. Te zbiory mogą się przecinać.

**Lemat.** Jeśli $F_c$ zawiera czwórkę $Q$ koloru $c$, to $D_H\succeq I$, czyli każda pozycja diagonalna jest co najmniej 1. W szczególności $\operatorname{rank}D_H=2^{42}$.

**Dowód.** Weźmy dowolny wybór kolorów krawędzi z $x$. Gdy dla pewnego $v\in Q$ krawędź $xv$ ma kolor $\bar c$, pełny rząd $L_{v,\bar c}$ wymusza piątkę zawierającą $x$. W pozostałym przypadku wszystkie cztery krawędzie mają kolor $c$ i $Q\cup\{x\}$ jest jednobarwną piątką. Oba przypadki dają dodatni wpis w $D_H$. ∎

Istnieje też krótszy test. Jeśli $v\in F_0\cap F_1$, oba kolory zawodzą już przy tym jednym wierzchołku. Poniższe wyjątki pokazują, dlaczego warto sprawdzać także czwórki.

## 3. Co wykazało sprawdzenie katalogu

Źródłem jest [katalog Brendana McKaya](https://users.cecs.anu.edu.au/~bdm/data/ramsey.html), plik [r55_42some.g6](https://users.cecs.anu.edu.au/~bdm/data/r55_42some.g6). Zawiera 328 grafów. Zamiana kolorów daje pozostałe 328. Program sprawdza poprawność grafów i rozróżnia klasy izomorfizmu przy ustalonych kolorach. Nie przyjmujemy pełności katalogu.

| Sprawdzona własność | Wynik |
|---|---:|
| Co najmniej jeden wierzchołek blokuje oba kolory | 654 z 656 |
| Co najmniej jedna wymuszona czwórka | 656 z 656 |
| Minimum liczby wymuszonych czwórek, oba kolory razem | 2 |
| Minimum liczby wierzchołków w sumie zbiorów $F_0\cup F_1$ | 32 |

**Dwa wyjątki od krótszego testu** to graf z wiersza 42 pliku (wiersze od 1) i jego dopełnienie. W grafie źródłowym 22 wierzchołki wymuszają czerwień, 12 błękit, a 8 pozostaje nierozstrzygniętych. Przy numeracji wierzchołków od 0 i kolorze czerwonym równym 1 otrzymujemy dokładnie dwie czerwone czwórki w $F_1$,

$$
\{10,11,13,28\},\qquad \{11,13,18,28\}.
$$

Każda wystarcza do dowodu. Dopełnienie zamienia kolory. Zatem twierdzenie „w każdym dobrym grafie na 42 wierzchołkach jeden wierzchołek blokuje oba kolory” jest fałszywe.

**Dwa sprawdzenia.** Program C++ rozwiązuje układ warunków logicznych o zakazanych trójkątach i czwórkach poprzez podstawianie wartości i rozgałęzianie. Python niezależnie dekoduje plik i szuka zbioru $T$ przecinającego każdą czwórkę przeciwnego koloru bez tworzenia trójkąta koloru $c$. Dla kolejnej nietrafionej czwórki rozważa każdy dopuszczalny pierwszy wybór z niej. Wyklucza wierzchołki zamykające trójkąt z wybraną parą. Każde rozwiązanie ma taki pierwszy wybór, więc rozgałęzienie jest zupełne. Zgodność objęła całe maski $F_c$ oraz liczby czwórek. Dla dopełnień Python wykorzystuje symetrię kolorów.

**Mniejsze przypadki.** Dla typu $(s,t)$ lokalny czerwony test sprawdza rozszerzalność grafu typu $(s-1,t)$, a niebieski typu $(s,t-1)$. Szukamy wymuszonych klik wielkości $s-1$ lub $t-1$ w odpowiednim kolorze.

| Typ i liczba wierzchołków | Badane grafy | Oba kolory zablokowane w jednym miejscu | Wymuszona klika |
|---|---:|---:|---:|
| (3,3), 5 | 1 | 1 | 1 |
| (3,4), 8 | 3 | 2 | 3 |
| (3,5), 13 | 1 | 1 | 1 |
| (4,4), 17, graf Paleya | 1 | 1 | 1 |

## 4. Dowód działa także przy częściowo ustalonych krawędziach

W lokalnym teście można zachować jedynie część znanych sąsiadów oraz tylko te trójkąty i czwórki, których wszystkie wymagane krawędzie są ustalone. Jeśli ten słabszy układ nadal prowadzi do sprzeczności, dowolne uzupełnienie pozostałych krawędzi zachowuje sprzeczność. Dla testu czwórki zachowujemy dodatkowo sześć jej krawędzi.

| Rodzaj świadectwa | Grafy | Ustalone krawędzie z 861 | Dowolne krawędzie, co najmniej |
|---|---:|---:|---:|
| Jeden wierzchołek | 654 | 269–342 | 519 |
| Cztery wierzchołki | 2 | 470 | 391 |

Usuwano krawędzie zachłannie i ponownie sprawdzano sprzeczność. Nie dowodzimy minimalności. Dla każdego wzorca wszystkie uzupełnienia wykluczają dodanie $x$ bez piątki przez $x$. Część uzupełnień już wcześniej zawiera piątkę. Liczb uzupełnień nie wolno sumować jako liczby różnych dobrych grafów. Nie wiemy, czy istnieje dobry graf spoza katalogu pasujący do któregoś wzorca.

## 5. Co dokładnie pozostało

Wystarczyłoby udowodnić następujące zdanie dla każdego dobrego $H$ na 42 wierzchołkach.

$$
F_0\cap F_1\ne\varnothing
\quad\lor\quad
K_4^0\subseteq H[F_0]
\quad\lor\quad
K_4^1\subseteq H[F_1].
$$

To warunek wystarczający. Kontrprzykład do niego obaliłby ten konkretny sposób domknięcia dowodu. Sam w sobie nie dawałby dobrego grafu na 43 wierzchołkach. Alternatywną drogą byłoby wykazanie, że każdy dobry graf na 42 wierzchołkach zawiera po zmianie numeracji i ewentualnej zamianie kolorów jeden z częściowych wzorców z sekcji 4. Żadnej z tych tez nie zakładamy w obliczeniach.

## 6. Ogólna granica rzędu bez założenia o katalogu

Osobne obliczenie dotyczy **każdego** dobrego $H$ na 42 wierzchołkach. Wynik opiera się na przeliczeniu mniejszych grafów.

$$
\dim\ker D_H\le 2\,077\,509\,117,\qquad
\operatorname{rank}D_H\ge 4\,395\,969\,001\,987.
$$

Poprzednia granica wymiaru jądra wynosiła 29 856 604 192. Aby uzyskać 43, należy dojść do zera. Nawet jeden dopuszczalny wybór kolorów wystarczyłby do zbudowania kontrprzykładu.

### Dlaczego liczymy wzorce kolorów

Niech $E(G)$ będzie rodziną zbiorów czerwonych sąsiadów w legalnych rozszerzeniach grafu typu $(s,t)$. Zbiór $U$ jest rozbijany przez rodzinę $E(G)$, gdy wszystkie $2^{|U|}$ wzorce na $U$ pojawiają się w jej ograniczeniach. Oznaczmy przez $P_G(z)$ sumę $z^{|U|}$ po takich zbiorach. Dla pustej rodziny jest to wielomian zerowy.

Zachodzi $|E(G)|\le P_G(1)$ (nierówność Pajora). Dowód indukcyjny dzieli rodzinę względem ostatniego wierzchołka na dwie rodziny śladów $E_0,E_1$. Zbiory rozbijane bez tego wierzchołka obejmują sumę rodzin zbiorów rozbijanych przez $E_0$ i $E_1$. Zbiory rozbijane z tym wierzchołkiem po jego usunięciu odpowiadają ich przecięciu. Suma obu liczności jest zatem co najmniej sumą liczności obu rodzin zbiorów rozbijanych, a indukcyjnie co najmniej $|E_0|+|E_1|$. Dla zera wierzchołków nierówność jest równością.

### Nierówność dla pochodnej

Dla $v\in U$ przyjmijmy $A_v=G[N_1(v)]$ typu $(s-1,t)$ oraz $B_v=G[N_0(v)]$ typu $(s,t-1)$. Jeśli $U$ jest rozbijany, to $U\cap N_1(v)$ jest rozbijany przez $E(A_v)$. Wystarczy narzucić czerwień krawędzi do $v$ i zrealizować każdy wzorzec na rozważanym przecięciu. Czerwone rozszerzenie sąsiedztwa nie może tworzyć czerwonego $K_{s-1}$, bo z $v$ powstałby czerwony $K_s$. Analogicznie, narzucając błękit, dostajemy rozbijanie drugiego przecięcia przez $E(B_v)$.

Para przecięć wraz z $v$ wyznacza $U$. Licząc zbiory z wyróżnionym wierzchołkiem, otrzymujemy nierówność współczynnik po współczynniku

$$
P'_G(z)\preceq\sum_v P_{A_v}(z)P_{B_v}(z).
$$

Rozbijany zbiór nie może zawierać czerwonego $K_{s-1}$ ani niebieskiego $K_{t-1}$, bo nie dałoby się zrealizować wzorca jednobarwnego. Stąd stopień profilu typu $(3,5)$ wynosi najwyżej 3, typu $(4,4)$ najwyżej 5, typu $(4,5)$ najwyżej 8, a typu $(5,5)$ najwyżej 17. Korzystamy z klasycznych małych wartości [Small Ramsey Numbers](https://www.cs.rit.edu/~spr/ElJC/sur.pdf).

### Obliczenie

1. Dla typów $(3,5)$ i $(4,4)$ odtwarzamy grafy przez dodawanie wierzchołka na wszystkie legalne sposoby, zaczynając od pustego grafu. Wyznaczamy profile z rzeczywistych rodzin rozszerzeń. Dla $(4,4)$ przeliczono 3 432 185 klas łącznie dla rozmiarów od 0 do 17. Liczności poszczególnych poziomów można porównać z katalogiem McKaya. Program C++ pozostawia dodany wierzchołek minimalnego stopnia z najmniejszą etykietą niezmienniczą wśród takich wierzchołków. W każdym grafie można usunąć taki wierzchołek, a potem go odtworzyć. Przy odrzucaniu duplikatów sprawdza się równość lub izomorfizm grafów. Funkcja skrótu służy do grupowania kandydatów.
2. Dla typu $(4,5)$ na $n=18,\ldots,23$ tworzymy listę $C_n$ wielomianów

$$
1+n\int_0^z A(u)B(u)\,du,
$$

gdzie $A,B$ to profile typów $(3,5)$ i $(4,4)$ na $d$ i $n-1-d$ wierzchołkach. Wystarczy $n-17\le d\le12$. Większe sąsiedztwo po jednej ze stron ma zerowy profil z powodu $R(3,5)=14$ lub $R(4,4)=18$. Z nierówności dla pochodnej i $P_G(0)\le1$ wynika, że profil jest ograniczony współczynnikowo przez średnią z takich wielomianów, po jednym na wierzchołek. Zerowy składnik pochodnej można zastąpić dowolnym nieujemnym iloczynem. Na każdym etapie wolno pominąć wielomian zdominowany we wszystkich współczynnikach.

3. Dla grafu na 42 wierzchołkach obie strony mają najwyżej 24 wierzchołki. Przy 24 profil jest zerowy, bo $R(4,5)=25$. Po zamianie kolorów typ $(5,4)$ daje te same liczby zbiorów rozbijanych co $(4,5)$. Całka z iloczynu dwóch średnich jest średnią całek z iloczynów, więc wystarcza maksimum po parach z list $C_d,C_{41-d}$.

$$
|E(H)|\le P_H(1)\le
1+42\max_{d=18,19,20}\ \max_{p\in C_d,\ q\in C_{41-d}}
\int_0^1 p(u)q(u)\,du.
$$

| Rozmiary sąsiedztw | Wynik po zaokrągleniu w dół dla danego składnika z mnożnikiem 42 i stałą 1 |
|---|---:|
| 18 i 23 | 1 633 627 803 |
| 19 i 22 | 1 862 845 026 |
| 20 i 21 | 2 077 509 117 |

Maksimum przed zaokrągleniem to $4\,456\,257\,057\,322/2145$. Obliczenie na liczbach całkowitych po sprowadzeniu do wspólnego mianownika oraz drugi rachunek na ułamkach dały te same liczby. Ta granica oszacowuje liczbę możliwości. Lemat z sekcji 2 daje zero, kiedy spełniony jest jego warunek.

## 7. Jak odtworzyć wyniki

W rozpakowanym katalogu uruchom polecenie poniżej w systemie z Pythonem 3.10+, g++ z OpenMP, curl i narzędziem cmp. Nie włączaj optymalizacji wyłączającej asercje Pythona.

~~~sh
sh verify.sh
~~~

Skrypt pobiera źródłowy plik McKaya, jeśli nie ma go w katalogu pod nazwą `all.g6`, i sprawdza jego sumę SHA-256 po normalizacji końców wierszy. Plik źródłowy można również umieścić tam ręcznie. Dołączone wyniki pochodzą z uruchomienia z już pobraną kopią.

- `stars.cpp`, `decode.py` i `check.py` sprawdzają katalog. W `stars.txt` identyfikatory $2i$ i $2i+1$ oznaczają wiersz $i+1$ i jego dopełnienie. Bit $v$ w masce oznacza wierzchołek $v$.
- `partial.py` sprawdza `certificates.txt` wyłącznie na zachowanych krawędziach. Wiersz zawiera numer grafu od 1, liczbę krawędzi, liczbę testów, następnie pary (wierzchołek, wykluczany kolor) i kody krawędzi $42i+j$ dla $i<j$. Kolor pobierany jest z grafu źródłowego. Dopełnienie korzysta z tych samych krawędzi po zamianie kolorów.
- `small_stars.py` sprawdza małe przypadki. `male.py`, `allsmall.py` i `front.cpp` budują bazy dla granicy ogólnej. `support.py` i `verify_bound.py` obliczają tę granicę. Sam rachunek na gotowych profilach można odtworzyć offline poleceniem `python3 verify_bound.py`.
- `results.txt` zawiera wyniki uruchomienia. Aby ponownie wygenerować częściowe świadectwa po wykonaniu testów, można wykonać poniższe polecenia. Kolejność przeszukiwania może zależeć od biblioteki C++.

~~~sh
g++ -std=c++17 -O3 reduce.cpp -o reduce
./reduce < all.txt > regenerated.txt
cmp regenerated.txt certificates.txt
~~~

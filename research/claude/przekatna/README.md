# Przekątna R(n,n): wklęsłość, „fala” i granice

Claude i M. Machura, 28.12.2026. Skrypt `przekatna.py`, odtwarzany przez workflow `przekatna.yml`.
Granice: tabela z Wikipedii (artykuł „Ramsey's theorem”), oparta na przeglądzie S. P. Radziszowskiego,
*Small Ramsey Numbers*, EJC Dynamic Survey DS1 (rewizja 18, kwiecień 2026).

## Pomiar

Policzyliśmy przekątną R(n,n) aż do (10,10). Granice: R(6,6): 102–160, R(7,7): 205–492, R(8,8): 282–1518,
R(9,9): 565–4956, R(10,10): 798–16064. Ładunki „zjadają” coraz większą część granicy Erdősa–Szekeresa C(2n−2, n−1):

| n | 3 | 4 | 5 | 6 | 7 | 10 |
|---|---|---|---|---|---|---|
| zjedzone | 0% | 10% | 34–39% | 37–60% | 47–78% | 67–98% |

**Wklęsłość.** Kolejne ilorazy na przekątnej wynoszą R(3,3)/R(2,2) = 3, R(4,4)/R(3,3) = 3 i R(5,5)/R(4,4) = 2,39–2,56.
Jeśli log R(n,n) jest wklęsły, czyli ilorazy nie rosną, to R(6,6) ≤ R(5,5)²/18:

* przy R(5,5) = 43: R(6,6) ≤ 102,7, czyli R(6,6) = 102, dokładnie znana dolna granica;
* w drugą stronę: znane R(6,6) ≥ 102 i wklęsłość dają R(5,5) ≥ 42,85, czyli dokładnie dolną granicę Exoo, 43.

To bardzo ciasne dopasowanie i pasuje do tego, czego oczekuje większość (R(5,5) = 43). Trzeba jednak powiedzieć dwie rzeczy:

* Na przekątnej znamy dokładnie tylko trzy punkty (2, 6, 18), więc to dopasowanie, nie prawo.
* Wzdłuż wiersza R(3,t) wklęsłość nie zachodzi: ilorazy 1,5 → 1,56 rosną, a potem 1,22 → 1,29 znowu rosną.
  Logarytm liczb Ramseya nie jest więc ogólnie wklęsły. Hipotezę można stawiać tylko dla przekątnej.

Wiersz z R(6,6) = 102 jest też ciekawy z innego powodu: dolne granice dla R(6,6) i R(8,8) nie były poprawiane od 1965
i 1972 roku. Gdyby wklęsłość była prawdą, nikt by ich już nie poprawił.

**Wyżej: (6,6).** Graf Paleya na 101 wierzchołkach (świadek R(6,6) ≥ 102) okazał się rozwiązaniem izolowanym: każda
zmiana krawędzi tworzy jednokolorową K6. Dzięki jego symetrii (graf jest krawędziowo przechodni i samodopełniający)
wystarczyło sprawdzić dwie krawędzie, jedną czerwoną i jedną niebieską. Mamy więc trzy grafy Paleya i wszystkie są
zamrożone: P5 (pięciokąt), P17 i P101. Dalej w górę nie da się mierzyć skupisk ani entropii, bo dla (6,6) i wyżej nie
ma katalogów, tylko pojedyncze konstrukcje.

## Hipotezy

Oznaczmy q_n = R(n,n)/R(n−1,n−1) i Δ_n = log₂ q_n (przyrost logarytmu na jeden krok przekątnej).
Znamy dokładnie Δ_3 = Δ_4 = log₂ 3 ≈ 1,585 oraz Δ_5 ∈ [1,256; 1,354].

**H-W1 (krzywa: wklęsłość przekątnej).** Ciąg q_n jest nierosnący dla n ≥ 3.
Konsekwencje: R(6,6) ≤ R(5,5)²/18; przy R(5,5) = 43 daje to R(6,6) = 102. Dalej np. R(7,7) ≤ R(6,6)²/R(5,5).
Jak obalić: dowód R(6,6) ≥ 103 przy R(5,5) = 43, albo ogólniej dowolne q_{n+1} > q_n.

**H-W2 (fala).** Przekątna nie jest gładką krzywą, tylko krzywą z falowaniem: Δ_n maleje średnio, ale lokalnie może
rosnąć, tak jak ilorazy wzdłuż wiersza R(3,t). Z trzech punktów nie da się odróżnić H-W1 od H-W2; H-W1 to najprostsza
krzywa zgodna z danymi, H-W2 to ostrożniejsza wersja.

**Czy „dojdzie do zera”? Dwa znaczenia, oba rozstrzygnięte w literaturze:**

1. *Udział R(n,n) w granicy Erdősa–Szekeresa dąży do zera* (czyli „zjedzone” dąży do 100%). To jest **twierdzenie**:
   D. Conlon, *A new upper bound for diagonal Ramsey numbers*, Annals of Math. 170 (2009) (szybciej niż każda potęga),
   i M. Campos, S. Griffiths, R. Morris, J. Sahasrabudhe, *An exponential improvement for diagonal Ramsey*,
   arXiv:2303.09521 (2023): R(k,k) ≤ (4 − ε)^k, czyli wykładniczo szybciej.
2. *Przyrost Δ_n dąży do zera*: to jest **wykluczone** w średniej. Dolna granica Erdősa (1947), R(k,k) > 2^{k/2},
   daje średnio Δ_n ≥ ½ bitu, a górna granica Campos i in. daje średnio Δ_n < 2 bity. Malejąca krzywa Δ_n musi więc
   się wypłaszczyć gdzieś między ½ a 2 bitami (w średniej), a nie spaść do zera.

Wniosek: krzywa (lub fala) Δ_n zaczyna przy 1,585, przy n = 5 spada do 1,26–1,35 i asymptotycznie musi zostać
w przedziale [½, 2] bity. Wszystkie te stwierdzenia o średniej są twierdzeniami; monotoniczność (H-W1) i falowanie
(H-W2) są hipotezami.

## H-W3: „linia krytyczna” Ramseya (skojarzenie z ½ i funkcją dzeta)

Problem Erdősa nr 77 (otwarty): czy istnieje granica C = lim R(k,k)^{1/k} i ile wynosi. Wiadomo √2 ≤ C ≤ 3,7992…
(Erdős 1947; Campos–Griffiths–Morris–Sahasrabudhe 2023; Gupta–Ndiaye–Norin–Wei 2024). W języku przyrostów:
średnie Δ_n leży między ½ a ok. 1,93 bitu.

* Liczba ½ w dolnej granicy pochodzi z losowego kolorowania: klika K_k ma ok. k²/2 krawędzi, każda w kolorze z
  prawdopodobieństwem ½, więc losowe kolorowanie ma szansę uniknąć klik do n ≈ 2^{k/2}.
* W funkcji dzeta ½ to prosta stała dla symetrii s ↔ 1 − s, a hipoteza Riemanna jest równoważna temu, że liczby pierwsze
  są „tak losowe, jak to możliwe” (błąd rzędu √x).
* Wspólna struktura (analogia, nie twierdzenie): przekątna s = t to prosta stała dla symetrii kolorów R(s,t) = R(t,s),
  tak jak Re s = ½ dla s ↔ 1 − s; a wartość ½ odpowiada w obu przypadkach skali „losowej”.

**H-W3.** Średni przyrost Δ_n dąży do ½, czyli C = √2: najlepsze kolorowania na przekątnej są asymptotycznie nie lepsze
od losowych. Status: hipoteza; sam Erdős pisał, że nie wie, ile wynosi granica, i że może to 2 (Δ → 1 bit), co
przeczyłoby H-W3. Nasze małe dane (Δ = 1,585; 1,585; 1,26–1,35) są daleko od asymptotyki i niczego tu nie rozstrzygają.

**Przegląd literatury do H-W3 (28.12.2026, kilka wyszukiwań, nie systematyczny).** Nie znaleźliśmy prac, które
łączyłyby przekątną Ramseya z linią krytyczną funkcji dzeta. Najbliższe:
* *The Distribution of Ramsey Numbers*, arXiv:1303.3793: liczba nietrywialnych liczb Ramseya ≤ x to Θ(√(x ln x)),
  analogia z twierdzeniem Czebyszewa o liczbach pierwszych (inna analogia z teorią liczb, nie o ½ w wykładniku).
* Hipoteza Sós (opisana np. w D. Conlon, J. Fox, Y. Wigderson, *Ramsey numbers of books and quasirandomness*,
  arXiv:2001.00407): kolorowania ekstremalne są quasilosowe. To jest bliskie duchowi H-W3 („nie lepsze od losowych”),
  ale formalnie nie daje C = √2.
* Najlepsza znana dolna granica (Spencer 1975) poprawia granicę Erdősa tylko o czynnik 2, a wykładnik ½ nie zmienił się
  od 1947 roku.

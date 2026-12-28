# Zerowy ładunek wymusza zamarznięcie: wyjaśnienie na trzech poziomach

Dodatek do preprintu (`zero_charge_freezing_pl.pdf`). Claude, 28.12.2026, dla M. Machury.
Ta sama treść, opowiedziana trzy razy: dla ucznia liceum, dla studenta matematyki lub fizyki i dla specjalisty.
Na końcu przykłady z życia, w których **ten sam mechanizm** działa dokładnie, oraz miejsca, gdzie analogia się kończy.

---

## 1. Dla ucznia liceum

**Zagadka o przyjęciu.** Na przyjęciu każde dwie osoby albo się znają, albo nie. Chcemy uniknąć „trójki”: trzech osób,
które znają się wszystkie nawzajem, albo trzech, z których żadna nie zna pozostałych. Przy 6 gościach to niemożliwe:
zawsze jakaś trójka się znajdzie. Przy 5 gościach się da, ale tylko w jeden sposób: posadź ich przy okrągłym stole,
każdy zna tylko dwóch sąsiadów. Liczba 6 to liczba Ramseya R(3,3).

**Co odkryliśmy.** Zobacz, co się stanie, gdy w tym ułożeniu przy 5 osobach zmienisz **jedną** znajomość: dwie osoby
się poznają albo dwie znajome „zapomną się”. Zawsze od razu powstaje zakazana trójka. Układ jest „zamarznięty”:
nie da się go ruszyć ani o krok.

**Dlaczego.** Każdy gość musi mieć **dokładnie** 2 znajomych i 2 nieznajomych. Gdyby miał 3 znajomych, to albo
któreś dwie z tych trzech osób się znają (i mamy trójkę znajomych), albo żadne dwie się nie znają (i mamy trójkę
nieznajomych). Liczby są więc wymuszone co do jednego. A zmiana jednej znajomości zmienia liczbę znajomych dwóch osób
o 1, więc psuje to, co było wymuszone.

**Ładunek** to „zapas” w tej zagadce: o ile prosty przepis na liczbę Ramseya przesadza. Dla 5 gości zapas wynosi 0
i dlatego wszystko zamarza. Udowodniliśmy, że tak jest zawsze, gdy zapas wynosi 0, i sprawdził to komputerowy
weryfikator dowodów (Lean).

**Gdzie to widać w życiu:** rozwiązane sudoku. W każdym wierszu każda cyfra jest dokładnie raz. Zmień jedną kratkę,
a w wierszu jakaś cyfra będzie dwa razy. Rozwiązane sudoku też jest „zamarznięte”, z tego samego powodu: liczby są
wymuszone dokładnie, a jedna zmiana je psuje.

---

## 2. Dla studenta matematyki lub fizyki

**Obiekty.** Kolorujemy krawędzie grafu pełnego K_n na czerwono i niebiesko. Kolorowanie jest (s,t)-dobre, gdy nie ma
czerwonej K_s ani niebieskiej K_t. R(s,t) to najmniejsze n, przy którym dobrych kolorowań nie ma.

**Ładunek:** c(s,t) = R(s−1,t) + R(s,t−1) − R(s,t) ≥ 0. To błąd klasycznej górnej granicy Erdősa–Szekeresa.

**Kluczowa obserwacja: ładunek to szerokość okna stopni.** W dobrym kolorowaniu czerwone sąsiedztwo wierzchołka
nie ma czerwonej K_{s−1} ani niebieskiej K_t, więc ma mniej niż a = R(s−1,t) wierzchołków; niebieskie ma mniej niż
b = R(s,t−1). Na n = R(s,t) − 1 wierzchołkach suma obu stopni to n − 1 = a + b − c − 2, więc czerwony stopień leży
w przedziale [a − 1 − c, a − 1]. **Okno ma c + 1 dopuszczalnych wartości.** Przy c = 0 jest jedna wartość: każdy
wierzchołek ma czerwony stopień dokładnie a − 1.

**Twierdzenie.** Jeśli c(s,t) = 0, każde dobre kolorowanie K_{R−1} jest *izolowane*: zmiana koloru dowolnej jednej
krawędzi psuje je. Dowód: zmiana krawędzi uv zmienia czerwony stopień u o ±1, a stopień był wymuszony.

**Mocniej (Wniosek 8 w preprincie, jeszcze nie w Lean):** dwa różne dobre kolorowania przy c = 0
różnią się na co najmniej **4** krawędziach. Zbiór różnic musi w każdym wierzchołku mieć tyle samo krawędzi
„czerwona → niebieska” co „niebieska → czerwona”, więc rozkłada się na cykle naprzemienne. Cykl naprzemienny ma
parzystą długość, a w grafie prostym co najmniej 4.

**Język fizyki.** Krawędzie to spiny (czerwony = +1, niebieski = −1), energia to liczba jednokolorowych zakazanych
klik, a dobre kolorowania to stany podstawowe o energii 0. Czerwony stopień wierzchołka to lokalna „magnetyzacja”.
Przy c = 0 stan podstawowy żyje w sektorze o ustalonej magnetyzacji w każdym węźle. Dynamika zmieniająca jeden spin
(Glauber, Metropolis przy T = 0) nie może się poruszyć, a najmniejszy dozwolony ruch to pętla 4 spinów.
To jest dokładnie sytuacja z **lodu spinowego** i reguł lodu (patrz przykłady). Funkcja podziału
Z_n(q) = Σ q^{E}, q = e^{−β}, spełnia Z_n(0) = liczba dobrych kolorowań, więc R(s,t) to pierwsze n, przy którym
zero Z_n trafia w punkt zerowej temperatury q = 0.

**Pomiary.** Na pełnych katalogach daleko od R wszystkie dobre grafy łączą się w jedno skupisko ruchami jednej
krawędzi; blisko R skupisko pęka, pojawiają się grafy izolowane, a przy c = 0 zostają tylko one. Rodziny z większym
ładunkiem (np. (4,5), c = 7) mają więcej miękkich krawędzi. To zgadza się z interpretacją „ładunek = szerokość okna”.

---

## 3. Dla matematyka lub fizyka (zwięźle)

* Niech S ⊂ {0,1}^E będzie zbiorem (s,t)-dobrych kolorowań K_n i d: {0,1}^E → ℤ^V mapą czerwonych stopni.
  Lemat Greenwooda–Gleasona daje d(S) ⊂ ∏_v [a−1−c, a−1] przy n = R − 1. Przy c = 0: S ⊂ d^{−1}(a−1, …, a−1),
  jedno włókno.
* Włókna mapy stopni mają minimalną odległość Hamminga 4 (różnica dwóch punktów włókna to zbalansowany podgraf
  naprzemienny, suma cykli naprzemiennych długości ≥ 4). Zatem S jest kodem o odległości ≥ 4, w szczególności
  każdy punkt S jest izolowany w sensie Zdeborovej–Mézarda (brak sąsiadów w odległości 1).
* Formalnie (Lean 4, bez dodatkowych aksjomatów): `zero_charge_frozen` dla każdych a ≥ R(s−1,t), b ≥ R(s,t−1)
  i n = a + b − 1; przeniesione do `ValuedCSP` z Mathlib (`zero_charge_isolated`). Odległość ≥ 4 jest na razie tylko
  w tekście.
* Interpretacja: c jest dokładnym, całkowitym parametrem luzu (szerokość okna stopni minus 1). Hipoteza (nie twierdzenie):
  liczba miękkich krawędzi i rozdrobnienie skupisk rosną z c; wyjątek (3,9) pokazuje, że nie jest to zależność monotoniczna.
* Fizycznie: deterministyczna rodzina CSP na progu spełnialności, w której przy c = 0 cała przestrzeń stanów
  podstawowych leży w jednym sektorze z „regułą lodu”, więc lokalna dynamika jest nieergodyczna i potrzebne są ruchy
  pętlowe, jak w algorytmach pętlowych dla lodu (Barkema–Newman 1998).
* Zastosowania: test domkniętości katalogów, zawężenie przestrzeni poszukiwań do kolorowań regularnych i zamrożonych
  przy dowodzeniu c ≥ 1, projektowanie wyszukiwania lokalnego (ruchy ≥ 4 krawędzi zachowujące stopnie).

---

## 4. Przykłady z życia, w których mechanizm działa **dokładnie**

Wspólny mechanizm: **(1) pewna liczba lokalna jest wymuszona co do jednego, (2) każdy pojedynczy ruch ją zmienia.**
Wtedy żaden pojedynczy ruch nie prowadzi do innego rozwiązania, a najmniejszy dozwolony ruch to pętla.
W każdym przykładzie podaję, co odpowiada czemu.

| Przykład | Liczba wymuszona | Pojedynczy ruch | Najmniejszy dozwolony ruch | Odpowiednik u nas |
|---|---|---|---|---|
| **Lód (woda)**, reguły lodu Bernala–Fowlera | każdy tlen ma dokładnie 2 protony blisko i 2 daleko | przesunięcie jednego protonu łamie regułę w dwóch tlenach | obrót protonów wzdłuż pętli (ruch pętlowy w symulacjach) | czerwony stopień = liczba bliskich protonów; ruch pętlowy = cykl naprzemienny |
| **Lód spinowy** (Dy₂Ti₂O₇, Ho₂Ti₂O₇) | „2 do środka, 2 na zewnątrz” w każdym czworościanie | odwrócenie jednego spinu tworzy monopol | pętla spinów | to samo |
| **Wiązania chemiczne** | węgiel ma dokładnie 4 wiązania (walencyjność) | dodanie lub usunięcie jednego wiązania łamie walencyjność | wymiana wiązań parami (np. metateza olefin, reakcje 4-centrowe) | stopień = walencyjność; metateza = zamiana 2 + 2 krawędzi |
| **Sudoku** | każda cyfra raz w wierszu, kolumnie i bloku | zmiana jednej kratki daje powtórzenie | zamiana cyfr wzdłuż cyklu kratek (najmniejszy „zbiór nieunikniony” w sudoku ma 4 kratki) | wiersz = wierzchołek, cyfra = kolor |
| **Plan rozgrywek „każdy z każdym”** | każda drużyna gra dokładnie raz w każdej kolejce | przeniesienie jednego meczu daje drużynie 0 albo 2 mecze w kolejce | zamiana dwóch meczów między kolejkami (cykl) | drużyna = wierzchołek, kolejka = kolor |
| **Prąd w obwodzie** (prawo Kirchhoffa) | suma prądów w węźle = 0 | zmiana prądu w jednym przewodzie łamie bilans w dwóch węzłach | zmiana wzdłuż zamkniętej pętli | bilans w węźle = wymuszony stopień |

Dlaczego to jest dokładnie ten sam mechanizm: w każdym przypadku dowód „żaden pojedynczy ruch nie działa” jest ten
sam co w naszym Lemacie 4 (jedna zmiana przesuwa jedną liczbę o 1), a „najmniejszy ruch to pętla” to ten sam rachunek
co odległość ≥ 4.

### Gdzie analogia się kończy

* W tych przykładach liczba lokalna jest wymuszona **z założenia** (regułą fizyki, chemii albo gry). U Ramseya nikt jej
  nie narzuca: wymusza ją sam zakaz klik, i to tylko przy zerowym ładunku. To jest treść twierdzenia.
* Lód i lód spinowy mają ogromną liczbę rozwiązań (entropia resztkowa Paulinga), a brzegi Ramseya z zerowym ładunkiem
  mają bardzo mało (np. jeden graf dla (4,4) przy 17 wierzchołkach). Mechanizm zamrożenia jest wspólny,
  ale „rozmiar” przestrzeni rozwiązań bardzo różny.
* Nie twierdzimy, że lód „jest” problemem Ramseya ani odwrotnie. Wspólna jest struktura dowodu, nie fizyka materiału.

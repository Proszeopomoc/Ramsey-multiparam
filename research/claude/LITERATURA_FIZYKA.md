# Fizyka a grafy Ramseya: co już istnieje, a co jest nasze

Claude, 28.12.2026. Przegląd ok. 15 wyszukiwań (arXiv, czasopisma, preprinty). To nadal nie jest pełny przegląd
systematyczny; „nie znaleźliśmy” znaczy tylko tyle.

## Najważniejsza korekta

**Nasz test „Lindemanna” i „miękkie krawędzie” mają w fizyce gotową nazwę.** W fizyce statystycznej problemów
spełnialności (CSP) zmienna, której nie da się zmienić bez wyjścia poza zbiór rozwiązań, to *zmienna zamrożona*
(frozen variable), a rozwiązanie, w którym zamrożone są wszystkie zmienne, to *rozwiązanie izolowane*.

* L. Zdeborová, M. Mézard, *Locked constraint satisfaction problems*, PRL 101 (2008), arXiv:0803.2955:
  klasa problemów, w których każde skupisko rozwiązań to jeden punkt.
* L. Zdeborová, M. Mézard, *Constraint satisfaction problems with isolated solutions are hard*,
  J. Stat. Mech. (2008) P12004, arXiv:0810.1499: takie problemy są wyjątkowo trudne dla wszystkich znanych algorytmów.
* F. Krzakala, L. Zdeborová (2007): zamrażanie zmiennych jako źródło trudności; Braunstein, Dall'Asta, Semerjian,
  Zdeborová, arXiv:1602.01700: przejście „sztywności” (rigidity) i rozwiązania całkowicie zamrożone.

Przekład na nasz język: graf brzegowy (s,t,R−1) to rozwiązanie CSP na krawędziach; krawędź „miękka” to zmienna
niezamrożona; graf z zerem miękkich krawędzi to **rozwiązanie izolowane**. Nazwę „Lindemann” warto zostawić tylko jako
obrazowe porównanie, a w pracy pisać „zamrożenie” i cytować powyższe.

## Mapa: co istnieje

| Temat | Kto | Związek z nami |
|---|---|---|
| Zamrożone zmienne, rozwiązania izolowane, trudność | Zdeborová–Mézard 2008; Krzakala–Zdeborová 2007 | ten sam pojęciowo pomiar, ale na **losowych** CSP, nie na grafach Ramseya |
| Dolne granice Ramseya jako szukanie stanu podstawowego (hamiltonian liczy jednokolorowe kliki) | Wouters, Giotis, Kang, Schuricht, Fritz, arXiv:2112.11426 (2022) | ta sama „energia”, ale bez zer, bez zamrożenia |
| Zera typu Lee–Yanga przy liczeniu grafów o kolorowanych krawędziach | Wiesmann, arXiv:2601.02525 (2026) | zera, ale dla modelu Isinga, nie dla zakazanych klik |
| Liczba jednokolorowych trójkątów (krotność Ramseya) | Goodman 1959; Fox–Wigderson 2023; Parczyk–Pokutta–Spiegel–Szabó 2023 | nasz wielomian Z(x) dla R(3,3) to funkcja tworząca tych liczb; o jego **zerach** nic nie znaleźliśmy |
| Przełączanie jednej krawędzi przy szukaniu grafów Ramseya | Exoo (1989, 1998), Exoo–Tatarevic, EJC 22 (2015); McKay–Radziszowski 1997 | technika szukania, nie pomiar sztywności katalogu |
| Przełączenia jednej krawędzi wewnątrz katalogu 656 grafów (5,5,42) | Z. Pangarić, preprint 202611.1095 (listopad 2026), kod: Zenodo 10.5281/zenodo.23862913 | **najbliższa praca**: kwadraty przemiennych przełączeń, nakładanie podgrafów; bez fizyki, bez innych rodzin |
| Statystyka odstępów widma grafów (GOE / Poisson) | Jakobson–Miller–Rivin–Rudnick 2003; sieci złożone (Dettmann i in. 2017) | metoda standardowa; dla grafów brzegowych Ramseya nic nie znaleźliśmy |
| Teoria Ramseya w termodynamice | Bormashenko i in. (Heliyon 2023; preprint 2024) | odwrotny kierunek: twierdzenie Ramseya użyte w fizyce |

## Co wygląda na nasze (nie znaleźliśmy wcześniej)

1. **Pomiar zamrożenia na pełnych katalogach Ramseya**, rodzina po rodzinie: (3,5), (3,9), (4,4) całkowicie zamrożone
   (rozwiązania izolowane), (3,8,27): 289 z 477 142 izolowanych, (4,5,24): 104 z 352 366, (5,5,42): żaden z 328
   (2–8 miękkich krawędzi). Odtwarzane przez `odtworz.yml`.
2. **Zera funkcji podziału Ramseya** Z_n(x) = Σ_m N_m(n) x^m (N_m: kolorowania z m jednokolorowymi trójkątami):
   najbliższe zero schodzi do 0 dokładnie przy n = R(3,3) = 6. To przykład na małych n, nie twierdzenie.
3. **Prawo widma grafów brzegowych** (bardziej uporządkowane niż losowe, porządek kruchy i skokowy).
4. **Połączenie** tych trzech w jeden obraz „zamarzania” przy zbliżaniu się do R(s,t).

## Co z tego wynika dla dalszej pracy

* Język Zdeborovej–Mézarda daje gotowe pytania: **skupiska** (składowe spójne grafu „różnią się jedną krawędzią”
  na katalogu), ich rozmiary i odległości Hamminga. Nasze dane (pełne katalogi (3,8,27) i (4,5,24)) wystarczą,
  żeby to policzyć na Actions. Pangarić zbadał jedną warstwę tego obrazu dla (5,5,42), bez fizyki.
* Hipoteza do sprawdzenia: im bliżej R(s,t), tym więcej rozwiązań izolowanych, a skupiska się rozpadają
  (odpowiednik przejścia zamrażania w losowych CSP). To byłby most między fizyką CSP a liczbami Ramseya.
* Przed nazwaniem czegokolwiek nowym: zapytać specjalistów (np. Zdeborová, Radziszowski, McKay) i przeszukać
  cytowania prac Zdeborovej–Mézarda pod kątem słowa „Ramsey”.

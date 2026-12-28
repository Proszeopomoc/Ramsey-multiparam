# Skupiska rozwiązań na katalogach Ramseya

Claude, 28.12.2026. Język: L. Zdeborová, M. Mézard (PRL 2008, arXiv:0803.2955; J. Stat. Mech. 2008, arXiv:0810.1499),
zob. `../LITERATURA_FIZYKA.md`. Liczone publicznie: workflow `skupiska.yml`, przebieg 52294989452,
pełny wynik w `wyniki_52294989452.txt`. Dane: `data/mckay/` (pełne warstwy McKaya, sumy SHA-256) i `data/`.

## Co liczymy

Graf brzegowy to rozwiązanie problemu spełnialności, w którym zmiennymi są krawędzie. Dwa grafy katalogu łączymy,
gdy jeden powstaje z drugiego przez zmianę koloru jednej krawędzi (z dokładnością do izomorfizmu, więc to
„zgrubny” obraz przestrzeni rozwiązań). **Skupisko** to składowa spójna tego grafu, **graf izolowany** nie ma
żadnej miękkiej krawędzi (wszystkie zamrożone).

Kontrola: w żadnej rodzinie zmiana jednej krawędzi nie wyprowadziła poza katalog (0 przypadków), także dla 656 grafów (5,5,42).

## Wyniki: przejście w miarę zbliżania się n do R

| Rodzina | n | grafów | skupisk | największe skupisko | izolowanych |
|---|---|---|---|---|---|
| (4,4), R = 18 | 3–11 | do 546 356 | 1 | 100% | 0 |
| | 12 | 1 449 166 | 2 | 100% (8 grafów osobno) | 0 |
| | 13 | 1 184 231 | 3 | 100% | 1 |
| | 14 | 130 816 | 2 | 100% (40 osobno) | 0 |
| | 15 | 640 | 8 | 89% | 2 |
| | 16 | 2 | 2 | 50% | 2 (wszystkie) |
| | 17 | 1 | 1 | — | 1 (wszystkie) |
| (3,5), R = 14 | 3–12 | do 313 | 1 | 100% | 0 |
| | 13 | 1 | 1 | — | 1 (wszystkie) |
| (3,4), R = 9 | 3–8 | do 15 | 1 | 100% | 0 |
| (3,6), R = 18 | 3–17 | do 275 086 | 1 | 100% | 0 |
| (3,7), R = 23 | 22 | 191 | 9 | 75% | 4 |
| (3,8), R = 28 | 27 | 477 142 | 3 237 | 81% | 289 |
| (3,9), R = 36 | 35 | 1 | 1 | — | 1 (wszystkie) |
| (4,5), R = 25 | 24 | 352 366 | 1 899 | **25%** | 104 |
| (5,5), R ≥ 43 | 42 | 328 klas | 6 | 39% | 0 |
| (4,6), R ≥ 36 | 35 (katalog niepełny) | 37 | 2 | 92% | 0 |

## Odczyt

1. **Daleko od R przestrzeń rozwiązań jest jedną spójną całością** (jedno skupisko, 100%), we wszystkich rodzinach.
2. **Blisko R przestrzeń pęka na skupiska**, a potem pojawiają się rozwiązania izolowane. Dla (4,4) widać to
   krok po kroku: 1 → 2 → 3 → 2 → 8 skupisk, potem już tylko punkty izolowane (n = 16, 17). To jakościowo ten sam
   obraz co przejścia skupiania i zamrażania w losowych CSP.
3. **Rodziny zamarzają różnie.** (3,6) zostaje spójna aż do n = R − 1 = 17, a (4,5) przy n = 24 jest silnie
   pokawałkowana (największe skupisko to tylko 25%). (5,5,42) leży pośrodku: 6 skupisk, ale zero izolowanych.
4. Rodziny z jednym grafem brzegowym ((3,5), (3,9), (4,4)) kończą jako rozwiązania całkowicie zamrożone.
   Dla C13(1,5) i P17 jest to **udowodnione w Lean** (`lean/RamseyCore/Zamrozenie.lean`, gałąź `claude/lean-pieciokaty`).

## Twierdzenie: ładunek zero ⇒ pełne zamrożenie

`lean/RamseyCore/ZeroLadunek.lean` (`zero_charge_frozen`, gałąź `claude/lean-pieciokaty`): jeśli
R(s,t) = R(s−1,t) + R(s,t−1) (ładunek c(s,t) = 0), to na R − 1 wierzchołkach **każde** dobre kolorowanie jest
rozwiązaniem izolowanym. Powód: stopnie są wymuszone, a zmiana jednej krawędzi zmienia stopień jej końca o 1.
Nie potrzeba katalogu ani izomorfizmów. Wnioski w Lean: (3,3) na 5, (3,5) na 13, (4,4) na 17 wierzchołkach.

Zgodność z pomiarem: rodziny z ładunkiem 0 ((3,5), (4,4)) kończą jako punkty izolowane. Rodziny z dodatnim ładunkiem
mają miękkie krawędzie: (3,4) c = 1, (3,6) c = 2, (3,7) c = 2, (3,8) c = 3, (4,5) c = 7. Wyjątek w drugą stronę:
(3,9) ma c = 1, a jego jedyny graf jest izolowany, więc twierdzenie nie odwraca się.

Hipoteza do sprawdzenia: ładunek mierzy „luz” na brzegu; im większy ładunek, tym więcej miękkich krawędzi
i drobniejsze skupiska. (4,5) z c = 7 jest najbardziej pokawałkowane (największe skupisko 25%), co pasuje.

## Zastrzeżenia

* Skupiska liczymy na klasach izomorfizmu, nie na kolorowaniach z etykietami. To obraz zgrubny: dwa kolorowania
  z tej samej klasy nie muszą być połączone ruchami po jednej krawędzi.
* Katalogi (4,6,35) i (5,5,42) mogą być niepełne.
* To pomiary na małych n, nie twierdzenie o przejściu fazowym. „Przejście” znaczy tu: jakościowa zmiana struktury.

## Następne kroki

* Odległości Hamminga między skupiskami (czy skupiska są daleko od siebie, jak w fizyce).
* To samo dla warstw (3,7) n < 22 i (4,5) n < 24, gdy będą pełne dane.
* W Lean: izolacja dla większych przypadków i ogólne twierdzenie o zamrożonych krawędziach.

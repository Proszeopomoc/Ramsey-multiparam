# Krzywa przeżycia: jak ograniczenie hamuje przyrost kolorowań

Autor: Claude, 24.12.2026, na pomysł Michała Machury (analogia z populacją bakterii ograniczaną przez środowisko). Gałąź `claude/krzywa-przezycia`.

**Pytanie.** N(n) to liczba oznakowanych 2-kolorowań Kₙ bez czerwonej K_s i bez niebieskiej K_t. Każde kolorowanie Kₙ ma 2ⁿ „potomków” (sposobów dołożenia wierzchołka); część przeżywa. Współczynnik przeżycia λ(n) = N(n+1) / (N(n)·2ⁿ) mierzy, jak ograniczenie (zakaz klik) hamuje przyrost. Jak wygląda cała krzywa aż do progu R(s,t)?

## Metody

| Program | Co robi | Do kiedy działa |
|---|---|---|
| `knuth.c … dokladnie` | dokładny DFS po krawędziach | n ≤ 8 |
| `knuth.c` | estymator Knutha (1975): losowe ścieżki w drzewie przeszukiwań | (4,4): do 14, potem ścieżki wymierają |
| `populacja.c` | sekwencyjne Monte Carlo z selekcją (populacja P kolorowań, resampling przy ESS < P/2; jak PERM w fizyce polimerów). Opcjonalnie od wierzchołka VW: dokładne wyliczenie wszystkich potomków cząstki | patrz niżej |
| `konce.py` | dokładne N na końcu rodziny z pełnego katalogu: Σ n!/|Aut(G)| | — |
| `analiza.py` | średnie z 6 ziaren, rozrzut, λ(n) | — |

Oba estymatory są bezstronne; rozrzut między ziarnami pokazuje ich wiarygodność.

## Kalibracja (zgodnie z uwagą Michała: na rodzinach podobnych do (5,5), nie na (2,2) czy (3,3))

Pełny katalog (4,5,24) jest niedostępny z tego środowiska (strona McKaya zablokowana), więc kalibracja użyła rodzin z katalogami w repo: (4,4) — diagonalna, jak (5,5) — i (3,7).

| Kontrola | Wynik |
|---|---|
| DFS (`knuth.c dokladnie`) wobec pełnego przeglądu i kontroli z `../kolorowania-kn/` | identyczne dla (5,5) n ≤ 8, (4,4) n ≤ 8, (3,3) |
| `populacja.c`, (5,5), n ≤ 9 | błąd ≤ 0,1% wobec dokładnych |
| `populacja.c`, (4,4), n ≤ 8 | błąd ≤ 0,2% |
| (4,4), koniec rodziny (tryb wierzchołkowy od 11, 4 ziarna, P = 10⁵) | n = 16: średnia 4,9·10¹² wobec dokładnych 5,23·10¹²; n = 17: 3,0·10¹² wobec 2,62·10¹² (pojedyncze przebiegi od 0 do 8,9·10¹²) |
| (3,7), koniec rodziny n = 22 (1,83·10²³) | populacja wymiera przy n = 20–21, także w trybie wierzchołkowym |

**Wniosek z kalibracji:** metoda dokładnie śledzi krzywę w części wzrostu i na początku spadku, ale ostatnie 1–2 kroki przed progiem są tak rzadkie, że populacja P = 10⁵ wymiera. To limit metody, a nie błąd programu.

## Wynik: krzywe dla trzech rodzin (P = 10⁵, 6 ziaren, `wyniki/zestawienie.txt`)

| | (4,4) | (3,7) | (5,5) |
|---|---|---|---|
| koniec rodziny (ostatnie n z kolorowaniem) | 17 | 22 | 42 (hipoteza) |
| szczyt N(n) | n = 14, 1,1·10¹⁶ | n = 19, 9,3·10²⁶ | n ≥ 30, ≥ 10⁸⁷ (n = 29: 2,7·10⁸⁷ ± 33%) |
| N na końcu (dokładnie) | 2,6·10¹² | 1,8·10²³ | 7,6·10⁵³ (przy pełnym katalogu) |
| **spadek od szczytu do końca** | **≈ 3,6 rzędu wielkości** | **≈ 3,7 rzędu** | **≥ 33 rzędy** |
| populacja wymiera przy n | 15 | 20–21 | 30–31 |
| **odległość wymarcia od końca** | **2** | **1–2** | **11–12** |

λ(n) dla (5,5) spada od 99,8% (n = 4) przez 7,6% (n = 20) do ~10⁻⁹ (n = 30); dla (4,4) od 97% do ~5·10⁻⁶ przy n = 14.

**Co to znaczy.** W rodzinach kalibracyjnych „populacja” kolorowań po szczycie spada o niecałe 4 rzędy wielkości i kończy się 1–2 kroki później. W (5,5), jeśli 656 znanych grafów to wszystkie, spadek od szczytu do 42 wynosi co najmniej 33 rzędy wielkości i trwa co najmniej 11 kroków. Kolorowania na 42 wierzchołkach są więc niezwykle rzadkimi „ocalałymi”, zupełnie niepodobnymi do typowych kolorowań przy szczycie. (Korekta 24.12: wcześniej było tu napisane, że wszystkie znane grafy na 42 są zbudowane z cyrkulantu 41. To nieprawda: żaden z 656 grafów po usunięciu wierzchołka nie daje cyrkulantu 41 (sprawdzone), a §-owa kalibracja w README głównym pokazuje, że cyrkulant 41 nie przechodzi w graf na 42 nawet przy wymianie 9 wierzchołków.)

## Ograniczenia
- Wartości dla n ≥ 27 w (5,5) mają rozrzut 10–140%; szczyt jest znany tylko z dołu.
- „Odległość wymarcia” zależy od P (przy P = 4·10⁵ też 30–31, więc słabo), ale nie jest niezmiennikiem rodziny.
- Liczba 33 rzędów opiera się na N(42) z katalogu; nieznane grafy (5,5,42) mogłyby ją zmniejszyć, ale nie do poziomu kalibracji bez astronomicznej liczby nowych grafów.
- Żaden z tych wyników nie dowodzi niczego o R(5,5).

## Drugie „środowisko”: zakaz indukowanego pięciokąta (24.12, 02:00)

Ten sam program z `C5=1`: dodatkowo zakazany indukowany C5 (czerwony cykl z niebieskimi przekątnymi, jak `Pentagon` w Lean). Progi są tu znane dokładnie z certyfikatów DRAT (`../pieciokat-prog/`), więc kalibracja jest pełna. Dokładne liczby z `knuth.c dokladnie` (z `C5=1`): (3,4): 310, 2200, 360, 0 dla n = 5…8; (3,5): 84 045, 1 283 985, 985 680, 0 dla n = 7…10.

| Rodzina z zakazem C5 | ostatnie n z kolorowaniem (dokładnie) | populacja P = 10⁵ dochodzi do | odległość wymarcia od końca |
|---|---|---|---|
| (3,5) | 9 | 9 (N(9): 0,99–1,02·10⁶ wobec 985 680) | 0 |
| (4,4) | 11 | 11 | 0 |
| (4,5) | 15 | 14 | 1 |
| **(5,5)** | **≥ 20** (świadek SAT), prawdziwy koniec 20–27 | **18**, także w trybie wierzchołkowym od 17 | **≥ 2** |

Wszystkie 15 zapisanych ocalałych na 16–18 wierzchołkach przeszło niezależne sprawdzenie (`../pieciokat-prog/sprawdz.py`): `wyniki/ocaleni_c5_55.txt`.

**Wynik w obu środowiskach jest ten sam:** w rodzinach kalibracyjnych populacja dochodzi do końca rodziny albo ginie krok wcześniej, a w (5,5) ginie wyraźnie wcześniej. Kolorowania, które w (5,5) da się przedłużyć do końca, są więc rzadkie i nietypowe także przy dodatkowym zakazie. Populacja nie dała nowej dolnej granicy P(5,5); świadek na 20 wierzchołkach z SAT pozostaje najlepszy.

## Czym przedłużalne różnią się od typowych (24.12, rano)

`rozszerzenia.c` liczy dokładnie, na ile sposobów da się dołożyć jeden wierzchołek (kontrola: graf (4,4,16) przedłużalny ma 1 przedłużenie, drugi 0; grafy (4,4,17) i (5,5,42) mają 0). `cechy.py`: gęstość, odchylenie stopni, jednobarwne trójkąty i K4, skrajne wartości własne, |Aut| > 1. `korelacja.py`: korelacja Spearmana cech z liczbą przedłużeń w obrębie jednej grupy. Pliki w `cechy/`.

**Grupy.** *Typowe*: populacja SMC przy danym n (po resamplingu w przybliżeniu jednostajna wśród dobrych kolorowań; duplikaty usunięte). *Przedłużalne*: losowe podgrafy na n wierzchołkach z 656 znanych grafów (5,5,42), czyli kolorowania na pewno przedłużalne do 42.

### (5,5), bez dodatkowego zakazu, n = 26 (n = 22 podobnie)

| | typowe (770) | przedłużalne do 42 (1000) |
|---|---|---|
| przedłużenia o 1 wierzchołek, mediana (200 próbek) | 3 578 | **52 237** (≈ 15×) |
| odchylenie stopni | 1,17 ± 0,17 | **1,62 ± 0,20** |
| jednobarwne trójkąty | 588 ± 5 | **605 ± 8** |
| jednobarwne K4 | 263 ± 9 | **308 ± 16** |
| λ_min | −4,63 ± 0,20 | −4,91 ± 0,29 |
| gęstość, λ_max, symetria | bez różnicy (0,500; 12,6–12,7; 0% z |Aut| > 1) | |

W obrębie typowych (400 próbek): więcej przedłużeń mają te z bardziej nierównymi stopniami (ρ = +0,25), większą liczbą jednobarwnych trójkątów (ρ = +0,26) i K4 (ρ = +0,25), wszystkie p < 10⁻⁶. W obrębie przedłużalnych kierunek ten sam (ρ = +0,10 do +0,21).

**Odczyt.** Wbrew intuicji kolorowania z „przyszłością” nie unikają prawie-zakazanych struktur, tylko je *skupiają*: więcej jednobarwnych K4, nierówne stopnie. Typowe kolorowanie rozprasza ograniczenia równomiernie, więc każdy nowy wierzchołek natrafia na nie wszędzie. Skupione kolorowanie zostawia „wolne nisze”. Analogia z populacją: kolonie zajmujące część zasobów intensywnie, a część zostawiające wolną.

### (5,5) z zakazem indukowanego C5, n = 18

| | typowe (618 różnych z 30 ziaren) | podgrafy świadka na 20 (380, graf i dopełnienie) |
|---|---|---|
| przedłużenia o 1 wierzchołek | 396 z 400 ma **0** | wszystkie ≥ 1, mediana 5 |
| odchylenie stopni | 2,10 ± 0,17 | 1,95 ± 0,16 |
| jednobarwne K4 | 81 ± 7 | 84 ± 5 |
| |Aut| > 1 | 15,5% | 4,2% |

Tu reguła „skupiania” **nie** się potwierdza: odchylenie stopni ma odwrotny kierunek, różnica w K4 jest mała, a korelacje w obrębie typowych są słabe (|ρ| ≈ 0,13) i opierają się na 4 kolorowaniach z niezerową liczbą przedłużeń.

### Ograniczenia
- „Przedłużalne” (5,5) pochodzą z 328 blisko spokrewnionych grafów (jedna rodzina w sensie McKaya–Radziszowskiego; nie pochodzą od cyrkulantu 41 — korekta 24.12); cechy mogą opisywać tę rodzinę, a nie każde kolorowanie przedłużalne do 42.
- W środowisku C5 grupa przedłużalna to podgrafy jednego grafu.
- To korelacje, nie przyczyny.

## Test przyczynowy: czy sterowanie ku skupianiu pomaga przetrwać? (24.12, 09:30)

`populacja.c` z `BETA`: przy krawędzi z dwoma dopuszczalnymi kolorami kolor c wybierany z p_c ∝ exp(β · liczba jednobarwnych trójkątów, które tworzy). Pliki: `sterowanie/`.

**Wersja z poprawką wag (bezstronna).** Liczby N(n) przy n = 7–9 zgodne z dokładnymi w 1% dla β = 0,3 i 1. Populacja ginie przy n = 30–32 dla każdego β od −0,3 do 2 (3 ziarna każdy). Ale skład populacji przy n = 26 jest taki sam jak bez sterowania (K4 264 wobec 264): **poprawka wag przy resamplingu dokładnie znosi sterowanie**, więc ta wersja niczego nie testuje. Błąd w projekcie pierwszej wersji testu, opisany tu jawnie.

**Wersja z prawdziwą selekcją (`SELEKCJA=1`, bez poprawki wag, liczby N(n) obciążone).**

| β | populacja żyje do n (3 ziarna) | n = 26: odchylenie stopni | jednobarwne K4 |
|---|---|---|---|
| 0 (bez sterowania) | 31, 31, 31 | 1,17 | 264 |
| +1 (skupianie) | 29, 29, 30 | 2,23 | 343 |
| +3 (silne skupianie) | 25, 23, 24 | — | — |
| −1 (rozpraszanie) | 30, 29, 29 | 1,09 | 259 |

Mediany liczby przedłużeń o jeden wierzchołek w populacjach (150 cząstek, w większości kopie kilku przodków) wahały się między próbami od 815 do 6 868 i nie nadają się do porównań.

**Wniosek:** wymuszone lokalne skupianie (więcej jednobarwnych trójkątów i K4, nierówne stopnie — nawet silniej niż w podgrafach grafów z katalogu) **nie wydłuża przetrwania, a silne je skraca**. Korelacja „skupienie ↔ więcej przedłużeń” z poprzedniej sekcji nie jest więc dźwignią: krótkoterminowe „miejsce na wzrost” nie przekłada się na dojście do końca. Grafy z katalogu zawdzięczają przetrwanie globalnej strukturze (jedna rodzina w sensie McKaya–Radziszowskiego; nie pochodzą od cyrkulantu 41 — korekta 24.12), a nie lokalnej regule wyboru koloru. W języku biologii: szybki przyrost w krótkim okresie (strategia r) nie zapewnia przetrwania przy pojemności środowiska.

## Następne kroki
1. Kalibracja na (4,5) z pełnym katalogiem 352 366 grafów na 24 (wymaga pliku z users.cecs.anu.edu.au/~bdm/data/).
2. Lepsze przewidywanie potomków (np. ocena „ile kolorowań nowego wierzchołka przeżyje” zamiast losowego wyboru koloru), żeby sięgnąć dalej niż n = 31.
3. Zakaz C5 i porównanie cech zrobione (sekcje wyżej).
4. Test przyczynowy lokalnego skupiania zrobiony: wynik negatywny (sekcja wyżej). Kolejny pomysł: sterowanie globalne, np. ku strukturze podwojenia 21 → 42 (inwolucja bez punktów stałych, §61), a nie ku cyrkulantowi 41, który do 42 nie prowadzi, i sprawdzenie, czy taka populacja dochodzi dalej.
5. Więcej przedłużalnych grafów w środowisku C5 (SAT na 20 z różnymi ziarnami) zamiast podgrafów jednego świadka.

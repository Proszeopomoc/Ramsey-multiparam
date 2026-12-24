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

**Co to znaczy.** W rodzinach kalibracyjnych „populacja” kolorowań po szczycie spada o niecałe 4 rzędy wielkości i kończy się 1–2 kroki później. W (5,5), jeśli 656 znanych grafów to wszystkie, spadek od szczytu do 42 wynosi co najmniej 33 rzędy wielkości i trwa co najmniej 11 kroków. Kolorowania na 42 wierzchołkach są więc niezwykle rzadkimi „ocalałymi”, zupełnie niepodobnymi do typowych kolorowań przy szczycie. Zgadza się to z tym, że wszystkie znane są zbudowane z cyrkulantu 41 i jego modyfikacji, ale samo tego nie dowodzi.

## Ograniczenia
- Wartości dla n ≥ 27 w (5,5) mają rozrzut 10–140%; szczyt jest znany tylko z dołu.
- „Odległość wymarcia” zależy od P (przy P = 4·10⁵ też 30–31, więc słabo), ale nie jest niezmiennikiem rodziny.
- Liczba 33 rzędów opiera się na N(42) z katalogu; nieznane grafy (5,5,42) mogłyby ją zmniejszyć, ale nie do poziomu kalibracji bez astronomicznej liczby nowych grafów.
- Żaden z tych wyników nie dowodzi niczego o R(5,5).

## Następne kroki
1. Kalibracja na (4,5) z pełnym katalogiem 352 366 grafów na 24 (wymaga pliku z users.cecs.anu.edu.au/~bdm/data/).
2. Lepsze przewidywanie potomków (np. ocena „ile kolorowań nowego wierzchołka przeżyje” zamiast losowego wyboru koloru), żeby sięgnąć dalej niż n = 31.
3. Różne „środowiska”: ten sam program dla zakazu indukowanego C5 (progi P(s,t) z `../pieciokat-prog/`).

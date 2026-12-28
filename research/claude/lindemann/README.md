# „Kryterium Lindemanna” dla grafów Ramseya (28.12.2026)
Inspiracja (M. Machura): w stałym parawodorze rozrzut położenia cząsteczki to ok. 0,7 Å, czyli ok. 0,18 odległości do sąsiada.
Kryterium Lindemanna mówi, że kryształ topi się przy ok. 0,10–0,15. Parawodór jest „kryształem kwantowym” na granicy stopienia.
Cyfra 7 w 0,7 Å zależy od jednostki, więc porównujemy tylko liczby bezwymiarowe.

## 1. Tolerancja na losowy nieporządek (`lind.c`)
Z grafu na granicy zmieniamy losowo kolory krawędzi, aż pojawi się zakazana klika.
| rodzina | średni odsetek krawędzi wytrzymany | pęka już przy 1. zmianie |
|---|---|---|
| (3,3) C5 | 0 | 100% |
| (3,4) | 0,005 | 87% |
| (3,5), (3,9), (4,4) | 0 | 100% |
| (3,6), (3,7), (3,8), (4,5) | ≤ 0,0002 | 97–98% |
| (4,6), (5,5) | ≤ 0,0001 | 100% |
Grafy na granicy nie tolerują praktycznie żadnego losowego nieporządku. „Temperatura topnienia” wynosi 0.
Jednocześnie mają wbudowane 10–18% odstępstwa od idealnego zegara. To odpowiada rozrzutowi zerowemu kryształu kwantowego (parawodór: ok. 0,18), a nie drganiom cieplnym.

## 2. Miękkie krawędzie (`safe.c`, pełne katalogi): krawędź jest miękka, gdy jej przekolorowanie nie tworzy zakazanej kliki
| rodzina | grafów | miękkich krawędzi na graf (min / średnio / max) | odsetek krawędzi | grafy bez żadnej miękkiej |
|---|---|---|---|---|
| (3,4) | 3 | 3 / 3,67 / 4 | 13% | 0 |
| (3,5) | 1 | 0 | 0 | 1 (kryształ) |
| (3,6) | 7 | 3 / 3,71 / 4 | 2,7% | 0 |
| (3,7) | 191 | 0 / 6,43 / 12 | 2,8% | 4 |
| (3,8) | 477 142 | 0 / 6,81 / 18 | 1,9% | 289 |
| (3,9) | 1 | 0 | 0 | 1 (kryształ) |
| (4,4) | 1 | 0 | 0 | 1 (kryształ) |
| (4,5) | 352 366 | 0 / 8,90 / 24 | 3,2% | 104 |
| (4,6) | 37 (niepełny) | 1 / 4,16 / 9 | 0,7% | 0 |
| (5,5) | 328 | 2 / 6,22 / 8 | 0,72% | 0 |
Obserwacje:
- Rodziny z jedynym grafem na granicy (3,5), (3,9), (4,4) to doskonałe kryształy: **zero miękkich krawędzi**. Żaden ruch nie prowadzi do innego grafu, więc graf jest jeden.
- Rodziny liczne mają miękkie krawędzie. Przekolorowanie miękkiej krawędzi daje inny graf tej samej rodziny, więc miękkie krawędzie łączą „włókna” w sieć.
- (5,5): każdy z 328 grafów ma 2–8 miękkich krawędzi (0,72% krawędzi, jak (4,6)). Żaden nie jest doskonałym kryształem.

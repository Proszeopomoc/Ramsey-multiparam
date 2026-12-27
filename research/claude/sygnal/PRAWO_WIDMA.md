# Ukryte prawo widma grafów Ramseya: co nim rządzi (27.12.2026)

## Definicja
Dla grafu G na n wierzchołkach: macierz Seidela S (czerwona krawędź +1, niebieska −1), wartości własne λ1 ≤ … ≤ λn.
Odstępy s_i = λ_{i+1} − λ_i, r_i = min(s_i, s_{i+1}) / max(s_i, s_{i+1}), a ⟨r⟩ to średnia. Nie wymaga rozwijania widma.
Wzorce: macierze losowe GOE ⟨r⟩ ≈ 0,531 (poziomy się odpychają), widmo nieskorelowane (Poisson) ⟨r⟩ ≈ 0,386.

## Wyniki (± to błąd średniej)
| zbiór | ⟨r⟩ |
|---|---|
| (5,5,42) znane, 328 | **0,457 ± 0,003** |
| losowe o tych samych stopniach | 0,530 ± 0,003 |
| losowe 21-regularne na 42 | 0,525 ± 0,003 |
| (3,7,22), pełny katalog, 191 | **0,405 ± 0,008** |
| losowe o tych samych stopniach | 0,531 ± 0,005 |
| (5,5,30) bez K5 z wyżarzania, 40 (daleko od granicy) | 0,530 ± 0,008 |
| (5,5,36) bez K5 z wyżarzania, 18 | 0,535 ± 0,007 |
| kawałki 41-wierzchołkowe grafów (5,5,42) | 0,494 ± 0,004 |
| kawałki 39-wierzchołkowe | 0,518 ± 0,004 |
| kawałki 36-wierzchołkowe | 0,517 ± 0,004 |
| kawałki 30-wierzchołkowe | 0,531 ± 0,004 (jak losowe) |
| inne rodziny na granicy (`zr.py`) | (4,4) 0,333; (3,6) 0,371; (4,5) 0,478 (próbka z pełnego katalogu); (4,6) 0,491 |
Wyżarzanie nie znalazło grafu (5,5,39): zostawało 21–34 jednokolorowych K5.

## Co **nie** rządzi prawem (wykluczone kontrolą)
- Sam brak K5: grafy bez K5 na 30 i 36 wierzchołkach mają widmo jak losowe.
- Stopnie, regularność i gęstość: losowe grafy o identycznych stopniach i grafy regularne mają widmo jak losowe.
- Zegar z losowymi błędami: już 2% losowych zmian przywraca widmo losowe (`zr.py`).

## Co rządzi (zgodne z danymi)
1. **Ekstremalność:** prawo pojawia się tylko u grafów na samej granicy n = R − 1, we wszystkich sprawdzonych rodzinach. W rodzinach z pełnym katalogiem, (3,7) i próbka (4,5), dotyczy całego katalogu.
2. **Globalność i kruchość:** usunięcie 1 wierzchołka podnosi ⟨r⟩ z 0,457 do 0,494, a usunięcie 3 daje już prawie losowe 0,518. To nie jest cecha lokalnych kawałków, tylko całości.
3. **Sektory (przybliżona symetria):** model m niezależnych sektorów daje 1 → 0,525, 2 → 0,422, 3 → 0,401. Grafy z inwolucją: 0,413 ≈ 2 sektory (dokładnie). Bez symetrii: 0,482, czyli „półtora” sektora, prawie-symetria.

## Hipotezy o grafach nieznanych (do sprawdzenia, nie dowody)
- H1: każdy graf (5,5,42), także ewentualny 657., ma ⟨r⟩ wyraźnie poniżej 0,53. Za tym przemawia to, że w pełnych katalogach (3,7) i (4,5) dotyczy to wszystkich grafów.
- H2: gdyby istniał graf (5,5,43), byłby ekstremalny i również miałby ⟨r⟩ < 0,5.
- H3: prawo wynika z przybliżonej globalnej symetrii (prawie-automorfizmu), która dzieli widmo na sektory. Test: szukać prawie-inwolucji w grafach bez symetrii i porównać z losowymi.

## Krzywa ściskania: pełna rodzina (3,5), wszystkie grafy dla każdego n (`e35r.py`)
| n | grafów | ⟨r⟩ grafów (3,5,n) | losowe o tych samych stopniach | różnica |
|---|---|---|---|---|
| 7 | 71 | 0,359 | 0,411 | 0,05 |
| 8 | 179 | 0,401 | 0,465 | 0,06 |
| 9 | 290 | 0,436 | 0,481 | 0,05 |
| 10 | 313 | 0,420 | 0,514 | 0,09 |
| 11 | 105 | 0,412 | 0,507 | 0,10 |
| 12 | 12 | 0,259 | 0,481 | 0,22 |
| 13 = R−1 | 1 | **0,011** | 0,583 | 0,57 |
Porządek widma rośnie gwałtownie, gdy n zbliża się do R − 1 = 13. Na samej granicy jedyny graf to cyrkulant (Paley 13) z niemal całkowicie zdegenerowanym widmem.
Przy małym n poziom odniesienia też jest niski (mało wartości własnych), dlatego porównujemy różnice.
To jest liczbowa postać tezy „ściskanie daje porządek”: odstęp od losowości jest mały w środku rodziny i eksploduje przy granicy.

## Krzywe ściskania dla trzech rodzin (próbki z wyżarzania, `sast.c`, `krzywe.py`)
Różnica = ⟨r⟩ losowych o tych samych stopniach − ⟨r⟩ grafów (s,t), według x = n/(R−1). Po 40 grafów na każde n.
| x | (3,5) | (3,6) | (4,4) |
|---|---|---|---|
| ≈0,6 | −0,04 | +0,02 | −0,03 |
| ≈0,7 | −0,03 | +0,02 | −0,03 |
| ≈0,77 | +0,07 | +0,05 | 0,00 |
| ≈0,85 | +0,03 | +0,04 | +0,03 |
| ≈0,9 | +0,21 | +0,02 / +0,06 | +0,02 |
| ≈0,94 | – | +0,06 | **+0,32** |
| 1,0 | **+0,48** | +0,09 | +0,19 |
Kalibracja na (3,5): przy x ≥ 0,9 próbki z wyżarzania zgadzają się z pełnym wyliczeniem (0,21 wobec 0,22 i 0,48 wobec 0,57). Przy małych n rozrzut jest duży.
Wspólny kształt we wszystkich rodzinach: płasko (chaos) mniej więcej do x ≈ 0,85, potem gwałtowny wzrost porządku przy x ≥ 0,9. Wielkość skoku zależy od rodziny, więc to nie jest jedna uniwersalna krzywa.

## (5,5), n = 42: ściskanie liczbą jednokolorowych K5 (wyżarzanie)
| jednokolorowych K5 (średnio) | ⟨r⟩ | losowe o tych samych stopniach |
|---|---|---|
| 1653 | 0,534 | 0,532 |
| 992 | 0,536 | 0,521 |
| 398 | 0,528 | 0,525 |
| 200 | 0,525 | 0,542 |
| 100 (najlepsze, co znalazło wyżarzanie) | 0,527 | 0,522 |
| **0 (znane grafy)** | **0,457** | 0,530 |
Kolorowania prawie dobre (100 złych K5 na 850 668 piątek) są dalej całkowicie chaotyczne. Porządek pojawia się dopiero przy prawdziwych rozwiązaniach.
Wygląda to na skok (przejście „pierwszego rodzaju”): rozwiązania leżą w innej, uporządkowanej fazie niż kolorowania prawie dobre. To zgodne z tym, że wyżarzanie nie umie dojść do 0. Utyka w fazie chaotycznej.
Wniosek praktyczny (hipoteza): szukając grafu na 43, trzeba szukać w fazie uporządkowanej (przybliżona symetria), a nie schodzić lokalnie z chaosu.

## Funkcja podziału Ramseya i jej zera (R(3,3), dokładnie, wszystkie kolorowania)
Z_n(x) = Σ_m N_m x^m, gdzie N_m to liczba kolorowań K_n z dokładnie m jednokolorowymi trójkątami. R(3,3) = 6 ⇔ N_0 znika przy n = 6.
| n | N_0 | najbliższe zero Z_n |
|---|---|---|
| 3 | 6 | 3,000 |
| 4 | 18 | 1,000 |
| 5 | 12 | **0,049** |
| 6 = R | 0 | **0** (zero podwójne, bo minimum Goodmana to 2) |
| 7 | 0 | 0 (zero poczwórne, minimum Goodmana 4) |
Zero idzie do punktu 0 w miarę zbliżania się do R, tak jak zera Lee–Yanga do osi rzeczywistej przy przejściu fazowym.
Przy n = 5 najbliższe zero ≈ −N_0/N_1 = −12/260. Na granicy „stan podstawowy” (kolorowania idealne) staje się rzadki w porównaniu z kolorowaniami z jednym złym trójkątem.
Pozostałe zera nie leżą na jednym okręgu (|x| od 0,8 do 2,5), więc nie ma tu prostej wersji twierdzenia o okręgu.

## Ostrość zamarzania w 7 rodzinach (usuwanie wierzchołków z grafów na granicy)
Miara ostrości: jaka część porządku z pełnego grafu pojawia się w ostatnich 10% wierzchołków.
| rodzina | n | R | część porządku w ostatnich 10% |
|---|---|---|---|
| (3,7) | 22 | 23 | 0,36 |
| (3,6) | 17 | 18 | 0,42 |
| (4,5) | 24 | 25 | 0,56 |
| (3,9) | 35 | 36 | 0,59 |
| (4,6) | 35 | 36–40 | 0,79 |
| (5,5) | 42 | 43–46 | 0,79 |
| (4,4), Paley 17 | 17 | 18 | nie monotoniczne: usunięcie wierzchołka z grafu o pełnej symetrii najpierw zwiększa porządek |
Trend: im większe R, tym ostrzejsze zamarzanie. Wyjątkiem jest para (3,6)/(3,7). W fizyce odpowiada to wyostrzaniu przejścia ze wzrostem układu (skalowanie skończonych rozmiarów).
Obie otwarte rodziny, (4,6) i (5,5), zamarzają najostrzej. Hipoteza: ostrość przejścia jest jedną z przyczyn ich trudności obliczeniowej. Próbki są małe ((4,6) to 37 grafów), więc to wstępne.

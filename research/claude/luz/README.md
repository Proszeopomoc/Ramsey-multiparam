# Luz = rekonfiguracja dobrych kolorowań (M. Machura + GPT, sprawdził i policzył Claude, 29.12.2026)

Przebieg Actions 52602132993 (`luz.c`, workflow `luz`), wyniki w `wyniki/luz_actions.txt`, wykres `wyniki/luz.png`.

**Liczby GPT dla (5,5,42) potwierdzone co do jednej:** L1 średnio 6,220 (0,722% krawędzi), rozkład 2:4 3:8 4:12 5:24
6:136 7:128 8:16; pary cz+nb 2837 (GPT: 2836 — różnica jednej pary, do wyjaśnienia), w tym twarda+miękka 136, twarda+twarda 0;
po usunięciu 1 wierzchołka 11,432, 2 wierzchołków 16,910.

**Wszystkie rodziny przy n = R−1:** kryształy (3,5), (3,9), (4,4): L1 = 0; szkła (3,6) 3,71, (3,7) 6,44, (4,5) 9,08 (próbka
20000), (3,8) 7,59 (próbka 20000), (4,6) 4,16 (37 znanych), (5,5) 6,22; (3,4,8) 3,67.

**Twierdzenia (Lean, CI zielone):**
- `Luz.lean` — `miekka_zawezenie`: dołożenie wierzchołków nigdy nie odblokowuje krawędzi; `licz_luz_wierzcholek`:
  L1(G_{n+1}) ≤ L1(G_n) + n (pomysł GPT, dowód Claude).
- `DwieTwarde.lean` — `dwie_twarde`: dwie twarde krawędzie przeciwnych kolorów nigdy nie dają dobrego przełożenia
  podwójnego (w danych 0 takich par we wszystkich 12 rodzinach; GPT zauważył to dla (5,5,42), tu dowód ogólny).

**H-luz (wymiana kolorów w pętli naprzemiennej, zachowuje stopnie):** kryształy 0 (zgodnie z hipotezą), ale szkła też
rzadko: (5,5,42) średnio 0,10 (296/328 grafów bez żadnej), (4,6) 0, (4,5) 0,37, (3,8) 0,32. Luz szkieł pochodzi więc
głównie z pojedynczych krawędzi miękkich, nie z pętli długości 4. Hipoteza w wersji „pętle niosą luz”: negatywna.

**Utrata luzu (5,5):** 40 → 41 → 42: 16,91 → 11,43 → 6,22 (warstwy 40, 41 to podgrafy znanych 42 — populacja
obciążona; ekstrapolacja ≈ 1 przy 43 nie jest dowodem). Uwaga: (4,4,16) ma L1 = 0, a jednak rozszerza się do 17 —
zerowy luz nie wyklucza rozszerzenia.

## Czy zerowy luz = „kryształek”? (pomysł M. Machury), `symetria.py`, przebieg Actions 52609183365
Na poziomie rodzin (n = R−1): kryształy ⇔ L1 = 0 w 10/10 rodzin. Na poziomie pojedynczych grafów w rodzinach szklanych:
- (3,7,22): 4 grafy z L1 = 0 mają średnio log2|Aut| = 2,70 i 5,25 orbit; pozostałe 187: 0,29 i 19,22 — silnie za hipotezą;
- (4,5,24), cały katalog 352 366: 104 grafy z L1 = 0: log2|Aut| 0,55, orbit 19,40 vs 23,63 — w tę samą
  stronę, ale ok. 2/3 grafów z L1 = 0 ma trywialną grupę automorfizmów; prawdopodobieństwo L1 = 0 rośnie z |Aut|
  (≈0,01% przy |Aut| = 1, kilka–kilkadziesiąt % przy |Aut| ≥ 3);
- przeciwny trend też istnieje: najbardziej symetryczne grafy (3,6,16) i (4,5,24) mają największy luz (L1 = 20–24);
- (5,5,42): brak grafów z L1 = 0; Spearman(L1, log|Aut|) = −0,35 (słaby).
- (3,8,27), cały katalog 477 142: 289 grafów z L1 = 0; udział L1 = 0 przy |Aut| = 2 to 1,2%, przy |Aut| = 1 tylko 0,1%
  (12× więcej), ale ok. 90% grafów z L1 = 0 nie ma żadnej symetrii.
Wniosek: symetria zwiększa szansę zamrożenia (3,7: silnie; 4,5 i 3,8: kilka–kilkanaście razy), ale luz nie jest funkcją
samej symetrii.

## Odległość do innego dobrego kolorowania ρ (teza GPT: L1 = 0 ⇒ L2 = L3 = 0, więc ρ ∈ {1, 4, 5, …}), `rho.c`
Dowód GPT dla L2 i L3 sprawdzony: poprawny (L2: nasze `DwieTwarde.lean`; L3: przy dwóch krawędziach jednego koloru A, B
i jednej C drugiego świadek K_A musi zawierać C, a świadek K_C musi zawierać A lub B — wtedy para A, C daje tę samą
sprzeczność co w DwieTwarde). Pomiar siłowy (lokalnie; workflow `rho` powtarza na Actions):
(3,3,5) pięciokąt: L1 = L2 = L3 = 0, L4 = 5 (ρ = 4, przykład GPT); (3,5,13): L1..L7 = 0 (ρ ≥ 8); P17 (4,4,17): L1..L6 = 0
(ρ ≥ 7). Granica 4 jest więc osiągana tylko w najmniejszym krysztale; większe kryształy są dalej od sąsiadów.

## Eskalacja (pomysł M. Machury), `eskalacja.c`, przebieg Actions 52631254663
Eskalacja krawędzi = najmniejsza liczba DODATKOWYCH zmian po wymuszonej zmianie tej krawędzi (dokładne przeszukiwanie naprawy).
- kryształy: (3,3,5) wszystkie 3 (łącznie 4 zmiany); (3,5,13) wszystkie 7 (łącznie 8, czyli ρ = 8 dokładnie); P17 > 9 (ρ ≥ 11);
  (4,4,16) 3 / 7 / > 9 (łącznie 4 / 8). **Wszystkie znalezione łączne zmiany w kryształach są parzyste.**
- (5,5,42), wszystkie 328: 0:2040 1:136 2:72 3:640 4:1120 5:800 >5:277600 (98,3%); parzystych 1576, nieparzystych 3232.
- szkła: (3,4) 0–4, (3,6,17) 0–6 i >6, (3,7) 0–5 i >5 (90,6% > 5), (4,5) próbka 2000: 88,6% > 5, (4,6) 97,3% > 5;
  parzystość mieszana (np. (4,5): 27 233 parzystych, 35 820 nieparzystych).
**Wyjaśnienie parzystości (twierdzenie, dowód prosty):** w rodzinie o zerowym ładunku każde dobre kolorowanie na R−1
wierzchołkach jest regularne o tym samym stopniu (Lean: zerowy ładunek wymusza regularność). Dwa dobre kolorowania mają więc
w każdym wierzchołku tyle samo krawędzi zmienionych z czerwonej na niebieską, co z niebieskiej na czerwoną ⇒ różnica jest sumą
cykli naprzemiennych ⇒ odległość jest parzysta i ≥ 4. To drugi, niezależny dowód luki GPT (brak odległości 2 i 3) w przypadku
zerowego ładunku, i wyjaśnienie, dlaczego kryształy zmieniają się tylko „parami”.
**Lean:** `Parzystosc.lean` (`odleglosc_parzysta`, CI zielone): kolorowania o tych samych stopniach czerwonych różnią się na
parzystej liczbie krawędzi. Łańcuch do „odległość ≥ 4 przy zerowym ładunku” (regularność z okna stopni + `ZeroLadunek` +
`DwieTwarde` + parzystość) jest opisany w komentarzu modułu; jego złożenie w jedno twierdzenie Lean jest jeszcze do zrobienia.

## Kryształ wewnątrz szkła (30.12.2026, `wewnetrzny.py`, workflow `wewnetrzny.yml`)

Dla każdej z 282 408 krawędzi wszystkich 328 klas (5,5,42): x = rozmiar wspólnego sąsiedztwa w kolorze krawędzi (graf (3,5)),
eskalacja liczona dokładnie do 5. Wyniki: `wyniki/wewnetrzny_actions.txt`.

| x | krawędzi | miękkich | eskalacja > 5 |
|---|---|---|---|
| 6 | 524 | 81,7% | 18,3% |
| 7 | 15 670 | 1,5% | 94,8% |
| 8 | 91 164 | 1,1% | 96,6% |
| 9 | 67 088 | 0,29% | 99,7% |
| 10 | 47 578 | 0,34% | 99,5% |
| 11 | 23 618 | 0 | 100% |
| 12 (wszystkie 12 klas (3,5,12)) | 30 694 | 0 | 100% |
| 13 (kryształ C13(1,5)) | 6 072 | 0 | 100% |

**Pomiar:** każda krawędź, której wspólne sąsiedztwo w jej kolorze ma ≥ 11 wierzchołków, jest twarda i nie da się jej naprawić
za ≤ 5 dodatkowych zmian (66 384 krawędzi, bez wyjątku). Ruch (miękkie krawędzie) żyje tylko tam, gdzie wnętrze jest małe (x ≤ 10).
**Udowodnialne od razu:** x w kolorze przeciwnym ≥ 14 ⇒ twarda (po zmianie to sąsiedztwo musiałoby być grafem (3,5), a R(3,5)=14).
**Hipoteza (nie dowód):** x ≥ 11 w kolorze krawędzi ⇒ twarda w każdym dobrym kolorowaniu K42; w danych przeciwne sąsiedztwo
ma wtedy 9–15 wierzchołków i zawsze zawiera trójkąt w swoim kolorze. Łączy się z `Krawedzie114` (≥ 114 krawędzi z x ≥ 10 w hipotetycznym K43).

## Wyspy katalogu (30.12.2026, `wyspy.py`, workflow `wyspy.yml`, wyniki `wyniki/wyspy_actions.txt`)

- Nakładanie na K41 (wspólny indukowany podgraf na 41 wierzchołkach, z dokładnością do zamiany kolorów): 1269 krawędzi,
  składowe **280 i 48** — niezależne potwierdzenie wyniku Pangarića (Preprints.org 202611.1095, listopad 2026).
- Przejścia przez jedną miękką krawędź: wszystkie 2040 prowadzą do innej klasy katalogu (0 nowych grafów, 0 pętli),
  988 par klas, **6 składowych: 128, 96, 48, 40, 12, 4** (wszystkie podzielne przez 4). Żadne przejście nie łączy wysp.
  Wyspa 48 = dokładnie jedna składowa przejść; wyspa 280 = 128 + 96 + 40 + 12 + 4.
- Wyspa 48: luz L1 = 6 w każdej klasie, |Aut| ∈ {1 (16 klas), 2 (32 klasy)}. Wyspa 280: L1 od 2 do 8, |Aut| ∈ {1 (196), 2 (84)}.
- **Hipoteza do sprawdzenia:** każda składowa przejść to „hiperkostka” niezależnych (rozłącznych, przemiennych) miękkich
  krawędzi modulo automorfizmy; wtedy katalog = 6 zarodków × kostki.

## Sześć zarodków (30.12.2026, `zarodki_kostek.py`, wyniki `wyniki/zarodki_actions.txt`)

Kostka grafu = wszystkie klasy osiągane przez przełączenie naraz dowolnego dobrego podzbioru jego miękkich krawędzi.
**Pomiar:** każdą z 6 składowych przejść pokrywa kostka jednego grafu (zarodka):

| składowa | L1 zarodka | dobrych podzbiorów | klas w kostce |
|---|---|---|---|
| 128 | 7 | 128 = 2^7 (pełna kostka, wszystkie wierzchołki kostki nieizomorficzne) | 128 |
| 96 | 8 | 112 z 256 | 96 |
| 48 (wyspa 48) | 6 | 64 = 2^6 | 48 |
| 40 | 6 | 40 z 64 | 40 |
| 12 | 4 | 12 z 16 | 12 |
| 4 | 2 | 4 = 2^2 | 4 |

Znany katalog 656 = 2 (dopełnienia) × 6 kostek: każda klasa różni się od swojego zarodka tylko na ≤ 8 miękkich krawędziach zarodka.
**Przeformułowanie (nie dowód):** pełność katalogu ⇔ każde dobre kolorowanie K42 leży w kostce jednego z tych 6 zarodków.
Nie znalazłem tego opisu w literaturze (Pangarić 2026 opisuje kwadraty przemiennych zmian w nakładaniu K38 — to cień tej
struktury); brak w literaturze nie dowodzi nowości.

## Kostki dla każdego n i kontrola (4,5,24), (3,8,27) (30.12.2026, `kostki.py`, `kostki.yml`, `kostki_n.yml`)

Pełna tabela: `wyniki/kostki_n_actions.txt`. Najważniejsze (pomiar):
- (3,4), (3,5), (3,6) dla każdego n aż do R−1: **jedna składowa** przejść (cały katalog to jedna „ciecz”, nawet 275 086 grafów (3,6,13)).
- (4,4): 1 składowa do n = 11, potem 2, 3, 2, 7, 2 (izolowane), 1 przy n = 12…17 (R = 18): rozpad od R−6.
- Pełne katalogi brzegowe z ładunkiem ≥ 2 rozpadają się na wiele nieregularnych składowych: (3,7,22) 9, (3,8,27) 3237
  (największa 386 346), **(4,5,24) — ładunek 7, znane R — 1899 składowych, największa 89 370, NWD 1, pełne kostki 18%**.
- Znany (5,5,42): 6 składowych, wszystkie podzielne przez 4, 91% klas to pełne kostki.

**Ocena:** 2^7 ↔ c = 7 **nie przetrwało kontroli** ((4,5,24) ma ten sam ładunek i nie ma kostek). Rozpad na składowe nie rozpoznaje R
((3,6) nie rozpada się wcale, (4,4) od R−6). Ekstrapolacja średniego luzu do zera to stara metoda miękkich krawędzi (audyt 29.12).
Kontrast, który zostaje (bez wniosku): pełne katalogi brzegowe są rozbite na setki–tysiące nieregularnych kawałków, a znany
katalog (5,5,42) to 6 regularnych kostek. Albo (5,5,42) jest naprawdę inne, albo poszukiwania lokalne znalazły tylko regularne
kawałki — tych dwóch możliwości te dane nie rozróżniają.

## Wybielanie: skąd kostki (30.12.2026, `wybielanie.c`, workflow `wybielanie.yml`, wyniki `wyniki/wybielanie_actions.txt`)

Narzędzie z fizyki problemów CSP (whitening: Parisi 2002, Maneva–Mossel–Wainwright 2007, Zdeborová 2008; model losowych
podkostek: Mora–Zdeborová 2007). Krawędź dostaje gwiazdkę, gdy żaden zakazany zbiór bez gwiazdek nie wymusza jej koloru;
powtarzamy do punktu stałego („rdzeń”). Rdzeń jest stały wzdłuż zmian pojedynczych krawędzi, więc cała składowa ma jeden rdzeń.

**Skąd kostki (pomiar):** w (5,5,42) liczba gwiazdek = wymiar kostki składowej: 4 klasy z 2 gwiazdkami (składowa 4),
12 z 4 (składowa 12), 88 z 6 (składowe 48 + 40), 128 z 7 (składowa 128), 96 z 8 (składowa 96). Kostka = zamrożony klaster:
99,2% krawędzi zamrożonych, wolne są tylko gwiazdki.

**Ciecz i zamrożenie w pełnych katalogach (pomiar):**
- (3,4), (3,5), (3,6), (4,4) dla każdego n poniżej brzegu: 100% grafów ma rdzeń trywialny (wybielanie uwalnia wszystkie krawędzie) —
  „ciecz”, kostek brak; pierwsze zamrożone klastry w (4,4) od n = 12 (8 grafów z 1 449 166).
- Brzeg n = R−1, ładunek 0 lub kryształ: (3,5,13), (4,4,17), (3,9,35) — 100% zamrożone.
- Brzeg n = R−1, pełne katalogi z ładunkiem ≥ 1: (3,4,8) 100% ciecz, (3,6,17) 100%, (3,7,22) 93,7%, (3,8,27) 95,7%,
  **(4,5,24) — ładunek 7, znane R — 92,7% ciecz**; reszta to małe zamrożone klastry.
- Katalogi znalezione wyszukiwaniem: **(5,5,42) — 0% cieczy**, (4,6,35some) — 0% cieczy.

**Poprawka wcześniejszego wniosku:** porównanie „6 składowych vs 1899” było złe — (4,5,24) to w ~93% ciecz plus zamrożone wysepki;
(5,5,42) to same zamrożone wysepki. Porównywać trzeba zamrożoną część z zamrożoną częścią.

**Anomalia (bez wniosku):** każdy pełny katalog brzegowy z ładunkiem ≥ 2 jest w > 90% cieczą, a znany (5,5,42) (ładunek 7, jeśli R = 43)
nie ma cieczy wcale. Możliwości: (a) (5,5,42) jest naprawdę całkiem zamrożone, inaczej niż wszystkie znane rodziny; (b) w katalogu
brakuje grafów-cieczy (wyszukiwania zaczynały od zamrożonego klastra Exoo, a zmiany pojedynczych krawędzi nie wychodzą z klastra);
(c) R nie rozstrzyga sprawy: przy R−2 pełne katalogi też są w 100% cieczą, więc brak cieczy jest anomalią niezależnie od R. Za (a) przemawia to, że w losowych CSP algorytmy lokalne najłatwiej znajdują właśnie rozwiązania niezamrożone; za (b) przemawiało, że część wyszukiwań startowała ze znanych grafów — **poprawka:** McKay–Radziszowski 1997 użyli też wyżarzania z losowych startów (5812 grafów) i tabu, wszystkie dały tylko znane grafy; brakujący graf musiałby być rzadko osiągany przez losowe metody (np. duża grupa automorfizmów). Ten sam brak cieczy ma częściowy katalog (4,6,35), też znaleziony wyszukiwaniem, co pasuje do (b), ale niczego nie dowodzi.

## Czy wyszukiwanie preferuje wodę? (30.12.2026, `szukaj.c`, `ciecz_czy_lod.py`, workflow `ciecz_lod.yml`, wyniki `wyniki/ciecz_lod_actions.txt`)

Wyżarzanie z losowych startów (zmiana jednej krawędzi), 45 min na zadanie, porównanie z pełnymi katalogami.
„Oczekiwany” = udział lodu wśród kolorowań z etykietami (waga n!/|Aut|), czyli przy losowaniu równomiernym.

| rodzina | T | trafień | lód w trafieniach | oczekiwany | stosunek |
|---|---|---|---|---|---|
| (3,7,22) | 0,3 | 31 972 | 3,4% | 2,7% | 1,26 |
| (3,7,22) | 0,2 | 1 240 791 | 6,2% | 2,7% | 2,28 |
| (4,5,24) | 0,3 | 31 739 | 16,2% | 7,1% | 2,27 |
| (4,5,24) | 0,2 | 52 597 | 37,7% | 7,1% | 5,29 |

**Pomiar:** wyżarzanie nie omija lodu — trafia w niego 1,3–5,3 razy częściej niż wynika z jego udziału (tym częściej, im niższa
temperatura); mimo to woda to 62–97% trafień. W (3,7,22) znaleziono wszystkie 191 klas, w tym wszystkie 12 klas lodu; 0 grafów spoza katalogu.
**Poprawka:** wcześniejsze zdanie „algorytmy lokalne najłatwiej znajdują wodę” jest dla tych rodzin fałszywe.
**Wniosek (warunkowy):** gdyby w (5,5,42) była woda o udziale podobnym do (4,5,24), losowe wyszukiwanie tego typu dawałoby ją
w większości trafień; McKay–Radziszowski mieli 5812 grafów z losowych startów i ani jednej wody. To wzmacnia hipotezę (a),
o ile ich metoda (budowa wierzchołek po wierzchołku od 30, tabu) zachowuje się podobnie, czego nie sprawdziliśmy. Zostaje
ślepy punkt: woda o bardzo małej wadze (np. grafy o dużej grupie automorfizmów) albo nieosiągalna przez budowę wierzchołek po wierzchołku.

## Kalibracja fazowego testu pełności (30.12.2026, `kalibracja_faz.py`, wyniki `wyniki/kalibracja_faz_actions.txt`)

Czy lód łączy się z wodą przez wymianę wierzchołka (wspólny indukowany podgraf na n−1 wierzchołkach)? Pomiar:

| rodzina | lód | lód z wodnym sąsiadem w 1 kroku | lód w składowych czysto lodowych |
|---|---|---|---|
| (4,4,12), (4,4,13), (4,4,14) | 8, 21, 40 | 8, 20, 40 | 0, 1, 0 |
| (4,4,15) = R−3 | 58 | 20 | 14 (24%) |
| (3,7,22) = R−1 | 12 | 0 | 12 (100%) |
| (3,8,27) = R−1 | 20 695 | 348 | 19 092 (92%) |
| (4,5,24) = R−1 | 25 775 | 459 | 24 708 (96%) |
| (5,5,42) znany, (4,6,35) częściowy | 328, 37 | 0 | 100% |

Daleko od brzegu lód przylega do wody; na brzegu R−1 lód jest w 92–100% odcięty od wody. Katalog budowany z lodu tylko
usuwaniem/dobudowywaniem wierzchołków (metody 1 i 4 McKaya–Radziszowskiego) dałby więc same lody — tak jak znany (5,5,42).
To tłumaczy te dwie metody; metody z losowych startów (wyżarzanie, tabu) zostają silnym argumentem za (a).

## Pokrycie klas przez wyżarzanie (30.12.2026, `pokrycie.py`, wyniki `wyniki/pokrycie_actions.txt`)

„Znalezione wszystkie 191 klas (3,7,22)” to nie przypadek: przy 8298 trafieniach losowanie równomierne po kolorowaniach z etykietami
przewiduje 190,9 różnych klas, a wyszło 191; (4,5,24): 8376 różnych przy oczekiwanych 8509,7. Niezależna kontrola (itertools, inny kod)
100 losowych znalezionych grafów w każdej rodzinie: 0 niepoprawnych; 0 grafów spoza katalogów. Najtrudniejsze do znalezienia są grafy o
dużej grupie automorfizmów: jedyny (3,9,35) — 0 trafień w 20 min.

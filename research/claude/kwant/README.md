# Kwantowo, termicznie, magnetycznie (Claude, 29.12.2026), przebieg Actions 52513751586

## A. Stany kwantowe na grafie przełożeń (`kwant_parisi.py`) — ścisłe
Przestrzeń stanów: dobre kolorowania z etykietami; H = −Σ_e X_e ograniczony do dobrych kolorowań, czyli minus macierz
sąsiedztwa grafu przełożeń. Fakty (twierdzenia, nie analogie):
1. H jest blokowo-diagonalny; bloki = skupiska pojedynczych przełożeń. Żaden lokalny człon nie łączy dwóch skupisk:
   to sektory superselekcji. Superpozycja dwóch skupisk ewoluuje bez interferencji między nimi.
2. Dopełnienie (lustro) komutuje z H i przeprowadza blok na blok-lustro, więc stany |S⟩ ± |S̄⟩ mają tę samą energię:
   dokładna degeneracja, której żaden lokalny człon zgodny z symetrią lustra nie rozszczepia.
3. Kryształ izolowany (np. P17): każda krawędź twarda, H = 0 na jego przestrzeni, brak tunelowania.
Zmierzone dla (5,5,42) (iloraz po przenumerowaniach, podział równomierny): energie podstawowe bloków −7, −6.4495, −6,
−5.1358, −2−√2, −2 (każda dwukrotnie: blok i lustro, różnica 0), przerwy 2, 1.035, 2, 1.474, √2, 2.

## B. Nakładanie Parisiego
Najlepsze dopasowanie etykiet, 60 par każdego rodzaju: to samo skupisko q = 0.525 (do 0.998), skupisko-lustro 0.425,
inne skupiska 0.442; kontrola (dwa losowe G(42,1/2)) 0.389. Rozkład dwupoziomowy (stany w skupisku vs między skupiskami),
oba powyżej kontroli. Mała liczba wierzchołków: obraz wstępny.

## C. Histereza (`histereza.c`)
P17 (kryształ): przy |h| ≤ 1 nic się nie zmienia (sztywny); przy |h| ≥ 2 pękają kliki (8–25 złych po zdjęciu pola).
(5,5,42) (szkło): już przy |h| ≈ 0.05–0.55 namagnesowanie się zmienia, a układ zostaje dobrym kolorowaniem (miękki magnes
z histerezą: pozostałość +0.5 / −1.5 przy schodzeniu, −5.5 / −6.5 przy wchodzeniu). Osiągnięto 18 różnych dobrych kolorowań,
**wszystkie w katalogu** (sprawdzone niezależnie: brak K5 w obu kolorach, certyfikat nauty).

## D. Ciepło właściwe (`cieplo.c`, Metropolis, jedno chłodzenie na n)
Maksimum piku C(n): (3,5) przy n = 13 = R−1; (3,6) przy 17 = R−1; (4,4) przy 18 = R. Pik ciepła właściwego wypada na
progu. (5,5): maksimum przy n = 43 (0.594; 42: 0.462; 44: 0.379), ale chłodzenie było za szybkie (⟨E⟩ > 0 już przy 38),
więc to pomiar nierównowagowy i pojedynczy przebieg na n: słaba poszlaka, zgodna z R ∈ {43, 44}.

## E. Krotność Ramseya na progu (`krotnosc.c`)
Najmniejsza znaleziona liczba jednobarwnych klik dla n = R: (3,3) 2 (= wartość dokładna z wzoru Goodmana), (3,4) 1, (3,8) 2,
(3,5) 4, (3,6) 2, (3,7) 2, (4,4) 9, (4,5) 2. Szkła „chybiają” o 1–2 kliki, kryształy o więcej (4, 9).
(3,8) 2. (5,5): przy n = 43 najlepsze znalezione 122, przy 44: 164 (10 i 6 prób, limit 2·10⁶ kroków). Przeszukiwanie
nie znajduje nawet kolorowań bez złych klik przy 42 (symulacje/README), więc te liczby są dalekie od minimum i nic nie mówią;
ścisłe ograniczenie z dołu daje tylko twierdzenie warunkowe w energia/README.md (≥ 2 przy pełnym katalogu).

## Uwagi GPT (29.12.2026) — sprawdzone
**1. Symetria chiralna (podkratowa, jak w grafenie)** — teza GPT, sprawdzona `chiralna.py`. Każde przełożenie zmienia liczbę
czerwonych krawędzi o ±1, więc graf przełożeń jest dwudzielny i widmo H = −A każdego bloku jest symetryczne E ↔ −E
(standardowy fakt o grafach dwudzielnych). Potwierdzone: najwyższe poziomy bloków to +7, +6.4495, +6, +5.1358, 2+√2, +2.
Przewidywane wymuszone stany zerowe (≥ |N_parz − N_nieparz|): **negatywne** — każdy blok jest dokładnie zrównoważony,
zarówno w klasach (64/64, 48/48, 24/24, 20/20, 6/6, 2/2), jak i w kolorowaniach etykietowanych (różnica 0). Iloraz ma
jednak zera (0, 12, 14, 0, 2, 2 w kolejnych blokach) — nie są one wymuszone parzystością; ich źródło otwarte.
Dokładna równowaga parzystości w każdym bloku sama jest ciekawa (ukryta inwolucja zmieniająca parzystość?) — otwarte.
**2. Granica T = ∞** — wzór GPT na ⟨E⟩ i Var(E) (p = 1/512; kowariancja zero dla piątek ze wspólną jedną krawędzią,
wkłady od wspólnej trójki 3p² i czwórki 31p²) sprawdzony ręcznie i liczbowo; nasz licznik `wspolne.h` przy 4·10⁵ losowań
daje 1880.33 ± 0.50 (dokł. 1880.07) i wariancję 100635 (dokł. 100947, −0.3%, w granicy błędu); n = 42, 44 podobnie.
Licznik jest poprawny; to nie mówi nic o piku niskotemperaturowym.

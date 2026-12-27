# Inżynieria wsteczna liczenia dla R(4,5) = 25 (27.12.2026)
Cel: sprawdzić, jak daleko samo liczenie (bez przeszukiwania grafów) schodzi dla (4,5), gdzie wszystko jest znane.

## Dane
- Wszystkie grafy (3,5) wyliczone od zera (`e35.py`, dokładanie wierzchołków i odsiew izomorfizmów). Liczby grafów dla n = 5…13: 13, 32, 71, 179, 290, 313, 105, 12, 1 (zgodne z literaturą).
  Krawędzie [e, E] dla d = 7…13: [3,12], [4,16], [7,17], [10,20], [15,22], [20,24], [26,26].
- (4,4,k): k = 16, 17 dokładnie z katalogu (60 i 68). Dla k ≤ 15 tylko granice ze stopni: stopień ∈ [k−9, 8], bo R(3,4) = 9. Dokładne e(4,4,k) przez SAT/MaxSAT nie skończyły się w kilka minut.

## Test (tożsamość Angeltveita–McKaya, dla każdego n)
Σ_v [e(F_v⁻) − e(F_v⁺) − ½d(n−2d)] = 0, gdzie F_v⁺ ∈ R(3,5,d) i F_v⁻ ∈ R(4,4,n−1−d).
Wynik: z tymi danymi liczenie krawędzi dopuszcza każde n do **28**. Przy n = 28 przedział dla d = 10, 11 jest już ściśnięty, ale nie pusty.

## Drabina dla (4,5)
| metoda | granica |
|---|---|
| wzór dodawania R(3,5)+R(4,4)−1 | 31 |
| liczenie krawędzi z naszymi danymi | 28 |
| programowanie liniowe McKay–Radziszowski (1991) | 27 |
| przeszukiwanie komputerowe (1995) | **25 (dokładnie)** |
Zostaje luka 2 między najlepszym liczeniem a prawdą. Następny krok: dokładne e(4,4,k) dla k = 11…15, żeby zobaczyć, czy same krawędzie dają 27 czy mniej.

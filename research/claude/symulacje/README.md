# Symulacje (Claude, 29.12.2026), przebieg Actions 52485195678

## 1. Trudność znalezienia (przeszukiwanie z zakazem od losowego startu), `wyzarzanie.c`

Mediana kroków do dobrego kolorowania (wszystkie próby udane):

| rodzina | R−6 … R−1 (mediany) | skok na ostatniej warstwie (R−1 / R−2) |
|---|---|---|
| (3,5) | 4, 4, 7, 14, 18, 37 | ×2.1 |
| (3,6) | 11, 15, 21, 27, 37, 88 | ×2.4 |
| (4,4) | 8, 16, 19, 76, 234, 1005 | ×4.3 |
| (3,7) | 30, 38, 52, 75, 106, 335 | ×3.2 |
| (3,8) | 64, 103, 131, 131, 265, 810 | ×3.1 |
| (4,5) | 32, 50, 48, 96, 283, 14675 | ×52 |
| (5,5) | n=37: 244 685 (8/8); 38: 960 921 (8/8); 39: 1 230 425 (5/8); 40: 2 840 437 (2/8); 41: 2 778 267 (1/8); **42: 0/8** | ściana przed brzegiem |

## 2. Energia dołożonego atomu, `atom43.c` + `atom_run.sh`

Najmniejsza liczba złych klik przez nowy wierzchołek (górne oszacowanie minimum; 0 = graf się rozszerza).
Warstwy R−2 (kalibracja): (3,4) 0:4 1:5; (3,5) 0:1 …; (3,6) 0:50 z 2000; (4,4) 0:1 6:1 — rozszerzalne grafy dają 0, zgodnie z oczekiwaniem.
Brzegi R−1 (najmniejsza / średnia): (3,4) 1 / 1.67; (3,5) 4 / 4; (3,6) 3 / 3.86; (3,7) 2 / 4.87; (3,8) 3 / 4.86;
(3,9) 8 / 8; (4,4) 12 / 12; (4,5) 3 / 7.58; (4,6)* 15 / 17.0; **(5,5)* 2 / 27.3** (rozkład 2 … 38).

- Kryształy są „daleko od rozszerzenia” (4, 8, 12), szkła „ledwo nie rozszerzają się” (najmniejsze 2–3): kolejna cecha faz.
- (5,5,42): żaden graf nie dał 0 (zgodnie z McKayem–Radziszowskim), dwa grafy dochodzą do 2 złych klik.
- (4,6)*: żaden z 37 znanych grafów na 35 wierzchołkach nie zbliżył się do rozszerzenia (≥ 15).

## 3. Okno liczby krawędzi, `okno.py`

Szerokość okna / C(n,2) maleje płynnie ku brzegowi, np. (3,6): 0.44 (d=8) … 0.114 (d=2), 0.067 (d=1), 0.0147 (brzeg);
(4,4): 0.048 (d=2), 0 (d=1), 0 (brzeg). Brzegi: (3,4) 0.071, (3,5) 0, (3,6) 0.015, (4,4) 0, (3,7) 0.026, (3,8) 0.026,
(3,9) 0, (4,5) 0.058; (5,5)* 0.017 (423–438). Wartość (5,5) mieści się w zakresie brzegów, ale zakresy brzegów i warstw R−2
się nakładają: cecha zgodna z 43, nierozstrzygająca.

## 4. „Światłowód”: kwantowe błądzenie, `kwantowy.py`

Najlepsze przeniesienie sygnału F (kontrola: losowe o tych samych stopniach): (3,5) 0.164 (0.502), (4,4) 0.091 (0.526),
(3,9) 0.287 (0.281), (3,6) 0.523 (0.456), (3,7) 0.501 (0.415), (3,8) 0.352 (0.343), (4,5) 0.409 (0.379), (5,5)* 0.310 (0.264).
Kryształy (3,5) i (4,4) **blokują** przeniesienie (interferencja niszcząca: 3–6 razy słabiej niż kontrola); szkła przenoszą
nieco lepiej niż kontrola. (3,9) jak kontrola. Brak idealnego przeniesienia stanu nigdzie.

### Wyżarzanie (5,5) n = 39–42 (limit 4·10⁶ kroków, 8 prób na n)
Sukcesy 5/8, 2/8, 1/8, **0/8 przy n = 42**, choć przy 42 dobre kolorowania istnieją (katalog). We wszystkich rodzinach o znanym
R metoda znajdowała rozwiązania także na ostatniej warstwie R−1 (100% prób). Dla (5,5) ściana algorytmiczna wypada więc co najmniej
o jedną warstwę przed brzegiem: to obraz „przejścia dynamicznego przed statycznym” z fizyki problemów losowych (rozwiązania
istnieją, ale lokalne szukanie ich nie widzi). Wniosek: ta sonda nie mówi nic o 43, a minimum złych klik znalezione przez to samo
przeszukiwanie przy n = 43 (`kwant/krotnosc.c`) też nie może być traktowane jako krotność Ramseya; ścisłe ≥ 2 daje tylko
twierdzenie warunkowe w `energia/README.md`.

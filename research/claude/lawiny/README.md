# Lawiny pod naciskiem (Claude, 29.12.2026), przebieg Actions 52414920632, `lawiny.c` + `run.sh`

Nacisk: przełożenie losowej krawędzi dobrego kolorowania, trzymanej potem na stałe. Odpowiedź: dynamika w temperaturze zero
(jak w modelu Isinga z polem losowym): przekładamy tylko krawędzie, które ściśle zmniejszają liczbę złych klik, aż do zatrzymania.
Lawina = liczba takich przełożeń. (Wersje 1–2 z samonaprawą/przeszukiwaniem z zakazem okazały się nieprzydatne: utykały.)

| warstwa | krawędzie miękkie (nacisk bez szkody) | szkoda po nacisku (złe kliki) | śr. lawina | najdłuższa |
|---|---|---|---|---|
| (3,5) n=13 brzeg, kryształ | 0% | 11.9 | 0.28 | 1 |
| (3,9) n=35 brzeg, kryształ | 0% | 746.3 | 0.24 | 2 |
| (4,4) n=17 brzeg, kryształ P17 | 0% | 18.0 | **0.00** | 0 |
| (3,6) n=17 brzeg | 1.4% | 23.1 | 0.39 | 2 |
| (3,7) n=22 brzeg, szkło | 2.8% | 52.9 | 0.48 | 3 |
| (3,8) n=27 brzeg, szkło | 2.1% | 113.5 | 0.43 | 5 |
| (4,5) n=24 brzeg, szkło | 3.6% | 33.2 | 0.92 | 6 |
| (4,6)* n=35 | 0.5% | 92.6 | 0.93 | 7 |
| (5,5)* n=42 | 0.7% | 139.5 | **1.27** | 9 |
| (3,5) n=8,9,10,11,12 | 52→10% | 2.9→9.8 | 1.39, 1.24, 1.09, 0.86, 0.61 | 4→2 |
| (3,6) n=12,…,16 | 36→9% | 5.6→16.9 | 1.19, 1.16, 1.09, 0.86, 0.68 | 5→4 |
| (4,4) n=12,…,16 | 34→0% | 7.0→17.4 | 1.19, 1.14, 1.00, 0.81, 0.10 | 4→1 |

Zmierzone:
- Żaden nacisk na krawędź twardą nie kończy się nowym rozwiązaniem: dynamika zawsze utyka w stanie metastabilnym,
  a resztkowa szkoda jest prawie równa początkowej. Brzegi nie „goją się” lokalnie.
- Lawiny maleją płynnie przy zbliżaniu się do brzegu (sztywnienie) i znikają w kryształach: P17 nie odpowiada wcale.
- Szkła mają lawiny dłuższe niż kryształy; najdłuższe ma (5,5,42) (średnio 1.27, do 9 kroków), czyli tyle, ile warstwy
  (3,6) i (4,4) 4–5 wierzchołków przed brzegiem. **Zastrzeżenie:** (5,5) ma znacznie więcej krawędzi (861) niż te warstwy,
  a długość lawiny może rosnąć z rozmiarem; bez normalizacji nie wolno z tego wnosić o odległości od brzegu.
- Rozkład długości lawin w (5,5): 0:2064 1:2047 2:1447 3:629 4:233 5:65 6:27 7:2 8:1 9:2 — zanik szybszy niż potęgowy.

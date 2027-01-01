# Most: małe -> duże liczby Ramseya samą arytmetyką (Claude, 1.01.2027)
`most.py` — rekurencja na przedziałach liczby krawędzi [e(s,t,n), E(s,t,n)]: okno stopni, parzystość, `tozsamosc2` (McKay–Radziszowski 1997),
usuwanie wierzchołka. Bez SAT i katalogów. `most_prawo3.py` — dodatkowo prawo Radziszowskiego–Krehera e(3,k+1,n) >= 6n-13k (i 5n-10k, 3n-5k, n-k).
`przeciek.py` — gdzie most przecieka. Optymalizacja: HiGHS (zmiennoprzecinkowy), wyniki NIE są certyfikowane w Lean.

| (s,t) | prawda | okno+parzystość, od zera | +tożsamość, od zera | +tożsamość, mniejsze liczby znane |
|---|---|---|---|---|
| (3,3) | 6 | 6 | 6 | 6 |
| (3,4) | 9 | 9 | 9 | 9 |
| (3,5) | 14 | 14 | 14 | 14 |
| (4,4) | 18 | 18 | 18 | 18 |
| (3,6) | 18 | 19 | 19 | 19 |
| (3,7) | 23 | 26 | 24 | 24 |
| (3,8) | 28 | 33 | 30 | 30 |
| (3,9) | 36 | 42 | 37 | 37 |
| (4,5) | 25 | 31 | 30 | 30 |
| (5,5) | 43–46 | 62 | 58 | 50 |

Prawo 6n-13k: zgodne ze wszystkimi katalogami (3,k) w repo; dla k <= 4 równe minimum we wszystkich sprawdzonych n; nie poprawia żadnej granicy w tabeli.
Przeciek: przy n=18 dla (3,6) i n=49 dla (5,5) warunki są spełnione z luzem DOKŁADNIE 0 (wszystkie sąsiedztwa skrajne naraz);
rachunek na liczbach krawędzi nie widzi, że takie nasycone układy się nie sklejają. Dla (5,5) McKay–Radziszowski zamknęli n=49 rzędem m=4 (K4).
Poniżej n=49 luz jest dodatni, więc ta postać mostu nie dojdzie do 43 nawet przy dokładnych tabelach (preprint: zapas 14,5 na wierzchołek przy n=43).

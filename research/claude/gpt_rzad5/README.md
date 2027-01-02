# Sprawdzenie pliku GPT „Czy plansza 6 × 6 ma rząd 5?” (2.01.2027)

Źródło: GPT, na podstawie przemyśleń M. Machury i wyników tej pracy. `sprawdz.py` (własny rachunek, sympy).

- Brak sprzeczności z nami: przy R(5,5)=43 blok **5×5 ma rząd 4**, a tabela **6×6** z dolnych granic ma **rząd 5**. To dwie różne plansze.
- Potwierdzone dokładnie: Mw=(0,0,0,0,86-2x,82+y-2z), det M=(x-43)P-Q^2, minor P, obie tabele dla R(5,6)=60 i 61, trzy możliwości dla R(5,6)=59, oba modele całkowite i ich reguły.
- Uzupełnienie: dla R(5,6) od 63 do 74 (poza 62) rząd 5 dla 6×6 jest możliwy także przy R(5,5)=44, 45, 46. Sam rząd 5 nie daje więc 43; daje go dopiero razem z R(5,6)=60 lub 61.
- Nie sprawdzone: część o rozszerzaniu grafu Exoo na 58 wierzchołkach (brak kodu i grafu w repo).

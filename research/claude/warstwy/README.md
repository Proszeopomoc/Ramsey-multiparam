# Skok rzędu 4 → 5 → 6 a limity układów 0/1 (hipoteza M. Machury, 2.01.2027)

1. **Rozkład (Lean, `Warstwy5.lean`).** Przy x=43 tabela 5×5 to iloczyny skalarne wektorów całkowitych (1,0,0,0), (1,1,0,0), (1,2,1,0), (1,3,2,2), (1,4,5,1). Piąty kwadrat ma współczynnik x-43.
   Po zdjęciu pierwszej warstwy (jedynek) zostają limity układów 0/1, czyli R-1. Rząd tabeli = 1 + rząd macierzy limitów.
2. **Skok 5 → 6.** Bez nowego wymiaru R(6,6) = 75+w² <= 100 (w<=5, bo R(4,6)<=40), a wiadomo R(6,6)>=102. Nowy wymiar przy 6 jest więc konieczny (jeśli R(5,5)=43 i tabela jest macierzą Grama).
3. **Nasycenie (pomiar).** W polach o karze 0 największe grafy osiągają wszystkie limity (1, 2, 3 wiersze). W (4,5) i (5,5), obu o karze 7, limity dla 2 i 3 wierszy są osiągane, a nie jest osiągany limit dla 1 wiersza (stopień: 22 zamiast 24).
   Próbka: 101 grafów (4,5,24) i 28 grafów (5,5,42).
4. **Zależność 2R(5,t)=4-11t+8R(3,t)+R(4,t)**, ustalona z t<=5, na znanych DOLNYCH granicach: t=6..9 daje 59; 80; 99,5; 133 wobec 59; 80; 101; 133. Dalej błąd do 7%. Żadna para przedziałów dla t<=15 nie jest sprzeczna.
   Ostrożnie: 43 też jest dolną granicą, więc to własność tabeli dolnych granic, a nie dowód, że R(5,5)=43. Przyczyny nie znamy.
   Przewidywanie do obalenia: przy tych założeniach R(5,8)>=101 wymaga R(4,8)>=62 (znane >=59).

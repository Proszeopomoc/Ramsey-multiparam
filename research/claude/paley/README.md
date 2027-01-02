# Kontrola: chaos i grafy Paleya (wątpliwość M. Machury, 2.01.2027)

1. **Losowe tabele** (`losowe_tabele.py`): ze 103 tabel (3,3)..(4,5) dopuszczonych prostymi regułami i mających dodatnie wymiary 40 (39%) ma całkowite wektory, 47 (46%) ma zero przy 5 w dozwolonym przedziale, 29 (28%) ma obie cechy.
   Własność „43 i całkowite wektory” jest więc dość częsta i nie jest mocnym argumentem za 43.
2. **Chaotyczne grafy (5,5)** (`sa.cpp`, `nasycenie.py`): limit 4 dla 3 wierszy osiągają już na 30 wierzchołkach. Nasycenie trzeciego piętra nie wyróżnia więc grafów na 42. Zwykłe wyżarzanie doszło do 37 (38: nic w 150 s).
3. **Paley:** P5 i P17 to największe grafy dla (3,3) i (4,4) i osiągają limity dla 1, 2 i 3 wierszy. P37 jest ostatnim Paleyem bez K5, daje tylko R(5,5)>=38. P101 daje R(6,6)>=102.
   Nowe wymiary tabeli (3, 4, 6) wypadają tam, gdzie Paley daje najlepszą znaną liczbę, a 5 tam, gdzie nie daje. To trzy przypadki, zbieżność bez dowodu.
4. **Dlaczego wzór Paleya psuje się przy 5** (arytmetyka): graf typu Paleya na q wierzchołkach ma stopień (q-1)/2 i (q-5)/4 wspólnych sąsiadów na krawędzi. Oba limity naraz są osiągnięte tylko gdy R(k-1,k)=2R(k-2,k)+1:
   k=3: 3=2*1+1, k=4: 9=2*4+1, k=5: 25 wobec 29. Przy 5 tabela tego nie pozwala.
5. Znane grafy na 42 nie są typu Paleya: największa wartość własna poza główną 6,3-6,4 (ideał 3,74), 42 różne wartości zamiast 3.
6. **Czy „25 zamiast 29” daje wielkość kary 7? Nie** (`czy_daje_7.py`). Zapas Z idealnego grafu: ujemny w (3,4), (3,6), (4,5) i tam kara jest wymuszona liczbami (co najmniej 1, 1, 2 wobec prawdziwych 1, 2, 7).
   W (5,5) zapas wynosi +96, czyli niedobór działa w drugą stronę: daje luz, a nie karę. Trop wyjaśnia, czemu przy 5 nie ma grafu typu Paleya, ale nie wyjaśnia kary.

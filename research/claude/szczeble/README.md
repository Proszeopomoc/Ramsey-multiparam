# Szczeble kary: kiedy 1 zmienia się na 7 (pytanie M. Machury, punkt wyjścia: parzystość według GPT)

Kara c = c kolejnych rozmiarów n = p+q−1, …, R, które trzeba wykluczyć. `szczeble.py`: co wyklucza każdy rozmiar. `koniec.py`: zapas liczenia na każdym szczeblu.

- (4,5): 7 = 1 parzystość (n=31) + 3 liczenie krawędzi (30, 29, 28) + 3 sklejanie (27, 26, 25).
- Zapas dla n = 31…24: −9,5; −8; −4,5; −2; 1; 3; 5,5; 7. Ujemny = niemożliwe z samego liczenia.
- (5,5): przy n=49 zapas dokładnie 0, liczenie nie zabija żadnego szczebla.
- Wartości e(3,7,20)=44 i e(3,7,21)=51 wpisane z pamięci, wpływają tylko na zapas szczebli n=29 i 28 w (3,8). Pozostałe zakresy z katalogów grafów.

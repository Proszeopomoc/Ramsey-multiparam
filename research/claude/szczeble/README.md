# Szczeble kary: kiedy 1 zmienia się na 7 (pytanie M. Machury, punkt wyjścia: parzystość według GPT)

Kara c = c kolejnych rozmiarów n = p+q−1, …, R, które trzeba wykluczyć. `szczeble.py`: co wyklucza każdy rozmiar. `koniec.py`: zapas liczenia na każdym szczeblu.

- (4,5): 7 = 1 parzystość (n=31) + 3 liczenie krawędzi (30, 29, 28) + 3 sklejanie (27, 26, 25).
- Zapas dla n = 31…24: −9,5; −8; −4,5; −2; 1; 3; 5,5; 7. Ujemny = niemożliwe z samego liczenia.
- (5,5): przy n=49 zapas dokładnie 0, liczenie nie zabija żadnego szczebla.
- Wartości e(3,7,20)=44 i e(3,7,21)=51 wpisane z pamięci, wpływają tylko na zapas szczebli n=29 i 28 w (3,8). Pozostałe zakresy z katalogów grafów.

## Próg sklejania 2% (2.01.2027, pytanie M. Machury o teorię trzech składników; `prog_sklejania.py`)
Zapas względny = największy po stopniach d zapas liczenia krawędzi, podzielony przez C(n-1,2). Same liczby, bez przeglądania grafów.

- W pięciu polach z karą, (3,4), (3,6), (3,7), (3,8), (4,5), jeden próg oddziela wszystko: giną rozmiary z zapasem do 1,99% (4,5; n=25), istnieją od 2,08% (3,6; n=17).
- **Wyjątki:** (3,9) n=35 istnieje przy 0,53%; pola o karze 0 ((3,3), (3,5), (4,4)) istnieją przy 0%. Próg nie jest więc prawem.
- (5,5): n=43 ma 1,68%, n=42 ma 2,20% (istnieje). Przy tym progu R(5,5)=43. To hipoteza, nie dowód.
- Przewidywania do obalenia: R(4,6)=38 (n=38: 1,95%, n=37: 2,30%), R(3,10)=40 (n=40: 1,75%, n=39: 2,49%).
- Mianownik C(n-1,2) był użyty już w `koniec.py`; zapas bezwzględny i zapas/n nie oddzielają pól.
- Uwaga: `zapas/granice_literatura.txt` ma dla 20 i 21 wierzchołków słabsze granice (105, 114); dokładne to 100 i 107. Wcześniejszy wynik M4 >= 1280 używał słabszych, więc pozostaje poprawny.

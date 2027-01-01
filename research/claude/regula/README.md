# Reguła na kary (hipoteza M. Machury: taka reguła istnieje)

| próba | wynik |
|---|---|
| „suma kar minus dwa ostatnie pola” (M. Machura), 4 odczytania (`suma_kar.py`) | najwyżej 4 z 9 – odpada |
| reguła na karę pola z samej planszy, do 10 składników (`szukaj.cpp`) | 24 350 trafia 9 z 9; 3 mieszczą się w znanych granicach do (20,20); R(5,5) = 43, 43, 44 |
| te 3 reguły dalej w wierszu 3 (`daleko.py`) | wszystkie łamią twierdzenie Shearera (1983): A i C od (3,104), B od (3,109) – **obalone jako prawo ogólne** |
| kontrola: jedna znana liczba zmieniona na fałszywą (`kontrola.cpp`) | w 6 z 7 przypadków też są reguły „bez czerwonych pól” (1–993) – samo dopasowanie nie jest dowodem |
| każda plansza osobno, reguła na łączną karę 0,1,1,3,5,8,9,2,10 (M. Machura; `osobno.cpp`), do 10 składników | 5 730 trafia 9 z 9; **0** mieści się w granicach |

Warunki: (1) 9 znanych liczb bez wpisywania, (2) cała plansza do (20,20) w granicach `granice.txt`.
Zakres dotyczy tylko podanych składników i działań (+ − × ÷ z zaokrągleniem w dół) oraz złożeń dwóch części po najwyżej 5 składników.
Nie wyklucza to innych reguł. Żadna liczba R(5,5) z tej tabeli nie jest wynikiem.

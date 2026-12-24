# Silnia, wzrost rodzin Ramseya i nadmiar kombinatoryczny
24.12.2026

## Punkt początkowy — konstrukcja ze zrzutu ekranu
B(s,t)=binom(s+t-2,s-1)=prod_{j=0}^{s-2}(t+j)/(s-1)!.
B(2,t)=t; B(3,t)=t(t+1)/2!; B(4,t)=t(t+1)(t+2)/3!; B(5,t)=t(t+1)(t+2)(t+3)/4!; B(6,t)=t(t+1)(t+2)(t+3)(t+4)/5!.
Dla ustalonego s stopień s-1, liczba czynników s-1, mianownik (s-1)!. Jest to klasyczna górna granica, nie dokładny wzór R. B(s+1,t)/B(s,t)=(s+t-1)/s.

## Hipoteza arytmetyczna
Dokładnie n wystąpień n: sqrt(2*2)=2; 3!+3-3=6; (4!+4!+4!)/4=18; 5!/5+5!/5-5=43 (hipoteza, nie dowód). Wiele innych wyników jest osiągalnych, więc potrzebna niezależna reguła wyboru. Silnia w B wynika z usunięcia kolejności wyboru, nie uzasadnia automatycznie hipotezy 43.

## Nadmiar (termin roboczy)
E(s,t)=B(s,t)-R(s,t)>=0. Nie jest liczbą zbędnych wierzchołków konkretnego grafu. E(2,t)=0. Dla s,t>=3: E(s,t)=E(s-1,t)+E(s,t-1)+delta(s,t), gdzie delta=R(s-1,t)+R(s,t-1)-R(s,t)>=0. Wynika z tożsamości Pascala i klasycznej nierówności Ramseya.
Kontrole: (s,t): B,R,E: (2,2):2,2,0; (3,3):6,6,0; (3,4):10,9,1; (3,5):15,14,1; (3,6):21,18,3; (3,7):28,23,5; (3,8):36,28,8; (3,9):45,36,9; (4,4):20,18,2; (4,5):35,25,10; (5,5):70,43?,27?. Dla 43 delta=7 warunkowo. Poprzedni raport błędnie podał delta(4,5)=7; poprawnie 14+18-25=7; delta(4,4)=9+9-18=0. 

## Plan
1. Wyprowadzić strukturę B, iloczynów, silni i wzrostu bez dopasowania do R.
2. Zbadać niezależne źródła redukcji: stopnie, parzystość, nakładanie klik i zgodność lokalna.
3. Wyprowadzić operator redukcji z s,t, bez użycia znanych R jako danych wejściowych; znane wartości tylko jako kontrole.
4. Testować rodziny asymetryczne i diagonalne, następnie formalizować w Lean 4.
5. Rozróżniać tożsamości, granice, hipotezy i dowody. Nie traktować 43 jako ustalonego wyniku.

## Status
Gałąź wydzielona z 577b7b78eabc4373de7a56c3c2423fb59a8e09af. Brak nowego dowodu dokładnej wartości, Lean nie uruchomiono. Main bez zmian.
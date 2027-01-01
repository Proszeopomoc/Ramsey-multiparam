# f(s,t,n): ile zakazanych klik MUSI być (Claude, 1.01.2027)
f(s,t,n) = najmniejsza liczba czerwonych K_s + niebieskich K_t w kolorowaniu K_n; R(s,t) = pierwsze n z f > 0 (hipoteza M. Machury: R to wycinek większego wzoru).
- `rozsz.c`, `lancuch.sh`, workflow `fmin` (przebieg 53146712755): ŚCISŁE minima przez pełne wyliczenie klas izomorfizmu (nauty). Nie w Lean.
- `szuk.c`: wyżarzanie, tylko górne oszacowanie. `wzor.py`: porównanie z wzorem G.
Ścisłe: (3,3) n=6..10: 2,4,8,12,20 (= Goodman); (3,4) n=9..15: 1,4,7,10,16,21,30; (3,5) n=14,15,16: 4,8,12; (3,6) n=18: 2 (jedna klasa).
Wzór G_t(n) = suma C(n_i,3) po t-1 równych czerwonych klikach (konstrukcja, więc f <= G zawsze).
G - f (f dla większych n tylko z szukania): 
  (3,4): n=7..14: 1,2,2,2,2,2,2,3; n=15: 0; 16: 1; 17..30: 0
  (3,5): n=9..22: 1,2,3,4,7,6,5,4,5,5,3,1,2,2; 23..29: 0
  (3,6): n=11..28: 1,2,3,4,5,8,11,12,12,9,9,9,6,4,2,2,3,1; 29, 30: 0
  (3,3): parzyste n: 0; nieparzyste n: mała poprawka (Goodman)
Wniosek: daleko za R minimum wygląda na czystą arytmetykę, a odstępstwo jest największe w okolicy R. Dla t=3 to twierdzenie Goodmana,
dla t>=4 i dużych n zgodne z literaturą (Das i in.; Pikhurko-Vaughan: kliki rozłączne asymptotycznie optymalne); dokładna równość od konkretnego n to u nas pomiar.

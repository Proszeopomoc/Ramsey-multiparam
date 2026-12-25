# Pomysł na później: dokładne dane zamiast przedziałów (25.12.2026)

Pomysł M. Machury: zamiast szacować, zebrać dokładne liczby i wykluczać dokładnie.
Kolejność ustalona: najpierw kończymy test symetrii n = 42 (wyniki z PC 26.12 o 4:45), dopiero potem ten plan.

1. Dokładne E(m), czyli maksymalna i minimalna liczba krawędzi grafów (4,5,m) dla m = 17…24.
   Liczone MaxSAT lub ILP, z certyfikatem. Dla m = 24 jest już z pełnego katalogu: 116–132.
2. Dokładne zakresy innych liczników w sąsiedztwach (trójkąty, K4) dla tych samych m.
3. Wstawienie ich do równań liczących (Goodman, sumy po wierzchołkach, LP jak u Angeltveita i McKaya) i sprawdzenie, czy przy n = 43 wychodzi sprzeczność.
Punkt wyjścia: `research/claude/liczenie/README.md` (zapas ok. 1,3% przy samych trójkątach).

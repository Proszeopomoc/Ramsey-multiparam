# Pomysł na później: dokładne dane zamiast przedziałów (25.12.2026)

Pomysł M. Machury: zamiast szacować, zebrać dokładne liczby i wykluczać dokładnie.
Kolejność ustalona: najpierw kończymy test symetrii n = 42 (wyniki z PC 26.12 o 4:45), dopiero potem ten plan.

1. Dokładne E(m), czyli maksymalna i minimalna liczba krawędzi grafów (4,5,m) dla m = 17…24.
   Liczone MaxSAT lub ILP, z certyfikatem. Dla m = 24 jest już z pełnego katalogu: 116–132.
2. Dokładne zakresy innych liczników w sąsiedztwach (trójkąty, K4) dla tych samych m.
3. Wstawienie ich do równań liczących (Goodman, sumy po wierzchołkach, LP jak u Angeltveita i McKaya) i sprawdzenie, czy przy n = 43 wychodzi sprzeczność.
Punkt wyjścia: `research/claude/liczenie/README.md` (zapas ok. 1,3% przy samych trójkątach).

## Kolejność prac ustalona 25.12.2026 22:38 (M. Machura: „robimy z planem”)
1. 26.12, 4:45: wyniki symetrii n = 42 z PC, tabela w `symetria-55/README.md` i w RESEARCH_LOG.
2. GitHub Actions (zgoda M. Machury z 25.12): plik zadań na gałęzi claude/krzywa-przezycia.
   Nierozstrzygnięte typy dzielimy na podprzypadki („cube and conquer”), zadania ≤ 6 h, do 20 naraz.
   Kalibracja: inwolucja przy 42 (oczekiwane SAT). Potem 43 z jednym punktem stałym („×2”).
3. Dokładne dane (ten plan): E(m) i inne liczniki dla grafów (4,5,m) przy m = 17…24, potem równania Goodmana i sąsiedztw przy 43.
4. Sploty: dolna granica T > 11 przez jawne ułożenia bez splotów w każdym kolorze, potem klasyfikacja minimalnych grafów TIL do 8–9 wierzchołków.

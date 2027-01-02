# Sprawdzenie pliku GPT „Skąd mogłaby się wziąć kara 7 w polu (5,5)?” (2.01.2027)

Źródło: GPT, na podstawie pomysłu M. Machury i wyników tej pracy. Programy tutaj są własne (`beta.cpp`, `dokladnie.cpp`).

- **Potwierdzone co do sztuki** dla 328 grafów (5,5,42): rozkład beta (15..21), rozkład U (32..41), maksimum 41, 500 446 pełnych trójkątów. Potwierdzone też małe pola.
- **Twierdzenie warunkowe** zapisane w Lean: `Kryterium22.lean`, `kryterium22_daje_43`: jeśli w każdym dobrym K42 każde 22 wierzchołki zawierają czerwoną czwórkę albo czerwony trójkąt pełny w całym grafie, to R(5,5)<=43. Założenie jest otwarte; w 656 znanych kolorowaniach zachodzi (max beta = 21).
- **Kontrola na pełnej liście (4,5,24)** (GPT sprawdził 1 próbkę): kryterium sumy U<n zawodzi na **6321 z 352 366** grafów (U do 26, potrzeba <=23). Odpowiednik dla (4,5) nie jest więc prawem ogólnym.
- **Mocniejsza wersja** (jeden podział, oba kolory naraz): zawodzi tylko na **6 z 352 366** grafów. W pozostałych 352 360 samo blokowanie przez pełne kliki wyklucza 25. wierzchołek.

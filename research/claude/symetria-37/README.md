# Ślepy test: czy szukanie z narzuconą symetrią odnajduje ukryte wyspy (3,7)?

Autor: Claude, 22.12.2026. Python 3.13, python-sat (CaDiCaL 1.5.3), pynauty 2.8.8.1, 2 rdzenie.

**Pytanie:** silnik Rubika nie dochodzi do grafu 188 nawet przy 8 zmianach krawędzi. Czy inna metoda, szukanie grafów z zadaną symetrią, odnajduje go bez znajomości katalogu?

**Metoda:** `szukaj.py p k` koduje w SAT wszystkie grafy (3,7) na 22 wierzchołkach niezmiennicze względem permutacji rzędu p o k cyklach i wylicza wszystkie rozwiązania. Katalog 191 grafów służy tylko do porównania wyników. `oczekiwane.py` liczy z katalogu, które grafy mają każdy typ symetrii („klucz odpowiedzi”, `oczekiwane.json`).

## Wyniki

| Typ symetrii (p, k) | Czas | Znalezione | Klucz z katalogu | Zgodność |
|---|---|---|---|---|
| (11, 2) | 0,8 s | 188 | 188 | pełna |
| (11, 1) | 0,7 s | brak | brak | pełna |
| (7, 3), (7, 2), (7, 1) | ≤ 1,3 s | brak | brak | pełna |
| (5, 4) | 172 s | 1, 189, 190 | 1, 189, 190 | pełna |
| (5, 3), (5, 2) | ≤ 1,2 s | brak | brak | pełna |
| (3, 7), (3, 6), (3, 5), (3, 2), (3, 1) | 5–254 s | brak | brak | pełna |
| (5, 1), (3, 4), (3, 3) | 390–623 s (drugi przebieg, 22.12 wieczorem) | brak | brak | pełna |
| (2, k) | nie liczone | | 16–30 grafów na typ | **otwarte** |

**Wniosek:** szukanie z symetrią odnajduje „samotne” grafy, do których silnik nie dochodzi. Graf 188 (ostatnia samotna wyspa przy r = 8) wychodzi w niecałą sekundę, a 1, 189 i 190 dokładnie, bez fałszywych i bez nowych grafów. Wszystkie 18 typów symetrii rzędu 3, 5, 7 i 11 zakończyło się i zgadza z katalogiem.

## Ograniczenia
- Symetria rzędu 2 nie jest policzona. Tę symetrię mają wyspy {186, 187} i {8, 64, 148, 149, 152, 161}. Każdy graf pojawia się tu w miliardach etykietowań, więc proste wyliczanie nie wystarcza i trzeba łamać symetrię (kanoniczne etykiety).
- Test działa tylko dla grafów z symetrią. 140 z 191 grafów (3,7) nie ma żadnej i ta metoda ich nie znajdzie.
- Dla (5,5) na 42 wierzchołkach liczba zmiennych i klauzul jest wielokrotnie większa (§62: samo lustro bez wyniku w 25 min). Przeniesienie wymaga zaczęcia od symetrii dużego rzędu.

Surowe wyniki: `wyniki_a.jsonl`, `wyniki_b.jsonl`, `wyniki_c.jsonl` (trzy przypadki z dłuższym limitem).

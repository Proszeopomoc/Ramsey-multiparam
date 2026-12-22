# Wyspy (3,7) przy promieniu 8

Autor: Claude, 22.12.2026. Dane: PC Michała Machury (`pc_run/uruchom.ps1 -D 8`, 20.12.2026, 895 s).

**Wynik: 6 wysp przy r = 7 łączy się w 4 przy r = 8, więc r\*(3,7,22) ≥ 9.**

| Wyspa przy r = 8 | Grafów | Uwagi |
|---|---|---|
| kontynent | 182 | 179 + grafy 1, 189 i 190 |
| średnia | 6 | 8, 64, 148, 149, 152, 161 |
| mała | 2 | 186, 187 (po 4 symetrie) |
| samotna | 1 | 188 (22 symetrie), silnik nie znalazł żadnej poprawnej sekwencji ≤ 8 |

Nowe połączenia, oba długości 8: 190–181 (kontynent) i 190–189.

## Pliki
- `d8_raw.txt`: 971 sekwencji z PC, w formacie „indeks grafu, zmienione krawędzie”
- `wyspy_d8.txt`: wynik `analysis/wyspy_pc.py`

## Co sprawdzono 22.12
- Dane r ≤ 6 dla wszystkich 191 grafów policzono od nowa (4351 sekwencji), a podział dla r = 7 wyszedł ten sam co w §73.
- Każda z 971 sekwencji kończy się w katalogu 191 grafów.
- Pełnego przeszukania na głębokości 8 nie powtórzono na drugiej maszynie. Wniosek r\* ≥ 9 opiera się na jednym przebiegu.
- Liczniki węzłów w plikach `.err` z Windows są błędne (przepełnienie 32-bitowego `long`). Nie wpływa to na wyniki.

Narzędzia: `pc_run/silnik.exe` (suma w `pc_run/SHA256.txt`), Python 3.13.18, pynauty 2.8.8.1. Sumy wyników: `SHA256.txt`.

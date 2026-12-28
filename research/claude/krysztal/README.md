# Kryształ czy szkło: symetria brzegów i próg Kauzmanna (Claude, 28.12.2026)

Przebieg Actions 52388244422 (`krysztal.yml`), dane z `data/`.

## 1. Parametr porządku brzegów R−1

| rodzina | R | grafów na brzegu | przechodnie wierzch. | \|Aut\|=1 | max \|Aut\| | śr. log2\|Aut\| | min orbit |
|---|---|---|---|---|---|---|---|
| (3,3) | 6 | 1 | 100% | 0% | 10 | 3.32 | 1 |
| (3,4) | 9 | 3 | 33% | 0% | 16 | 3.00 | 1 |
| (3,5) | 14 | 1 | 100% | 0% | 52 | 5.70 | 1 |
| (3,6) | 18 | 7 | 0% | 14% | 8 | 1.14 | 4 |
| (3,7) | 23 | 191 | 0% | 74% | 22 | 0.34 | 2 |
| (3,8) | 28 | 477142 | 0% | 99.5% | 8 | 0.01 | 6 |
| (3,9) | 36 | 1 | 100% | 0% | 210 | 7.71 | 1 |
| (4,4) | 18 | 1 | 100% | 0% | 136 | 7.09 | 1 |
| (4,5) | 25 | 352366 | ~0% (pojedyncze) | 97% | 48 | 0.03 | 1 |
| (4,6)* | 36–40 | 37 | 0% | 57% | 4 | 0.46 | 12 |
| (5,5)* | 43–46 | 328 (+dopełnienia) | 0% | 65% | **2** | 0.35 | **21** |

\* katalog częściowy (znane grafy, nie wiadomo, czy pełny).

Zmierzone:
- Brzegi dzielą się na dwie fazy: **kryształy** (jeden graf, przechodni wierzchołkowo, duża grupa: (3,3), (3,5), (3,9), (4,4))
  i **szkła** (wiele grafów, prawie wszystkie bez symetrii: (3,7), (3,8), (4,5), (5,5)).
- (5,5,42) jest najbardziej „szklisty” ze znanych brzegów: żaden graf nie ma grupy większej niż 2, każdy ma ≥ 21 orbit.
- Wiersz (3,t) nie przechodzi z kryształu w szkło raz na zawsze: t = 3..9 daje kryształ, mieszany, kryształ, szkło, szkło,
  szkło, **kryształ** (3,9). Faza wraca. To jest obserwacja, nie wyjaśnienie.

## 2. Próg Kauzmanna (czy R−1 to miejsce, gdzie entropia konfiguracyjna s(n) = 0?)

Pełne warstwy: zero s(n) leży w odległości R − n* = +1.38 (3,4), +1.74 (3,5), +0.82 (3,6), +2.16 (4,4).
Rozrzut 1.3 wierzchołka. Na ślepo (bez ostatnich warstw) ekstrapolacja jest niestabilna (od −8.9 do +11.5).
Na brzegu s przyjmuje wartości od −0.073 do +0.067.

Wniosek: próg Kauzmanna jest **przybliżeniem** położenia brzegu (±1–2 wierzchołki), nie wzorem. Nie rozstrzyga 43 vs 44.

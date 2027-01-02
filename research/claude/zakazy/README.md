# Zakazane układy 0/1 (pomysł M. Machury, 2.01.2027)

Zamiast szukać zapisu dobrego grafu, zbieramy układy, które nie mogą wystąpić.

- **Grafy cykliczne na 43:** ciąg 21 bitów (kolor zależy od odległości). Każda piątka wierzchołków zakazuje jednego układu. Po usunięciu zbędnych zostają 924 zakazy (44 rodziny, mnożenie przez k=1..21).
  Dokładne minimum rodzin, które wyklucza wszystkie ciągi: **11** (231 zakazów po 4 lub 6 bitów), `rodziny43.py`. Dowód w Lean: `Zakazy43.lean`, `brak_cyklicznego_K43` (bv_decide).
- Grafy cykliczne badano już w literaturze (Harborth, Krause); wynik „brak na 43” nie jest nowy jako fakt, nasza jest lista minimalna i dowód w Lean.
- **Dowolny graf:** w macierzy, dla wierszy parami połączonych tym samym kolorem, liczba kolumn o wszystkich wpisach tego koloru jest ograniczona: 1 wiersz 24, 2 wiersze 13, 3 wiersze 4, 4 wiersze 0 (pola (4,5), (3,5), (2,5), (1,5) tabeli minus 1).

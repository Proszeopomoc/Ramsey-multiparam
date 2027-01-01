# Największa liczba krawędzi grafów (4,5) na 20–24 wierzchołkach

- Znane (Angeltveit–McKay, arXiv:2409.15709, tab. 1): 100, 107, 114, 122, 132. Były już w `zapas/granice_literatura.txt`; tu niezależne potwierdzenie z dołu.
- `szukaj_emax.cpp`: wspinaczka od podgrafów (4,5,24): 100, 107, 114, 121. Grafy na 21–23 sprawdzone osobnym programem (`sprawdz.py`), 100 na 20 wierzchołkach tylko z przebiegu.
- `gora.py`: z samego liczenia (tożsamości do 4 wierzchołków): ≤ 113, 122, 130, 138 dla m = 21–24.
- Poprawka: `prawo_liczb/cel55.py` używał słabszych przykładów; zapas 0–2 krawędzi przy 45–48 był zaniżony (prawdziwy: 1, 3, 5, 8 na wierzchołek przy 48, 47, 46, 45 według `zapas/README.md`).

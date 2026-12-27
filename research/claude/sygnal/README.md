# Prześwietlenie, nałożenie i sygnał po krawędziach (27.12.2026), wyniki obserwacyjne, nie dowody

1. `rtg.py`, `cyrk.py`: kolejność wierzchołków z widma Seidela. Zgodność z najlepszym zegarem: 64,6% dla 328 grafów (5,5,42) wobec 63,0% dla losowych. Pasy na obrazku to więc głównie artefakt metody.
2. `nal.py`: nałożenie wszystkich 656 daje dokładnie 0, bo graf i dopełnienie się znoszą. Profil po dopasowaniu nie odróżnia się od losowego.
3. `syg.py`: dyfuzja osobno w każdym kolorze, mierzona w słabszym kolorze.
   - Luka błądzenia losowego 1−|λ2|: (5,5,42) 0,689–0,700 (średnio 0,694). Losowe o **tych samych stopniach**: średnio 0,676, tylko 13% osiąga minimum z 328, a 6,7% średnią z 328.
   - Spójność Fiedlera (nienormowana): (5,5,42) średnio 14,20, losowe o tych samych stopniach 14,63. Tu wynik jest odwrotny i słabszy.
   - Wniosek: sygnał rozchodzi się w obu kolorach równiej niż w typowym grafie o tych samych stopniach. To zgodne ze znaną ideą pseudolosowości grafów Ramseya, zmierzone na 656 grafach. Nie dowód.

## 4. „Zera Ramseya”: odstępy wartości własnych macierzy Seidela (statystyka r w duchu Montgomery'ego–Odlyzki)
r = min(s_n, s_{n+1}) / max(s_n, s_{n+1}) dla kolejnych odstępów. Teoria macierzy losowych (GOE): ⟨r⟩ ≈ 0,5307. Brak korelacji (Poisson): ⟨r⟩ ≈ 0,3863.
| grafy | ⟨r⟩ |
|---|---|
| losowe G(42,1/2), 328 sztuk (kalibracja) | 0,5287 (zgodne z GOE) |
| 328 grafów (5,5,42) | **0,4574** |
| – bez symetrii, 212 | 0,4818 |
| – z symetrią, 116 | 0,4129 (blisko Poissona) |
Grafy z symetrią rozkładają widmo na niezależne części, więc są bliżej Poissona. To oczekiwane.
Także grafy **bez** symetrii mają wyraźnie słabsze „odpychanie poziomów” niż losowe (0,482 wobec 0,529, przy błędzie średniej około 0,003). Pasuje to do przybliżonej symetrii obrotowej, czyli ukrytego zegara.
Zera dzety mają statystykę GUE (silne odpychanie). „Zera” grafów Ramseya leżą między GOE a Poissonem, są bardziej uporządkowane niż losowe. To obserwacja, nie dowód.

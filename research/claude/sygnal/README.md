# Prześwietlenie, nałożenie i sygnał po krawędziach (27.12.2026), wyniki obserwacyjne, nie dowody

1. `rtg.py`, `cyrk.py`: kolejność wierzchołków z widma Seidela. Zgodność z najlepszym zegarem: 64,6% dla 328 grafów (5,5,42) wobec 63,0% dla losowych. Pasy na obrazku to więc głównie artefakt metody.
2. `nal.py`: nałożenie wszystkich 656 daje dokładnie 0, bo graf i dopełnienie się znoszą. Profil po dopasowaniu nie odróżnia się od losowego.
3. `syg.py`: dyfuzja osobno w każdym kolorze, mierzona w słabszym kolorze.
   - Luka błądzenia losowego 1−|λ2|: (5,5,42) 0,689–0,700 (średnio 0,694). Losowe o **tych samych stopniach**: średnio 0,676, tylko 13% osiąga minimum z 328, a 6,7% średnią z 328.
   - Spójność Fiedlera (nienormowana): (5,5,42) średnio 14,20, losowe o tych samych stopniach 14,63. Tu wynik jest odwrotny i słabszy.
   - Wniosek: sygnał rozchodzi się w obu kolorach równiej niż w typowym grafie o tych samych stopniach. To zgodne ze znaną ideą pseudolosowości grafów Ramseya, zmierzone na 656 grafach. Nie dowód.

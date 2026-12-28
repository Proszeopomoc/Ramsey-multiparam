# Polowanie na zarodki „częściowego zegara” (28.12.2026)
## Kalibracja lokalna (n = 42)
- Zarodki ze znanych grafów (32 kanoniczne, `zarodki42.json`): przy k ≥ 9 **wszystkie 9 SAT** (średnio 6,5 s); przy k = 8: 2 z 8 SAT; przy k = 6–7: limit 30 s.
- Losowe zarodki (k = 12, 10, 9; po 6): 0 SAT, 12 UNSAT (średnio 1 s), 6 limit czasu. Metoda odróżnia dobre zarodki od złych, a złe odpadają w około sekundę.
- Zarodki „najlepszy zegar + uwolnione kłopotliwe odległości” (`gen.py`): przy 42 0 z 32 SAT. Ten generator nie zdał kalibracji.
- W znanych zarodkach najczęściej czysta jest odległość 21 (antypodalna, 28 z 32), co wiąże się z inwolucją. Przy 43 takiej odległości nie ma.
## Uruchomienie na GitHub Actions (`.github/workflows/zarodki.yml`)
20 zadań (10 dla n = 42 jako kontrola i 10 dla n = 43), każde ok. 5,3 h losowych zarodków k = 9…12, limit 30 s na zarodek.
Porównanie: jeśli przy 42 losowe zarodki czasem dają SAT, a przy 43 nigdy, to jest to mierzalna różnica, choć nie dowód. Każde SAT przy 43 to graf (5,5,43). Wyniki trafiają do logów (linie WYNIK / GRAF / PODSUMOWANIE).

## Wynik runu 52190329388 (28.12.2026, 20/20 zadań, po ok. 5,3 h; dane z logów zadań)
| n | zarodków | SAT | UNSAT | limit 30 s |
|---|---|---|---|---|
| 42 (kontrola) | 16 085 | **1** | 10 364 | 5 720 |
| 43 | 15 929 | **0** | 10 312 | 5 617 |
Według k (42 / 43): k = 9: UNSAT 1010 / 961, limit 3042 / 3107 · k = 10: 2037 / 2114, 1951 / 1865 · k = 11: 3342 / 3337, 656 / 599, przy 42 1 SAT · k = 12: 3975 / 3900, 71 / 46.
- Jedyne SAT przy 42: zarodek k = 11 {2:1, 3:1, 5:0, 6:0, 7:0, 8:0, 9:0, 10:0, 12:1, 16:1, 19:1}, czas 1,7 s. Graf sprawdzony niezależnie: 0 jednokolorowych K5 na 850 668 piątek. **Należy do katalogu 656** (`wyniki/graf42_z_losowego_zarodka.g6`).
- To pierwsze w projekcie znalezienie grafu (5,5,42) od zera, z losowego zarodka, bez użycia znanych grafów. Metoda działa.
- Przy 43 nie znaleziono nic. Częstość sukcesu przy 42 wynosi jednak ok. 1 na 16 000 zarodków, więc wynik 0 na 16 000 przy 43 nie jest istotną różnicą. Rozkłady UNSAT i limitu czasu są przy 42 i 43 prawie identyczne.
Wniosek: losowe zarodki są za rzadko dobre. Żeby porównanie 42/43 coś znaczyło, potrzeba setek tysięcy zarodków albo mądrzejszego generatora (zbliżonego do zarodków znanych grafów).

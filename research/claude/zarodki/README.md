# Polowanie na zarodki „częściowego zegara” (28.12.2026)
## Kalibracja lokalna (n = 42)
- Zarodki ze znanych grafów (32 kanoniczne, `zarodki42.json`): przy k ≥ 9 **wszystkie 9 SAT** (średnio 6,5 s); przy k = 8: 2 z 8 SAT; przy k = 6–7: limit 30 s.
- Losowe zarodki (k = 12, 10, 9; po 6): 0 SAT, 12 UNSAT (średnio 1 s), 6 limit czasu. Metoda odróżnia dobre zarodki od złych, a złe odpadają w około sekundę.
- Zarodki „najlepszy zegar + uwolnione kłopotliwe odległości” (`gen.py`): przy 42 0 z 32 SAT. Ten generator nie zdał kalibracji.
- W znanych zarodkach najczęściej czysta jest odległość 21 (antypodalna, 28 z 32), co wiąże się z inwolucją. Przy 43 takiej odległości nie ma.
## Uruchomienie na GitHub Actions (`.github/workflows/zarodki.yml`)
20 zadań (10 dla n = 42 jako kontrola i 10 dla n = 43), każde ok. 5,3 h losowych zarodków k = 9…12, limit 30 s na zarodek.
Porównanie: jeśli przy 42 losowe zarodki czasem dają SAT, a przy 43 nigdy, to jest to mierzalna różnica, choć nie dowód. Każde SAT przy 43 to graf (5,5,43). Wyniki trafiają do logów (linie WYNIK / GRAF / PODSUMOWANIE).

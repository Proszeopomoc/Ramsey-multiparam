# Czy da się wyprowadzić ogólną regułę kar? (pytanie M. Machury)

- `przewidywanie.cpp` → `wynik_przewidywanie.txt`: wzory dopasowane do 8 kar przewidują dziewiątą. Prawdziwa wartość: (4,5) 1,4%, (3,9) 0,6%, (3,8) 5,5%, (3,6) 9,6%, (3,7) 23,8%. Wzory pasujące do 9 trafiają w zakres 5–6 pola (3,10) w 14,5%.
- `wyprowadzone.py` → `wynik_wyprowadzone.txt`: przedziały kar z twierdzeń oraz podział kary na luz czerwony i niebieski w grafach krytycznych ((3,8) i (4,5): pierwsze 40 000 grafów).
- Lean: `Przeplyw.lean` (`kara_przedzial`, `kary_wyprowadzone`).

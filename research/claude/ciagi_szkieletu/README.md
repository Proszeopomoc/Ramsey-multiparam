# Ciągi 0/1 względem pełnego szkieletu (pomysł M. Machury, 2.01.2027)

Szkielet: czerwona klika z pełnym zestawem wspólnych sąsiadów (parami niebieskich). Każdy inny wierzchołek to ciąg 0/1 połączeń ze szkieletem. Limity z tabeli R(s-i,t-j)-1, maksimum z programu całkowitego (`ciagi.py`).

| pole | ciągów | zakazanych | najwięcej wierzchołków | prawda |
|---|---|---|---|---|
| (3,4) | 16 | 9 | 8 | 8 |
| (4,4) | 32 | 11 | 17 | 17 |
| (4,5) | 64 | 19 | 30 | 24 |
| (5,5) | 128 | 23 | 49 | 42 |

Wniosek: same ciągi i limity odtwarzają karę z parzystości (3,4) i pierwszy szczebel (4,5), ale nie sklejanie. W (5,5) nie dają nic ponad 25+25-1. **Wynik negatywny** dla (4,5) i (5,5).
Założenie: graf zawiera szkielet (dla (4,5) wymuszony od 23 wierzchołków, obliczeniowo).
Solver ze szkieletem w (4,5) (`klej_szkielet.py`, 170 s): 24 istnieje (61 s), 26-30 limit czasu, nierozstrzygnięte.

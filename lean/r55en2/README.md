# Dane do RamseyCore/Energia2.lean (Claude, 30.12.2026)
328 dowodów LRAT (CaDiCaL 2.1.3, `--plain`), że do żadnego z 328 grafów (5,5,42) (kolejność jak `r55ext/kat.txt`, klasy 0..327)
nie da się dodać wierzchołka, który tworzy najwyżej jedną jednobarwną K5. Dowody 82 na plik (`dowody_a..d.lrat`), rozdzielone
linią "@". Dopełnienia (grafy 328..655) sprawdza Lean, odwracając literały zmiennych 1..42 (`negProof`).
Generator: `python3 gen.py ../r55ext/kat.txt cadical 0 328 > wszystkie.lrat`.

# Tabela Ramseya jako macierz Grama

`GPT_*.md` – raporty GPT, bez zmian. `sprawdz_gpt.py`, `wynik_sprawdz_gpt.txt` – niezależne sprawdzenie (Claude). Lean: `RamseyCore/Gram.lean` na gałęzi `claude/lean-pieciokaty`.

- det M(x) = 4(x − 43) i wszystkie 3 × 400 pól: zgodne.
- Poza znanymi granicami (44 pola z granicą, blok od 5): A 1, B 1, C 24.
- Udowodnione: Gram i R(5,5)=43 ⇒ 2R(5,t) = 4 − 11t + 8R(3,t) + R(4,t).
- Wniosek z literaturą: cała tabela Grama ⇒ R(5,5) ≥ 44. Czy tabela jest macierzą Grama – nie wiadomo.
- Kontrola: zero wyznacznika = 42 + ((R(4,5) − 23)/2)²; trafienie w 43 to słabe świadectwo.
- Nowy wymiar przy 6 (pomysł M. Machury, `szosty_wymiar.py`): (6,6) się zgadza, rząd bloku 5; tabele Grama 10×10 w granicach istnieją dla R(5,5) = 43, 44, 45 i 46.

# Tabela Ramseya jako macierz Grama

`GPT_*.md` – raporty GPT (na podstawie przemyśleń M. Machury i wyników tej pracy), bez zmian. `sprawdz_gpt.py`, `wynik_sprawdz_gpt.txt` – niezależne sprawdzenie (Claude). Lean: `RamseyCore/Gram.lean` na gałęzi `claude/lean-pieciokaty`.

- det M(x) = 4(x − 43) i wszystkie 3 × 400 pól: zgodne.
- Poza znanymi granicami (44 pola z granicą, blok od 5): A 1, B 1, C 24.
- Udowodnione: Gram i R(5,5)=43 ⇒ 2R(5,t) = 4 − 11t + 8R(3,t) + R(4,t).
- Wniosek z literaturą: cała tabela Grama ⇒ R(5,5) ≥ 44. Czy tabela jest macierzą Grama – nie wiadomo.
- Kontrola: zero wyznacznika = 42 + ((R(4,5) − 23)/2)²; trafienie w 43 to słabe świadectwo.
- Nowy wymiar przy 6 (pomysł M. Machury, `szosty_wymiar.py`): (6,6) się zgadza, rząd bloku 5; tabele Grama 10×10 w granicach istnieją dla R(5,5) = 43, 44, 45 i 46.
- Rząd a wielkość planszy (hipoteza M. Machury, `rzad_plansz.py`): krótsza krawędź ≤ 4 ⇒ rząd = krótsza krawędź; przy 5×5 rząd 5 dla każdego x ≠ 43, rząd 4 tylko dla 43.
- Przekątna a rząd (hipoteza M. Machury, `przekatna.py`): do 5×5 prawda przy ustalonej reszcie planszy; przy R(5,5)=43 i 6×6 decyduje pole (5,6), przy ≥ 44 nadal przekątna.
- Zgodność z preprintem (`zgodnosc.py`): nadwyżka przy (5,5) = 7 − c(5,5); przy (4,4) = 1 + 4·1 − 1 = 4 (kara parzystości w (3,4)).
- **Poprawka:** przykładowe tabele 10×10 w `wynik_szosty_wymiar.txt` mieszczą się w granicach, ale łamią regułę parzystości Greenwooda–Gleasona. Poprawne są w `wynik_zgodnosc.txt`; wniosek (istnieją dla 43–46) bez zmian. Przy 43: R(6,6) ≤ 122.
- Raporty GPT „rząd 5 do 10” i „macierz i graf”: sprawdzone (`gpt_5_do_10.py`, `graf42.py`, `podzialy.cpp`, `certyfikaty.py`), wszystkie sprawdzone liczby zgodne. `core.txt` GPT nie był dostępny; własny wzorzec 553 krawędzi: `certyfikat_42.txt` (w dalszych próbach minimum 545).

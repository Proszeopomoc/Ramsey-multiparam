# Preprint: Zero charge forces freezing / Zerowy ładunek wymusza zamarznięcie

* `zero_charge_freezing_en.tex` / `.pdf`: wersja angielska
* `zero_charge_freezing_pl.tex` / `.pdf`: wersja polska (ta sama treść)

PDF buduje od zera workflow `.github/workflows/preprint.yml` (TeX Live, `latexmk`) przy każdej zmianie w `preprint/`.
Twierdzenia sprawdzają workflowy `lean.yml` i `lean-mathlib.yml`, liczby z tabel: `skupiska.yml` i `odtworz.yml`
(gałąź `claude/krzywa-przezycia`).
* `OBJASNIENIE.md`: wyjaśnienie na trzech poziomach (liceum, student, specjalista) i przykłady z życia
* `rysunki.py`: 6 wykresów (`rys_*_pl.pdf`, `rys_*_en.pdf`) z danych z workflowów; uruchom `python3 rysunki.py` przed budową PDF

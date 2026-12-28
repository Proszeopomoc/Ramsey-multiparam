# Odtwarzanie wyników (GitHub Actions, `.github/workflows/odtworz.yml`)
Na prośbę M. Machury wszystko, co policzono w sesji Claude'a, da się odtworzyć na maszynach GitHuba wyłącznie z danych w `data/`.
Skrypt `odtworz.sh` uruchamia:
1. tożsamość ładunków na prawdziwych R,
2. funkcję podziału R(3,3) (zera dochodzą do 0 przy n = 6),
3. miękkie krawędzie w pełnych katalogach, także (3,8,27) i (4,5,24),
4. tolerancję na losowe zmiany („Lindemann”),
5. cyrkulanty (5,5) dla n = 40…48 z certyfikatami DRAT.
Log jest w wyniku zadania (artefakt `odtworz-log` i log kroku „Odtworzenie”).
Dowody w Lean sprawdza osobny workflow `lean.yml` na gałęzi `claude/lean-pieciokaty` (`lake build` i kontrola aksjomatów).

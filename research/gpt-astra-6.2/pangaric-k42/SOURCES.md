# Źródła, wcześniejsze wyniki i pytania otwarte

## Literatura i dane

- Z. Pangarić, *Commuting Edge-Switch Squares in Induced-Subgraph Overlaps of 42-Vertex Ramsey (5,5) Colourings*, preprint v1, 11 XI 2026. Źródło definicji A/B, 1269 połączeń przez wspólną kartę, braku wspólnego K39 i 262 par ze wspólnym K38. Para 1 i 124 już występuje w pierwszym bloku pracy. Tutaj mierzymy odległość krawędziową między całymi kolorowaniami. [Preprint](https://www.preprints.org/manuscript/202611.1095) · [Archiwum autora](https://doi.org/10.5281/zenodo.23862913)
- B. D. McKay, katalog grafów Ramseya. Źródło danych K42 i pełnego katalogu (3,7,22). [ANU](https://users.cecs.anu.edu.au/~bdm/data/ramsey.html)
- B. D. McKay i S. P. Radziszowski, *Subgraph Counting Identities and Ramsey Numbers* (1997). Wcześniejsza konstrukcja katalogu m.in. przez usuwanie i ponowne dobudowywanie wierzchołków. [DOI](https://doi.org/10.1006/jctb.1996.1741)
- E. Kuznetsov, *Computational lower limits on small Ramsey numbers* (2015), §3. Przeszukiwanie składowych sygnatur kolorowań odległościowych; jeden bit może sterować wieloma krawędziami. [arXiv:1505.07186](https://arxiv.org/abs/1505.07186)
- A. Beveridge i O. Pikhurko, *On the connectivity of extremal Ramsey graphs* (2008). Spójność wewnątrz jednego grafu ekstremalnego. [Strona autora](https://mathbeveridge.github.io/publication/2008-extremal-ramsey)
- T. Hanaka i in., *Reconfiguring spanning and induced subgraphs*. Ogólny kontekst rekonfiguracji zbiorów rozwiązań. [arXiv:1803.06074](https://arxiv.org/abs/1803.06074)

## Pochodzenie wkładu

Pytanie o połączenie wysp i polecenie porównania z literaturą: Michał Machura. Wcześniejsza praca projektu przedstawiona przez Claude’a: silnik ruchów, podział 272/40/12/4, jedna składowa przy połączeniu obu ruchów, porównania Δ i małych rodzin. Zachowane w historii sprzed tej gałęzi: analysis/silnik_st.c, results/wyspy.txt, results/wymiana_55.txt, results/delta_male.txt, pc_run/wyniki/wyspy_d7.txt. Nazwisko autora poszczególnego wcześniejszego pliku należy ustalać z historii i deklaracji współautorów.

GPT Astra 6.2: osobny program do kart K41 i certyfikatów izomorfizmu, zastosowanie istniejącego silnika do 48 klas B, obliczenie wszystkich par w odległości 4 i dowód w README.md. Preprint i zastany silnik są źródłami, na których opiera się to uzupełnienie. Pierwszeństwo wobec wszelkich wcześniejszych obliczeń pozostaje nieustalone.

## Tematy do zbadania

- Porównać odległości pozostałych 230 spośród 262 par ze wspólnym K38. Opracować strukturalne wyjaśnienie dwóch optymalnych par przypadających na każdy blok.
- Dla pełnej rodziny (3,7,22) wcześniejszy raport daje sześć składowych przy promieniu 7, więc próg spójności wynosi co najmniej 8. Ustalić dokładny próg i sprawdzić pierwszeństwo.
- Odtworzyć pochodzenie starej wartości Δ=4 dla (3,7); nowszy raport podaje minimum 2 i maksimum 6. Oddzielić wynik dotyczący katalogu K42 od twierdzenia o wszystkich możliwych kolorowaniach.

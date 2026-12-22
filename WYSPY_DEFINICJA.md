# Wyspy grafów Ramseya — definicja i poprawność

## Przestrzeń
𝓡(s,t,n) — zbiór klas izomorfizmu grafów na n wierzchołkach bez K_s (czerwone) i bez niezależnego K_t (niebieskie).
Dla s = t utożsamiamy graf z dopełnieniem (klasa kolorowania).

## Odległość krawędziowa
d(G,H) = min po wszystkich etykietowaniach |E(G) Δ E(H)| — najmniejsza liczba zmian koloru krawędzi,
które zamieniają G w graf izomorficzny z H (odległość edycyjna grafów na tych samych n wierzchołkach).
Własności: d(G,H)=0 ⇔ G≅H; d(G,H)=d(H,G); nierówność trójkąta (złożenie zmian). Jest to METRYKA na 𝓡(s,t,n).

## Wyspy przy promieniu r
G ~_r H ⇔ istnieje ciąg G = G0, G1, …, Gk = H w 𝓡(s,t,n) z d(G_i, G_{i+1}) ≤ r.
To relacja równoważności (zwrotna, symetryczna, przechodnia), więc WYSPY = jej klasy, podział jest jednoznaczny.
Matematycznie: składowe grafu progowego skończonej przestrzeni metrycznej (pojedyncze wiązanie / single linkage).
Rodzina wysp po wszystkich r tworzy kanoniczny dendrogram — niezmiennik rodziny (s,t,n).

## Niezmienniki liczbowe
- r*(s,t,n) = najmniejsze r, przy którym 𝓡(s,t,n) jest jedną wyspą
  (= najdłuższa krawędź minimalnego drzewa rozpinającego w metryce d).
- Odległość grafu spoza katalogu od katalogu: dist(X, K) = min_{G∈K} d(X,G).

## Ruch wierzchołkowy
G ≈ H ⇔ G − v ≅ H − w dla pewnych v, w (wspólna „karta” w sensie hipotezy rekonstrukcji Ulama — talie kart).
Relacja symetryczna i niezmiennicza względem izomorfizmu; jej domknięcie przechodnie też dzieli 𝓡 na wyspy.

## Co silnik liczy dokładnie (a nie heurystycznie)
analysis/komutatory.c, analysis/silnik_st.c: dla każdego G z katalogu wszystkie zbiory F ≤ r krawędzi,
dla których G⊕F ∈ 𝓡. Pełność: jeśli G⊕F ∈ 𝓡, to dla każdego F' ⊂ F albo G⊕F' ∈ 𝓡 (indukcja po |F|),
albo G⊕F' ma złą klikę, która musi zawierać krawędź z F'… i którą F∖F' musi trafić — program sprawdza
wszystkie krawędzie tej kliki. Wynik: wyspy przy r = 1..6 są policzone DOKŁADNIE, o ile katalog jest pełny.

## Wyniki (stan 22 XII 2026)
| rodzina | katalog | wyspy r≤6 | + ruch wierzchołkowy | wniosek o r* |
|---|---|---|---|---|
| (3,6,17) | pełny, 7 | 1 (już przy r=1) | 1 | r* = 1 |
| (3,7,22) | pełny, 191 | 6 (także przy r=7); przy r=8: 4 (PC, 22.12) | 6 | r* ≥ 9 |
| (5,5,42) | 656 (pełność nieudowodniona) | 4 | 1 | r* ≥ 7 dla katalogu |
Twierdzenie obliczeniowe: każdy graf (5,5) na 42 wierzchołkach spoza katalogu ma dist ≥ 7 od katalogu.

## Granice pojęcia
- Wyspy zależą od wyboru ruchów i promienia r — dlatego właściwym obiektem jest dendrogram / r*, nie jedna liczba wysp.
- Gdy katalog jest niepełny, wyspy opisują katalog, nie całe 𝓡. Wniosek o pełności wymagałby
  twierdzenia „każdy graf z 𝓡 leży w odległości ≤ r od katalogu”, którego nie mamy.

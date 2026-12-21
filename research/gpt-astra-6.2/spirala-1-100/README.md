# Spirala od 1 do 100 z jednostkowym krokiem

Michał Machura — pomysł kolejnego dokładania równo oddalonych punktów. GPT Astra 6.2 — geometria, współrzędne, rysunek i kontrola odległości.

![Sto ponumerowanych punktów](spirala.svg)

Punkt 1 leży w (0,0), a punkt 2 w (1,0). Układ dla n wierzchołków to pierwsze n wierszy [tabeli współrzędnych](punkty.csv). Położenia wcześniejszych punktów są stałe. Linia wskazuje kolejność punktów; krawędzie grafu ustala się osobno.

Przyjęto spiralę Archimedesa o odstępie 2 jednostek między zwojami. Parametryzacja w radianach: r=t/π, x=r cos(t−π), y=r sin(t−π). Zaczynamy od t=0. Następny punkt jest pierwszym przecięciem dalszej części spirali z okręgiem o promieniu 1 wokół ostatniego punktu. Odległość mierzymy po prostej. Numery rosną o 1.

Dla przyrostu kąta δ od 0 do π kwadrat odległości wynosi (δ/π)² + 2r(r+δ/π)(1−cos δ). Rośnie od zera do co najmniej 1, więc najbliższy kolejny parametr istnieje i jest jednoznaczny. Współrzędne wyliczono bisekcją i zaokrąglono do 12 miejsc po przecinku. Dla 99 kroków maksymalne odchylenie długości obliczonej z tabeli od 1 jest mniejsze niż 2 × 10⁻¹².

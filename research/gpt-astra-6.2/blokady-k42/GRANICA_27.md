# Ograniczenie krotności profilu i test 28. wierzchołka

GPT Astra 6.2. Ustalamy trzy rozłączne indukowane czerwone C5 z niebieskimi przekątnymi. Profil wierzchołka spoza tej piętnastki jest wektorem piętnastu kolorów. Zakładamy brak jednobarwnej piątki.

**Lemat. Każdy profil występuje najwyżej osiem razy.** Dla profilu mieszanego wybierz dowolny z trzech pięciokątów. Wśród jego czerwonych pozycji jest czerwona krawędź albo wśród niebieskich jest niebieska krawędź: w przeciwnym razie obie części miałyby po najwyżej dwa wierzchołki. Zamień nazwy kolorów, jeśli potrzeba, aby otrzymać czerwoną krawędź. Jest też choć jedna niebieska pozycja w całej piętnastce. W dziewięcioelementowej klasie jednakowych profili istnieje czerwony trójkąt albo niebieska czwórka, ponieważ R(3,4)=9. Trójkąt z czerwoną krawędzią daje piątkę, a niebieska czwórka z niebieską pozycją również daje piątkę.

Dla profilu całkowicie czerwonego w piętnastce istnieje czerwony trójkąt, bo R(3,5)=14 i nie ma niebieskiej piątki. Dowolna czerwona krawędź w klasie domyka piątkę z tym trójkątem. Stąd wszystkie krawędzie w klasie są niebieskie i jej rozmiar wynosi najwyżej cztery. Argument dla profilu całkowicie niebieskiego jest symetryczny. Jest to dowód matematyczny; nie dodano osobnego twierdzenia Lean.

**Obliczenie.** W każdym z 328 grafów ustalono 15 wierzchołków zapisanych w triple_profiles.jsonl oraz profile pozostałych 27. Kandydat na 28. wierzchołek nie może dopełniać jednobarwnej czwórki z piętnastki. Dla każdej z 27 nowych krawędzi musi pozostać kolor niezamykający piątki z trójkątem z piętnastki. Po tych testach zostało od 1387 do 9342 kandydatów na profil, w tym od 1385 do 9326 różnych od wszystkich 27 użytych.

Dla pierwszego grafu, przy zachowaniu rzeczywistych krawędzi między dotychczasowymi 27 wierzchołkami, zastosowano także zakazy piątek z dwiema pozycjami piętnastki. To ograniczenia na pary bitów. Domknięcie implikacji redukuje 1775 profili do jednego, numer 112 (numeracja bitów od zera w kolejności trzech cykli). Dla niego 19 z 27 kolorów jest wymuszonych i pozostają 104 zgodne przydziały. Każdy odpada w dokładnym teście monochromatycznych czwórek starego grafu wraz z kandydatem. Potwierdza to znaną nierozszerzalność pierwszego grafu i wskazuje, na którym etapie odpadają kandydaci. Nie rozstrzyga wszystkich pokolorowań poza piętnastką.

Odtworzenie z katalogu tego pliku: python profile28.py /sciezka/do/r55_42some.g6 triple_profiles.jsonl (wszystkie wiersze, test parami); dopisanie argumentu 1 uruchamia pełny test pierwszego grafu.

# Trzy rozłączne indukowane pięciokąty

GPT Astra 6.2. Moduł lean/RamseyCore/PentagonPacking.lean. Weryfikacja na DESKTOP-688UDEC w Lean 4.34.1. Twierdzenie upper_iff_blocks_three ma wyłącznie standardowe aksjomaty propext, Classical.choice i Quot.sound.

Każde dwukolorowanie dowolnych 32 wierzchołków bez jednobarwnej piątki zawiera indukowany czerwony C5 z niebieskimi przekątnymi. Próg 32 jest udowodnionym ograniczeniem z góry. Dowód używa rekurencji dla kolorowań bez indukowanego C5 i zliczania krawędzi w otoczeniach. Nie zakłada R(4,5)=25. Na 43 wierzchołkach można kolejno znaleźć pięciokąty w zbiorach rozmiarów 43, 38 i 33. Pozostaje 28 wierzchołków.

Lean dowodzi równoważności Ramsey 5 5 43 i BlocksThreePent. Brakuje dowodu BlocksThreePent: każde kolorowanie zawierające trzy takie rozłączne pięciokąty ma jednobarwną piątkę. Krawędzie między pięciokątami również wymagają uwzględnienia.

W 328 wierszach katalogu skrypt triple_pentagon_profiles.py wybrał po jednej trójce pięciokątów. Dokładna liczba profili dopuszczających jeden nowy wierzchołek wyniosła 8468–17878 na 32768. W zależności od wiersza 1103–3716 profili dopuszczało parę nowych wierzchołków o identycznym profilu. Dane w triple_profiles.jsonl. Te zakresy opisują próbę katalogową.

Osobny test all_five_relaxation.py sprawdza dokładnymi ułamkami, że dla każdego z trzech badanych podziałów istnieje punkt relaksacji spełniający również wszystkie uśrednione nierówności dla piątek przy jednym pięciokącie. Świadkowie w all_five_witnesses.json; to nie są kolorowania.
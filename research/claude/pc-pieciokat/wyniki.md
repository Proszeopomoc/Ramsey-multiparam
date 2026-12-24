# Wyniki P(5,5) przy n = 21–23 na PC

| Próba | Start | Koniec | Wynik |
|---|---|---|---|
| 1 | 22.12, 17:18 | między 17:50 a 19:39 | **utracona**: 6 procesów zniknęło bez wyniku i bez błędu, system się nie restartował; najpewniej zamknięte razem z aplikacją, która je uruchomiła |
| 2 | 22.12, 19:40 | 23.12, między 00:35:53 a 00:40:53 (ostatni wpis w `ZYCIE.txt`) | **utracona po ok. 4 h 55 min**: aplikacja Claude na PC uruchomiła się od nowa o 00:36:38 (nowe procesy `claude`, zdarzenia usług w dzienniku systemu) i zamknęła wszystkie uruchomione przez siebie procesy, także zapis `ZYCIE.txt`. Brak wyniku dla n = 21, 22, 23 |

Wniosek: długie obliczenia trzeba uruchamiać niezależnie od aplikacji (np. przez Harmonogram zadań Windows). Próba 2 zapisywała co 5 minut liczbę działających procesów w `wyniki\ZYCIE.txt`, żeby było widać, kiedy się kończą.

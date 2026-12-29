// Claude, 29.12.2026: pętla histerezy. Start: dobre kolorowanie z pliku g6. Energia E = złe kliki − h·(czerwone − niebieskie).
// W każdym h: relaksacja w temperaturze zero (ruchy ściśle obniżające E). h: 0 → +H → −H → +H krokiem dh.
// Dobre kolorowania osiągnięte przy h=0 dopisuje do pliku argv[7] (do sprawdzenia, czy są w katalogu).
// Wypisuje (h, M = czerwone − połowa, złe kliki) w punktach charakterystycznych i pole koercji (zmiana znaku M).
#include "wspolne.h"
static long bad;
static void pisz_g6(FILE *o) { char b[4096]; int p = 0, bit = 0, acc = 0; b[p++] = 63 + n;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) { acc = acc * 2 + (int)(R[i] >> j & 1); if (++bit == 6) { b[p++] = 63 + acc; acc = 0; bit = 0; } }
    if (bit) { acc <<= (6 - bit); b[p++] = 63 + acc; } b[p] = 0; fprintf(o, "%s\n", b); }
static void relaks(double h) { for (;;) { double bd = -1e-9; int bu = -1, bv = -1;
    for (int x = 0; x < n; x++) for (int y = x + 1; y < n; y++) { int cz = R[x] >> y & 1; long d = przez(x, y, !cz) - przez(x, y, cz);
        double dE = d - h * (cz ? -2.0 : 2.0); if (dE < bd) { bd = dE; bu = x; bv = y; } }
    if (bu < 0) return; int cz = R[bu] >> bv & 1; bad += przez(bu, bv, !cz) - przez(bu, bv, cz); przeloz(bu, bv); } }
int main(int argc, char **argv) {
    s = atoi(argv[1]); t = atoi(argv[2]); double H = atof(argv[4]), dh = atof(argv[5]); int ile = atoi(argv[6]);
    FILE *f = fopen(argv[3], "r"); char line[4096]; int g = 0; FILE *wy = argc > 7 ? fopen(argv[7], "a") : NULL;
    while (fgets(line, sizeof line, f) && g < ile) {
        if (line[0] < 63) continue; g++; czytaj_g6(line); bad = zle(); double pol = n * (n - 1) / 4.0;
        double M0 = czerwone() - pol, hc_dol = NAN, hc_gora = NAN, Mprev = M0; double Mrem_dol = NAN, Mrem_gora = NAN; long brem_dol = -1, brem_gora = -1; long bad_max = 0;
        int faza = 0;
        for (double h = 0; ; ) {
            relaks(h); double M = czerwone() - pol; if (bad > bad_max) bad_max = bad;
            if (faza == 1 && Mprev > 0 && M <= 0 && isnan(hc_dol)) hc_dol = h;
            if (faza == 2 && Mprev < 0 && M >= 0 && isnan(hc_gora)) hc_gora = h;
            if (faza == 1 && fabs(h) < dh / 2) { Mrem_dol = M; brem_dol = bad; if (bad == 0 && wy) pisz_g6(wy); }
            if (faza == 2 && fabs(h) < dh / 2) { Mrem_gora = M; brem_gora = bad; if (bad == 0 && wy) pisz_g6(wy); }
            Mprev = M;
            if (faza == 0) { h += dh; if (h > H + 1e-9) { faza = 1; h = H; } }
            else if (faza == 1) { h -= dh; if (h < -H - 1e-9) { faza = 2; h = -H; } }
            else { h += dh; if (h > H + 1e-9) break; }
        }
        printf("(%d,%d) n=%d graf %d: M start %+.1f; pozostałość przy h=0: w dół %+.1f (złych klik %ld), w górę %+.1f (złych %ld); pole koercji: %.2f / %.2f; maks. złych klik %ld\n",
               s, t, n, g, M0, Mrem_dol, brem_dol, Mrem_gora, brem_gora, hc_dol, hc_gora, bad_max);
        fflush(stdout);
    }
    return 0;
}

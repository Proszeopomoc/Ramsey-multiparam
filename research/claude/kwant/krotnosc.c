// Claude, 29.12.2026: krotność Ramseya na progu: najmniejsza znaleziona liczba jednobarwnych klik (czerwonych K_s
// + niebieskich K_t) w 2-kolorowaniu K_n, przeszukiwanie z zakazem od losowego startu. Dla n = R zero jest niemożliwe;
// wynik to górne oszacowanie minimum („energia stanu podstawowego tuż za progiem”). Użycie: krot s t n P L
#include "wspolne.h"
int main(int argc, char **argv) {
    s = atoi(argv[1]); t = atoi(argv[2]); n = atoi(argv[3]); int P = atoi(argv[4]); long L = atol(argv[5]);
    static int ost[64][64]; long najl = 1L << 60; int hist[64] = {0}; int T = n / 2 + 3;
    for (int p = 0; p < P; p++) {
        losowe(); long bad = zle(), best = bad;
        for (int x = 0; x < n; x++) for (int y = 0; y < n; y++) ost[x][y] = -1000000;
        for (long k = 0; k < L && bad > 0; k++) {
            long bd = 1L << 60; int bu = -1, bv = -1, ile = 0;
            for (int x = 0; x < n; x++) for (int y = x + 1; y < n; y++) {
                int cz = R[x] >> y & 1; long d = przez(x, y, !cz) - przez(x, y, cz);
                if (k - ost[x][y] < T && bad + d >= best) continue;
                if (d < bd) { bd = d; bu = x; bv = y; ile = 1; } else if (d == bd && los() % (++ile) == 0) { bu = x; bv = y; }
            }
            if (bu < 0) break;
            przeloz(bu, bv); bad += bd; ost[bu][bv] = k; if (bad < best) best = bad;
        }
        if (best < najl) najl = best; if (best < 63) hist[best]++;
    }
    printf("(%d,%d) n=%d: najmniejsza liczba złych klik %ld; rozkład najlepszych z %d prób:", s, t, n, najl, P);
    for (int e = 0; e < 63; e++) if (hist[e]) printf(" %d:%d", e, hist[e]); printf(" (limit %ld kroków)\n", L); return 0;
}

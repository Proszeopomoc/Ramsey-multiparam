// Claude, 29.12.2026: lawiny pod naciskiem (wersja 3: naciśnięta krawędź trzymana na stałe; dynamika w temperaturze zero = tylko ruchy ściśle zmniejszające liczbę złych klik, jak w modelu Isinga z polem losowym).
// (opis wersji 1 niżej nieaktualny w części o samonaprawie) Start: dobre (s,t)-kolorowanie (czerwony = krawędzie grafu g6, zakaz czerwonego K_s
// i niebieskiego K_t). Szturchnięcie: przełożenie losowej krawędzi. Potem samonaprawa: w każdym kroku przekładamy krawędź,
// która najbardziej zmniejsza liczbę złych klik (remisy losowo; zakaz ruszania 2 ostatnio przełożonych krawędzi),
// aż złych klik = 0 albo 400 kroków. Wynik lawiny: rozmiar (liczba przełożeń po szturchnięciu) i koniec:
// POWRÓT (dokładnie wyjściowe kolorowanie), NOWE (inne dobre kolorowanie), PORAŻKA (limit kroków).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXK 4000
#define TABU 8
typedef uint64_t u64;
static int n, s, t; static u64 R[64], B[64];
static u64 rng = 88172645463325252ULL;
static u64 los(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return rng; }
static long kliki(const u64 *adj, u64 cand, int k) { // liczba klik rozmiaru k w cand
    if (k == 0) return 1; long c = 0;
    while (cand) { if (__builtin_popcountll(cand) < k) break; int v = __builtin_ctzll(cand); cand &= cand - 1; c += kliki(adj, cand & adj[v], k - 1); }
    return c;
}
static long przez(int u, int v, int czerw) { // złe kliki zawierające u,v w kolorze (zakładając, że uv ma ten kolor)
    return czerw ? kliki(R, R[u] & R[v], s - 2) : kliki(B, B[u] & B[v], t - 2);
}
static void przeloz(int u, int v) { R[u] ^= 1ULL << v; R[v] ^= 1ULL << u; B[u] ^= 1ULL << v; B[v] ^= 1ULL << u; }
static long zle(void) { long c = 0; for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) c += (R[u] >> v & 1) ? przez(u, v, 1) : przez(u, v, 0); return c; }
int main(int argc, char **argv) {
    s = atoi(argv[1]); t = atoi(argv[2]); int ilegr = atoi(argv[4]), ilekr = atoi(argv[5]);
    FILE *f = fopen(argv[3], "r"); char line[4096]; int g = 0;
    long hist[402] = {0}, powrot = 0, nowe = 0, porazka = 0, tot = 0; double suma = 0, sk = 0, resz = 0, pocz = 0; long hk[402] = {0};
    while (fgets(line, sizeof line, f) && g < ilegr) {
        if (line[0] < 63) continue; g++;
        n = line[0] - 63; memset(R, 0, sizeof R); int k = 0, p = 1, bit = 5;
        for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) {
            int b = ((line[p] - 63) >> bit) & 1; if (--bit < 0) { bit = 5; p++; }
            if (b) { R[i] |= 1ULL << j; R[j] |= 1ULL << i; } k++; }
        u64 all = (n == 64) ? ~0ULL : (1ULL << n) - 1;
        for (int i = 0; i < n; i++) B[i] = all & ~R[i] & ~(1ULL << i);
        u64 R0[64]; memcpy(R0, R, sizeof R);
        for (int a = 0; a < ilekr; a++) {
            memcpy(R, R0, sizeof R); for (int i = 0; i < n; i++) B[i] = all & ~R[i] & ~(1ULL << i);
            int pu = los() % n, pv; do pv = los() % n; while (pv == pu);
            przeloz(pu, pv);                                  // nacisk: ta krawędź zostaje przełożona na stałe
            static int ost[64][64]; for (int x = 0; x < n; x++) for (int y = 0; y < n; y++) ost[x][y] = -1000;
            long bad = zle(); int krok = 0; pocz += bad;
            while (bad > 0 && krok < MAXK) {
                long best = 1L << 60; int bu = -1, bv = -1, ile = 0;
                for (int x = 0; x < n; x++) for (int y = x + 1; y < n; y++) {
                    if ((x == pu && y == pv) || (x == pv && y == pu)) continue;
                    int cz = R[x] >> y & 1; long przed = przez(x, y, cz); przeloz(x, y); long po = przez(x, y, !cz); przeloz(x, y);
                    long d = po - przed;
                    if (d < best) { best = d; bu = x; bv = y; ile = 1; } else if (d == best && los() % (++ile) == 0) { bu = x; bv = y; }
                }
                if (bu < 0 || best >= 0) break;                 // temperatura zero: tylko ruchy ściśle poprawiające
                przeloz(bu, bv); bad += best; krok++; ost[bu][bv] = krok;
            }
            tot++;
            if (bad > 0) { porazka++; resz += bad; hk[krok < 401 ? krok : 401]++; continue; }
            int odl = 0; for (int x = 0; x < n; x++) odl += __builtin_popcountll(R[x] ^ R0[x]); odl /= 2;  // trwale zmienione krawędzie (z naciśniętą)
            if (odl == 1) powrot++; else nowe++;
            suma += odl; sk += krok; hist[odl < 401 ? odl : 401]++;
        }
    }
    long ok = powrot + nowe;
    printf("  szkoda od razu po nacisku: śr. %.2f złych klik; utknięte (metastabilne): %.1f%%, śr. resztkowych złych klik %.2f; rozkład długości lawiny utkniętych (kroki:liczba):",
           pocz / tot, 100.0 * porazka / tot, porazka ? resz / porazka : 0); for (int i = 0; i <= 401; i++) if (hk[i]) printf(" %d:%ld", i, hk[i]); printf("\n");
    printf("(%d,%d) %s: grafów %d, nacisków %ld; nowe rozwiązanie %.1f%% (krawędź miękka, bez lawiny: %.1f%%), utknięte %.1f%%; "
           "śr. lawina udana (zmienione krawędzie) %.2f, kroków %.1f\n", s, t, argv[3], g, tot, 100.0 * ok / tot, 100.0 * powrot / tot,
           100.0 * porazka / tot, ok ? suma / ok : 0, ok ? sk / ok : 0);
    printf("  rozkład lawin udanych (zmienione krawędzie:liczba):"); for (int i = 0; i <= 400; i++) if (hist[i]) printf(" %d:%ld", i, hist[i]); printf("\n");
    return 0;
}

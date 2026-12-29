// Claude, 29.12.2026: luz (rekonfiguracja) dobrych (s,t)-kolorowań, weryfikacja liczb GPT i test H-luz (M. Machura).
// Dla każdego grafu z katalogu (g6, czerwone = krawędzie grafu):
//  L1  = liczba pojedynczych przełożeń zachowujących dobroć (krawędzie miękkie);
//  L2x = liczba par (czerwona, niebieska) przełożonych naraz z zachowaniem dobroci; w tym par, w których obie krawędzie
//        są twarde (wzajemne odblokowanie) i par twarda+miękka;
//  C4  = liczba wymian w pętli naprzemiennej a-b(cz)-c(nb)-d(cz)-a(nb): zamiana kolorów 4 krawędzi zachowuje wszystkie
//        stopnie; liczymy te, które zachowują dobroć (H-luz: kryształ = 0).
// Opcja „usun k”: dodatkowo średnie L1 po wszystkich podgrafach z usuniętym 1 (k=1) lub 2 (k=2) wierzchołkami.
// Użycie: luz s t plik.g6 [limit] [k]   (plik może być .gz przez zcat | luz s t - ...)
#include "../kwant/wspolne.h"
static void fl(int u, int v) { R[u] ^= 1ULL << v; R[v] ^= 1ULL << u; B[u] ^= 1ULL << v; B[v] ^= 1ULL << u; }
static int ok_e(int u, int v) { int cz = R[u] >> v & 1; return przez(u, v, cz) == 0; }   // brak złej kliki przez uv
static long L1(void) { long c = 0; for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) { fl(u, v); c += ok_e(u, v); fl(u, v); } return c; }
int main(int argc, char **argv) {
    s = atoi(argv[1]); t = atoi(argv[2]); FILE *f = strcmp(argv[3], "-") ? fopen(argv[3], "r") : stdin;
    long lim = argc > 4 ? atol(argv[4]) : 1L << 40; int k = argc > 5 ? atoi(argv[5]) : 0;
    static char line[4096]; long g = 0, H[200] = {0}; double sL1 = 0, sL2 = 0, sTT = 0, sTM = 0, sC4 = 0, zC4 = 0, sd1 = 0, sd2 = 0; long nd1 = 0, nd2 = 0; int nn = 0;
    while (g < lim && fgets(line, sizeof line, f)) {
        line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue; czytaj_g6(line); odB(); nn = n; g++;
        static int soft[64][64]; long l1 = 0;
        for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) { fl(u, v); soft[u][v] = ok_e(u, v); fl(u, v); l1 += soft[u][v]; }
        sL1 += l1; H[l1 < 199 ? l1 : 199]++;
        // pary czerwona+niebieska
        long l2 = 0, tt = 0, tm = 0;
        for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) if (R[a] >> b & 1)
            for (int c = 0; c < n; c++) for (int d = c + 1; d < n; d++) if (!(R[c] >> d & 1)) {
                fl(a, b); fl(c, d); int ok = ok_e(a, b) && ok_e(c, d); fl(a, b); fl(c, d);
                if (ok) { l2++; int h = !soft[a][b] + !soft[c][d]; if (h == 2) tt++; else if (h == 1) tm++; }
            }
        sL2 += l2; sTT += tt; sTM += tm;
        // pętle naprzemienne długości 4 (każdy cykl liczony raz: a najmniejszy, ab czerwona)
        long c4 = 0;
        for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) if (R[a] >> b & 1)
            for (int c = a + 1; c < n; c++) if (c != b && !(R[b] >> c & 1))
                for (int d = a + 1; d < n; d++) if (d != b && d != c && (R[c] >> d & 1) && !(R[d] >> a & 1)) {
                    fl(a, b); fl(b, c); fl(c, d); fl(d, a);
                    int ok = ok_e(a, b) && ok_e(b, c) && ok_e(c, d) && ok_e(d, a);
                    fl(a, b); fl(b, c); fl(c, d); fl(d, a); c4 += ok;
                }
        sC4 += c4; zC4 += (c4 == 0);
        if (k >= 1) {   // usuwanie wierzchołków: L1 podgrafu (wierzchołek usunięty = izolowany z obu kolorów)
            u64 R0[64], B0[64]; memcpy(R0, R, sizeof R); memcpy(B0, B, sizeof B);
            for (int x = 0; x < n; x++) {
                for (int i = 0; i < n; i++) { R[i] = R0[i] & ~(1ULL << x); B[i] = B0[i] & ~(1ULL << x); } R[x] = B[x] = 0;
                long c = 0; for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) if (u != x && v != x) { fl(u, v); c += ok_e(u, v); fl(u, v); }
                sd1 += c; nd1++;
                if (k >= 2) for (int y = x + 1; y < n; y++) {
                    for (int i = 0; i < n; i++) { R[i] = R0[i] & ~(1ULL << x) & ~(1ULL << y); B[i] = B0[i] & ~(1ULL << x) & ~(1ULL << y); } R[x] = B[x] = R[y] = B[y] = 0;
                    long c2 = 0; for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) if (u != x && v != x && u != y && v != y) { fl(u, v); c2 += ok_e(u, v); fl(u, v); }
                    sd2 += c2; nd2++;
                }
            }
            memcpy(R, R0, sizeof R); memcpy(B, B0, sizeof B);
        }
    }
    int m = nn * (nn - 1) / 2;
    printf("(%d,%d) n=%d grafów %ld: L1 średnio %.3f (%.3f%% krawędzi), rozkład L1:", s, t, nn, g, sL1 / g, 100 * sL1 / g / m);
    for (int i = 0; i < 200; i++) if (H[i]) printf(" %d:%ld", i, H[i]);
    printf("\n   L2 (cz+nb) średnio %.2f, w tym twarda+twarda %.0f łącznie, twarda+miękka %.0f łącznie; C4 (wymiana w pętli) średnio %.2f, grafów bez C4: %.0f\n",
           sL2 / g, sTT, sTM, sC4 / g, zC4);
    if (k >= 1) printf("   usunięcie 1 wierzchołka: L1 średnio %.3f (%ld przypadków)", sd1 / nd1, nd1);
    if (k >= 2) printf("; usunięcie 2: L1 średnio %.3f (%ld przypadków)", sd2 / nd2, nd2);
    if (k >= 1) printf("\n");
    return 0;
}

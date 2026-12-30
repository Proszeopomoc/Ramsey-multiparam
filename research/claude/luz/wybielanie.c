// Claude, 30.12.2026: "wybielanie" (whitening) kolorowań Ramseya — standardowe narzędzie z fizyki problemów CSP
// (Parisi 2002; Maneva–Mossel–Wainwright 2007; Zdeborová 2008, arXiv:0806.4112).
// Krawędź dostaje gwiazdkę (*, wolna), gdy żaden zakazany zbiór (czerwona K_s / niebieska K_t) nie wymusza jej koloru,
// przy czym zbiór zawierający krawędź z gwiazdką już niczego nie wymusza. Powtarzamy do punktu stałego.
// Pierwsza runda = krawędzie miękkie (L1). Punkt stały = "rdzeń": krawędzie bez gwiazdki są zamrożone w całej składowej
// (rdzeń jest stały wzdłuż ciągu zmian pojedynczych krawędzi — Zdeborová 2008, rozdz. 4.1.2).
// Użycie: ./wyb s t plik.g6 [-g]   (-g: wiersz na graf: "G indeks L1 gwiazdki")
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;
static int n, s, t;
static u64 R[64], B[64], S[64];           // czerwone, niebieskie, gwiazdki

static int klika(const u64 *A, u64 W, int k) {
    if (k <= 0) return 1;
    if (__builtin_popcountll(W) < k) return 0;
    while (W) { int i = __builtin_ctzll(W); W &= W - 1; if (klika(A, A[i] & W, k - 1)) return 1; }
    return 0;
}
static int czytaj(const char *l) {
    const unsigned char *p = (const unsigned char *)l; n = p[0] - 63; if (n < 1 || n > 64) return 0; p++;
    memset(R, 0, sizeof R); int k = 0, bit = 0, x = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) {
        if (bit == 0) { x = *p++ - 63; bit = 6; }
        bit--; if ((x >> bit) & 1) { R[i] |= 1ULL << j; R[j] |= 1ULL << i; } k++;
    }
    u64 full = (n == 64) ? ~0ULL : ((1ULL << n) - 1);
    for (int i = 0; i < n; i++) B[i] = (full ^ R[i]) & ~(1ULL << i);
    return 1;
}
int main(int argc, char **argv) {
    s = atoi(argv[1]); t = atoi(argv[2]); FILE *f = fopen(argv[3], "r"); int naGraf = argc > 4 && !strcmp(argv[4], "-g");
    static char l[1 << 16]; long g = 0; long hist[2100] = {0}, histR[2100] = {0}; long trywialny = 0, zamrozony = 0, kask = 0;
    double sumaGw = 0;
    while (fgets(l, sizeof l, f)) {
        if (l[0] < 63) continue; if (!czytaj(l)) continue;
        memset(S, 0, sizeof S); int m = n * (n - 1) / 2, gw = 0, L1 = -1;
        for (;;) {
            u64 Rn[64], Bn[64];
            for (int i = 0; i < n; i++) { Rn[i] = R[i] & ~S[i]; Bn[i] = B[i] & ~S[i]; }
            int nowe = 0; static int nu[2100], nv[2100];
            for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) {
                if (S[u] >> v & 1) continue;
                int wym = (R[u] >> v & 1) ? klika(Bn, Bn[u] & Bn[v], t - 2) : klika(Rn, Rn[u] & Rn[v], s - 2);
                if (!wym) { nu[nowe] = u; nv[nowe] = v; nowe++; }
            }
            if (L1 < 0) L1 = nowe;
            if (!nowe) break;
            for (int k = 0; k < nowe; k++) { S[nu[k]] |= 1ULL << nv[k]; S[nv[k]] |= 1ULL << nu[k]; }
            gw += nowe;
        }
        hist[gw]++; histR[gw - L1]++; sumaGw += (double)gw / m;
        if (gw == m) trywialny++; if (gw == 0) zamrozony++; if (gw > L1) kask++;
        if (naGraf) printf("G %ld %d %d\n", g, L1, gw);
        g++;
    }
    int m = n * (n - 1) / 2;
    printf("rodzina (%d,%d,%d): grafów %ld, krawędzi %d\n", s, t, n, g, m);
    printf("rdzeń trywialny (wszystko wolne, „ciecz”): %ld (%.4f) | całkiem zamrożone (0 gwiazdek): %ld (%.4f)\n",
           trywialny, (double)trywialny / g, zamrozony, (double)zamrozony / g);
    printf("średni udział wolnych krawędzi po wybielaniu: %.4f | grafów, w których wybielanie uwalnia więcej niż L1 (kaskada): %ld (%.4f)\n",
           sumaGw / g, kask, (double)kask / g);
    printf("rozkład liczby gwiazdek (wolnych):");
    for (int k = 0; k <= m; k++) if (hist[k]) printf(" %d:%ld", k, hist[k]);
    printf("\nrozkład przyrostu gwiazdek ponad L1:");
    for (int k = 0; k <= m; k++) if (histR[k]) printf(" %d:%ld", k, histR[k]);
    printf("\n");
}

// Autor: Claude, 24.12.2026. Sekwencyjne Monte Carlo z selekcją (populacja + resampling, jak PERM/„go with the winners”)
// dla liczby N(n) oznakowanych 2-kolorowań K_n bez czerwonej K_s i bez niebieskiej K_t, dla wszystkich n naraz.
// P cząstek (kolorowań) rośnie krawędź po krawędzi; waga mnoży się przez liczbę dopuszczalnych kolorów krawędzi.
// Gdy efektywna liczebność populacji (ESS) spada poniżej P/2, losujemy nową populację proporcjonalnie do wag.
// Iloczyn średnich wag jest bezstronnym estymatorem N(n) (standardowa własność SMC).
// Tryb wierzchołkowy (od wierzchołka VW): cząstka wylicza DFS-em wszystkie dopuszczalne kolorowania krawędzi nowego
// wierzchołka (dokładna liczba potomków K, do limitu CAP), mnoży wagę przez K i wybiera jednego potomka jednostajnie.
// Gdy potomków jest więcej niż CAP, wraca do trybu krawędziowego dla tej cząstki i tego wierzchołka.
// Użycie: ./populacja s t nmax P ziarno [VW [CAP]]
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef unsigned __int128 u128;
static int S, T, NMAX;
static uint64_t rs = 88172645463325252ull;
static inline uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static inline double urand(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }
static int popc(u128 x) { return __builtin_popcountll((uint64_t)x) + __builtin_popcountll((uint64_t)(x >> 64)); }
static int has_clique(u128 P, int k, const u128 *adj) {
    if (k == 0) return 1;
    if (popc(P) < k) return 0;
    while (P) {
        int v = (uint64_t)P ? __builtin_ctzll((uint64_t)P) : 64 + __builtin_ctzll((uint64_t)(P >> 64));
        P &= ~((u128)1 << v);
        if (has_clique(P & adj[v], k - 1, adj)) return 1;
    }
    return 0;
}
static u128 *gR, *gB; static int gv; static long long gcnt, gcap; static uint64_t gpickidx, gpickmask; static int gpicking;
static void ext_dfs(int u, uint64_t red) {
    if (gcnt > gcap) return;
    if (u == gv) { if (gpicking && (uint64_t)gcnt == gpickidx) gpickmask = red; gcnt++; return; }
    u128 mask = ((u128)1 << u) - 1;
    for (int c = 0; c < 2; c++) {
        u128 *A = c ? gR : gB; int k = c ? S : T;
        if (has_clique(A[gv] & A[u] & mask, k - 2, A)) continue;
        A[gv] |= (u128)1 << u; A[u] |= (u128)1 << gv;
        ext_dfs(u + 1, red | ((uint64_t)c << u));
        A[gv] &= ~((u128)1 << u); A[u] &= ~((u128)1 << gv);
        if (gcnt > gcap) return;
    }
}
int main(int argc, char **argv) {
    S = atoi(argv[1]); T = atoi(argv[2]); NMAX = atoi(argv[3]); long P = atol(argv[4]);
    rs ^= (uint64_t)atoll(argv[5]) * 0x9E3779B97F4A7C15ull; if (!rs) rs = 1;
    size_t row = (size_t)NMAX;                       // R i B: P x NMAX słów 128-bitowych
    u128 *R = calloc(P * row, sizeof(u128)), *B = calloc(P * row, sizeof(u128));
    u128 *R2 = malloc(P * row * sizeof(u128)), *B2 = malloc(P * row * sizeof(u128));
    double *w = malloc(P * sizeof(double)); long *pick = malloc(P * sizeof(long));
    for (long i = 0; i < P; i++) w[i] = 1;
    long double logC = 0; long resamples = 0;
    printf("# s=%d t=%d P=%ld\n# n log10_N N ESS_po_wierzcholku resamplingow\n", S, T, P);
    printf("1 0 1 %ld 0\n", P);
    int VW = argc > 6 ? atoi(argv[6]) : 1000; long long CAP = argc > 7 ? atoll(argv[7]) : 1000000;
    char *vdone = calloc(P, 1);
    for (int v = 1; v < NMAX; v++) {
        if (v >= VW) {                           // tryb wierzchołkowy
            for (long i = 0; i < P; i++) {
                vdone[i] = 0; if (w[i] == 0) continue;
                gR = R + i * row; gB = B + i * row; gv = v; gcnt = 0; gcap = CAP; gpicking = 0;
                ext_dfs(0, 0);
                if (gcnt > CAP) continue;          // za dużo potomków: ta cząstka idzie trybem krawędziowym
                vdone[i] = 1;
                if (gcnt == 0) { w[i] = 0; continue; }
                long long K = gcnt; gpickidx = rnd() % (uint64_t)K; gcnt = 0; gpicking = 1; ext_dfs(0, 0);
                for (int u = 0; u < v; u++) {
                    if ((gpickmask >> u) & 1) { gR[v] |= (u128)1 << u; gR[u] |= (u128)1 << v; }
                    else { gB[v] |= (u128)1 << u; gB[u] |= (u128)1 << v; }
                }
                w[i] *= (double)K;
            }
        } else memset(vdone, 0, P);
        for (int u = 0; u < v; u++) {
            u128 mask = ((u128)1 << u) - 1;
            for (long i = 0; i < P; i++) {
                if (w[i] == 0 || vdone[i]) continue;
                u128 *Ri = R + i * row, *Bi = B + i * row;
                int ok1 = !has_clique(Ri[v] & Ri[u] & mask, S - 2, Ri);
                int ok0 = !has_clique(Bi[v] & Bi[u] & mask, T - 2, Bi);
                int k = ok0 + ok1;
                if (!k) { w[i] = 0; continue; }
                int c = (k == 2) ? (int)(rnd() & 1) : ok1;
                if (c) { Ri[v] |= (u128)1 << u; Ri[u] |= (u128)1 << v; } else { Bi[v] |= (u128)1 << u; Bi[u] |= (u128)1 << v; }
                w[i] *= k;
            }
            double sw = 0, sw2 = 0; for (long i = 0; i < P; i++) { sw += w[i]; sw2 += w[i] * w[i]; }
            if (sw == 0) { for (int n = v + 1; n <= NMAX; n++) printf("%d -inf 0 0 %ld\n", n, resamples); return 0; }
            double ess = sw * sw / sw2;
            int last = (u == v - 1);
            if (last) {   // koniec wierzchołka v: estymator N(v+1)
                long double logN = logC + logl(sw / P);
                printf("%d %.6Lf %.6Le %.0f %ld\n", v + 1, logN / logl(10), expl(logN), ess, resamples);
                fflush(stdout);
            }
            if ((ess < P / 2.0 && v < VW) || last) {          // resampling systematyczny
                logC += logl(sw / P); resamples++;
                double step = sw / P, x = urand() * step, acc = 0; long j = 0;
                for (long i = 0; i < P; i++) {
                    acc += w[i];
                    while (j < P && x < acc) { pick[j++] = i; x += step; }
                }
                while (j < P) pick[j++] = P - 1;
                for (long i = 0; i < P; i++) {
                    memcpy(R2 + i * row, R + pick[i] * row, row * sizeof(u128));
                    memcpy(B2 + i * row, B + pick[i] * row, row * sizeof(u128));
                    w[i] = 1;
                }
                u128 *t; t = R; R = R2; R2 = t; t = B; B = B2; B2 = t;
            }
        }
    }
    return 0;
}

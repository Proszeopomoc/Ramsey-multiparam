// Claude, 30.12.2026: test hipotezy (a): czy lokalne wyszukiwanie najłatwiej znajduje grafy-ciecz?
// Wyżarzanie na kolorowaniach K_n: energia = #czerwonych K_s + #niebieskich K_t; ruch = zmiana jednej krawędzi.
// Każdy przebieg startuje z losowego kolorowania; po znalezieniu E = 0 wypisuje graf (g6) i zaczyna od nowa.
// Użycie: ./szukaj s t n sekundy ziarno T > znalezione.g6
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
typedef uint64_t u64;
static int n, s, t; static u64 R[64], B[64];
static u64 rng; static inline u64 xr(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return rng; }
static long kliki(const u64 *A, u64 W, int k) {     // liczba klik rozmiaru k w W
    if (k == 0) return 1; long c = 0;
    while (W) { int i = __builtin_ctzll(W); W &= W - 1; if (__builtin_popcountll(W) + 1 < k) break; c += kliki(A, A[i] & W, k - 1); }
    return c;
}
static long delta(int u, int v) {   // zmiana energii po zmianie koloru uv
    if (R[u] >> v & 1) return kliki(B, B[u] & B[v], t - 2) - kliki(R, R[u] & R[v], s - 2);
    return kliki(R, R[u] & R[v], s - 2) - kliki(B, B[u] & B[v], t - 2);
}
static void flip(int u, int v) { R[u] ^= 1ULL << v; R[v] ^= 1ULL << u; B[u] ^= 1ULL << v; B[v] ^= 1ULL << u; }
static void wypisz(void) {
    char out[2200]; int p = 0, bit = 0, x = 0; out[p++] = 63 + n;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) {
        x = (x << 1) | (int)(R[i] >> j & 1); bit++;
        if (bit == 6) { out[p++] = 63 + x; bit = 0; x = 0; }
    }
    if (bit) { x <<= 6 - bit; out[p++] = 63 + x; }
    out[p] = 0; puts(out); fflush(stdout);
}
int main(int argc, char **argv) {
    s = atoi(argv[1]); t = atoi(argv[2]); n = atoi(argv[3]); double sek = atof(argv[4]); rng = 88172645463325252ULL ^ atoll(argv[5]);
    double T = atof(argv[6]); clock_t start = clock(); long znal = 0, prob = 0;
    while ((double)(clock() - start) / CLOCKS_PER_SEC < sek) {
        for (int i = 0; i < n; i++) { R[i] = 0; B[i] = 0; }
        for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) {
            if (xr() % (s + t) < (u64)s) { R[i] |= 1ULL << j; R[j] |= 1ULL << i; } else { B[i] |= 1ULL << j; B[j] |= 1ULL << i; }
        }
        long E = 0;   // energia startowa: liczymy przez sumę po krawędziach / C(k,2)
        { long er = 0, eb = 0; for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) {
            if (R[u] >> v & 1) er += kliki(R, R[u] & R[v], s - 2); else eb += kliki(B, B[u] & B[v], t - 2); }
          E = er / (s * (s - 1) / 2) + eb / (t * (t - 1) / 2); }
        prob++;
        for (long krok = 0; krok < 20000000 && E > 0; krok++) {
            int u = xr() % n, v = xr() % n; if (u == v) continue;
            long d = delta(u, v);
            if (d <= 0 || (double)(xr() % 1000000) / 1e6 < exp(-d / T)) { flip(u, v); E += d; }
        }
        if (E == 0) { wypisz(); znal++; }
    }
    fprintf(stderr, "przebiegów %ld, znalezionych %ld\n", prob, znal);
}

// Autor: Claude, 24.12.2026. Estymator Knutha (1975) liczby oznakowanych 2-kolorowań K_n bez czerwonej K_s
// i bez niebieskiej K_t, dla wszystkich n naraz, oraz dokładny licznik DFS dla małych n.
// Kolorowanie budujemy krawędź po krawędzi: wierzchołek v = 1, 2, ..., kolejno krawędzie (v,0), (v,1), ..., (v,v-1).
// Każdy kolor krawędzi, który nie domyka jednobarwnej kliki, to „dziecko”. Losowa ścieżka: wybieramy dziecko
// jednostajnie i mnożymy wagę przez liczbę dzieci. Waga po domknięciu wierzchołka n-1 to bezstronny estymator N(n).
// Użycie: ./knuth s t nmax probki ziarno     (estymator)
//         ./knuth s t nmax dokladnie          (pełny DFS, tylko małe n)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef unsigned __int128 u128;
static int S, T, NMAX, C5 = 0;
static u128 R[64], B[64];   // R[v]: czerwoni sąsiedzi v, B[v]: niebiescy
static uint64_t rs = 88172645463325252ull;
static inline uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static int popc(u128 x) { return __builtin_popcountll((uint64_t)x) + __builtin_popcountll((uint64_t)(x >> 64)); }
// czy zbiór P zawiera klikę rozmiaru k w grafie G (adj)
static int has_clique(u128 P, int k, u128 *adj) {
    if (k == 0) return 1;
    if (popc(P) < k) return 0;
    while (P) {
        int v = (uint64_t)P ? __builtin_ctzll((uint64_t)P) : 64 + __builtin_ctzll((uint64_t)(P >> 64));
        P &= ~((u128)1 << v);
        if (has_clique(P & adj[v], k - 1, adj)) return 1;
    }
    return 0;
}
// czy krawędź (v,u) w kolorze c domyka jednobarwną klikę; v jest nowym wierzchołkiem, sąsiedzi spośród 0..u-1 już ustaleni
static int closes(int v, int u, int c) {
    u128 *A = c ? R : B; int k = c ? S : T;
    u128 mask = ((u128)1 << u) - 1;           // wierzchołki 0..u-1 (krawędzie v z nimi już ustalone)
    u128 P = A[v] & A[u] & mask;              // wspólni sąsiedzi w kolorze c
    return has_clique(P, k - 2, A);
}
static inline void setc(int v, int u, int c) { if (c) { R[v] |= (u128)1 << u; R[u] |= (u128)1 << v; } else { B[v] |= (u128)1 << u; B[u] |= (u128)1 << v; } }
static inline void clr(int v, int u) { R[v] &= ~((u128)1 << u); R[u] &= ~((u128)1 << v); B[v] &= ~((u128)1 << u); B[u] &= ~((u128)1 << v); }

static int c5_closes(int v, int u, int c) {
    u128 mask = ((u128)1 << u) - 1, Nv = R[v] & mask, Nu = R[u] & mask;
    for (int a = 0; a < u; a++) for (int b = a + 1; b < u; b++) for (int d = b + 1; d < u; d++) {
        int V[5] = {v, u, a, b, d}, deg[5] = {0};
        for (int i = 0; i < 5; i++) for (int j = i + 1; j < 5; j++) {
            int e; if (i == 0 && j == 1) e = c; else e = (int)((R[V[i]] >> V[j]) & 1);
            if (e) { deg[i]++; deg[j]++; }
        }
        int ok = 1; for (int i = 0; i < 5; i++) if (deg[i] != 2) ok = 0;
        if (ok) {  // 2-regularny na 5 wierzchołkach to C5 albo K3+K2; K3+K2 ma trójkąt: sprawdzamy spójność przez liczbę trójkątów
            int tri = 0;
            for (int i = 0; i < 5; i++) for (int j = i + 1; j < 5; j++) for (int l = j + 1; l < 5; l++) {
                int e1 = (i == 0 && j == 1) ? c : (int)((R[V[i]] >> V[j]) & 1);
                int e2 = (i == 0 && l == 1) ? c : (int)((R[V[i]] >> V[l]) & 1);
                int e3 = (j == 0 && l == 1) ? c : (int)((R[V[j]] >> V[l]) & 1);
                tri += e1 && e2 && e3;
            }
            if (!tri) return 1;
        }
    }
    (void)Nv; (void)Nu; return 0;
}
static unsigned long long cnt[64];
static void dfs(int v, int u) {           // dokładny licznik
    if (u == v) { cnt[v + 1]++; if (v + 1 == NMAX) return; dfs(v + 1, 0); return; }
    for (int c = 0; c < 2; c++) if (!closes(v, u, c) && !(C5 && c5_closes(v, u, c))) { setc(v, u, c); dfs(v, u + 1); clr(v, u); }
}
int main(int argc, char **argv) {
    S = atoi(argv[1]); T = atoi(argv[2]); NMAX = atoi(argv[3]);
    if (NMAX > 120) return 1;
    if (getenv("C5")) C5 = atoi(getenv("C5"));
    if (!strcmp(argv[4], "dokladnie")) {
        memset(R, 0, sizeof R); memset(B, 0, sizeof B); cnt[1] = 1; dfs(1, 0);
        for (int n = 1; n <= NMAX; n++) printf("%d %llu\n", n, cnt[n]);
        return 0;
    }
    long long M = atoll(argv[4]); rs ^= (uint64_t)atoll(argv[5]) * 0x9E3779B97F4A7C15ull; if (!rs) rs = 1;
    // sumy wag w skali log: przechowujemy sumę wag jako long double (wagi to potęgi 2 ≤ 2^(n(n-1)/2), mieszczą się)
    static long double sum[121], sum2[121]; static long long alive[121];
    for (long long it = 0; it < M; it++) {
        memset(R, 0, sizeof R); memset(B, 0, sizeof B);
        long double w = 1; int dead = 0;
        for (int v = 1; v < NMAX && !dead; v++) {
            for (int u = 0; u < v; u++) {
                int ok0 = !closes(v, u, 0), ok1 = !closes(v, u, 1);
                int k = ok0 + ok1;
                if (!k) { dead = 1; break; }
                int c = (k == 2) ? (int)(rnd() & 1) : ok1;
                setc(v, u, c); w *= k;
            }
            if (!dead) { sum[v + 1] += w; sum2[v + 1] += w * w; alive[v + 1]++; }
        }
    }
    for (int n = 2; n <= NMAX; n++) {
        long double mean = sum[n] / M, var = sum2[n] / M - mean * mean; if (var < 0) var = 0;
        long double se = sqrtl(var / M);
        printf("%d %.6Le %.3Le %lld\n", n, mean, mean > 0 ? se / mean : 0.0L, alive[n]);
    }
    return 0;
}

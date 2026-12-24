// Autor: Claude, 24.12.2026. Dla każdego grafu (graph6, czerwone krawędzie) z wejścia: dokładna liczba sposobów
// dołożenia jednego wierzchołka bez czerwonej K_s, niebieskiej K_t (i opcjonalnie indukowanego C5), do limitu CAP.
// Użycie: ./rozszerzenia s t CAP [C5] < plik.g6     wypisuje: liczba (albo >CAP)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128;
static int S, T, N, C5; static long long cnt, cap; static u128 R[64], B[64];
static int popc(u128 x) { return __builtin_popcountll((uint64_t)x) + __builtin_popcountll((uint64_t)(x >> 64)); }
static int has_clique(u128 P, int k, const u128 *adj) {
    if (k == 0) return 1; if (popc(P) < k) return 0;
    while (P) { int v = (uint64_t)P ? __builtin_ctzll((uint64_t)P) : 64 + __builtin_ctzll((uint64_t)(P >> 64));
        P &= ~((u128)1 << v); if (has_clique(P & adj[v], k - 1, adj)) return 1; }
    return 0;
}
static int c5(int v, int u, int c, u128 mask) {
    u128 Nv = R[v] & mask, Nu = R[u] & mask;
    if (c) { u128 A = Nu & ~Nv, W = Nv & ~Nu, Bs = mask & ~Nu & ~Nv;
        for (int a = 0; a < u; a++) if ((A >> a) & 1) for (int w = 0; w < u; w++) if (((W & ~R[a]) >> w) & 1) if (Bs & R[a] & R[w]) return 1;
    } else { u128 X0 = Nv & Nu, Y0 = Nv & ~Nu, Z0 = Nu & ~Nv;
        for (int x = 0; x < u; x++) if ((X0 >> x) & 1) { u128 Zs = Z0 & ~R[x];
            for (int y = 0; y < u; y++) if (((Y0 & ~R[x]) >> y) & 1) if (Zs & R[y]) return 1; } }
    return 0;
}
static void dfs(int u) {
    if (cnt > cap) return;
    if (u == N) { cnt++; return; }
    u128 mask = ((u128)1 << u) - 1; int v = N;
    for (int c = 0; c < 2; c++) {
        u128 *A = c ? R : B; int k = c ? S : T;
        if (has_clique(A[v] & A[u] & mask, k - 2, A)) continue;
        if (C5 && c5(v, u, c, mask)) continue;
        A[v] |= (u128)1 << u; A[u] |= (u128)1 << v; dfs(u + 1); A[v] &= ~((u128)1 << u); A[u] &= ~((u128)1 << v);
    }
}
int main(int argc, char **argv) {
    S = atoi(argv[1]); T = atoi(argv[2]); cap = atoll(argv[3]); C5 = argc > 4 ? atoi(argv[4]) : 0;
    char line[4096];
    while (fgets(line, sizeof line, stdin)) {
        char *g = strtok(line, " \n"); if (!g) continue;
        N = g[0] - 63; memset(R, 0, sizeof R); memset(B, 0, sizeof B);
        int k = 0; const char *p = g + 1; int bits = 0, val = 0;
        for (int j = 1; j < N; j++) for (int i = 0; i < j; i++) {
            if (!bits) { val = *p++ - 63; bits = 6; }
            int e = (val >> (--bits)) & 1;
            if (e) { R[i] |= (u128)1 << j; R[j] |= (u128)1 << i; } else { B[i] |= (u128)1 << j; B[j] |= (u128)1 << i; }
            k++;
        }
        cnt = 0; dfs(0);
        if (cnt > cap) printf(">%lld\n", cap); else printf("%lld\n", cnt);
        fflush(stdout);
    }
    return 0;
}

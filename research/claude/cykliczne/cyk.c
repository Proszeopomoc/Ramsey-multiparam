// Claude, 28.12.2026: największe n, dla którego istnieje cykliczne (circulant) dobre 2-kolorowanie K_n dla (s,t).
// Kolor {x,y} zależy tylko od min(|x-y|, n-|x-y|). Graf jest wierzchołkowo przechodni, więc wystarczy szukać klik przez 0.
// Pełny przegląd wszystkich zbiorów połączeń S ⊆ {1..n/2}.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static int n;
static int klika(u64 *adj, u64 cand, int k) { // czy w cand jest klika rozmiaru k
    if (k == 0) return 1;
    if (__builtin_popcountll(cand) < k) return 0;
    while (cand) {
        int v = __builtin_ctzll(cand); cand &= cand - 1;
        if (klika(adj, cand & adj[v], k - 1)) return 1;
        if (__builtin_popcountll(cand) < k) return 0;
    }
    return 0;
}
static int dobre(u64 mask, int s, int t, u64 *wz) {
    u64 A[64], B[64]; u64 all = (n == 64) ? ~0ULL : ((1ULL << n) - 1);
    for (int v = 0; v < n; v++) { A[v] = 0;
        for (int d = 1; d <= n / 2; d++) if (mask >> (d - 1) & 1) { A[v] |= 1ULL << ((v + d) % n); A[v] |= 1ULL << ((v - d + n) % n); }
        B[v] = all & ~A[v] & ~(1ULL << v); }
    if (klika(A, A[0], s - 1)) return 0;
    if (klika(B, B[0], t - 1)) return 0;
    *wz = mask; return 1;
}
int main(int argc, char **argv) {
    int s = atoi(argv[1]), t = atoi(argv[2]), nmax = atoi(argv[3]); int best = 0; u64 bw = 0;
    for (n = 2; n <= nmax; n++) {
        int h = n / 2; u64 wz = 0, M = 1ULL << h; int ok = 0;
        for (u64 m = 0; m < M && !ok; m++) ok = dobre(m, s, t, &wz);
        printf("(%d,%d) n=%d: %s", s, t, n, ok ? "jest cykliczne" : "brak cyklicznego");
        if (ok) { printf(", S = {"); for (int d = 1; d <= h; d++) if (wz >> (d - 1) & 1) printf(" %d", d); printf(" }"); best = n; bw = wz; }
        printf("\n"); fflush(stdout);
    }
    printf("WYNIK (%d,%d): największe n z cyklicznym = %d, więc R_cyc = %d\n", s, t, best, best + 1);
    return 0;
}

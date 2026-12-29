// Claude, 29.12.2026: linia kryształu dla n <= 128: czy istnieje cykliczne dobre (s,t)-kolorowanie K_n?
// DFS po odległościach d = 1..n/2 (czerwona/niebieska), odcięcia: klika czerwona K_s / niebieska K_t przez 0
// (graf cykliczny jest przechodni wierzchołkowo) oraz okno stopni |czerwonych| <= dR, |niebieskich| <= dB.
// Wynik dokładny (pełny przegląd) albo PRZEKROCZONY CZAS. Sprawdzone zgodnie z cayley.c dla n <= 64.
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
typedef unsigned __int128 W; typedef unsigned long long u64;
static int n, s, t, dR, dB, limit; static W ALL; static long long wezly; static time_t start; static W found;
static inline int pc(W x) { return __builtin_popcountll((u64)x) + __builtin_popcountll((u64)(x >> 64)); }
static inline int ctz(W x) { u64 lo = (u64)x; return lo ? __builtin_ctzll(lo) : 64 + __builtin_ctzll((u64)(x >> 64)); }
static inline W rot(W m, int x) { return x == 0 ? m : (((m << x) | (m >> (n - x))) & ALL); }
static int klika(const W *adj, W cand, int k) {
    if (k == 0) return 1;
    while (cand) { if (pc(cand) < k) return 0; int v = ctz(cand); cand &= cand - 1; if (klika(adj, cand & adj[v], k - 1)) return 1; }
    return 0;
}
static int maKlike(W S, int k) { // klika K_k przez 0 w grafie cyklicznym o zbiorze sąsiadów 0 równym S
    if (pc(S) < k - 1) return 0; static W adj[128]; W T = S;
    while (T) { int x = ctz(T); T &= T - 1; adj[x] = rot(S, x) & S; }
    return klika(adj, S, k - 1);
}
static int dfs(int d, W Rv, W Bv) {
    if (++wezly % 100000 == 0 && difftime(time(NULL), start) > limit) return -1;
    if (pc(Rv) > dR || pc(Bv) > dB) return 0;
    if (d > n / 2) { found = Rv; return 1; }
    W c = ((W)1 << d) | ((W)1 << (n - d)); int r;
    if (!(d == 1 && s == t)) { if (pc(Bv | c) <= dB && !maKlike(Bv | c, t)) { r = dfs(d + 1, Rv, Bv | c); if (r) return r; } }
    if (pc(Rv | c) <= dR && !maKlike(Rv | c, s)) { r = dfs(d + 1, Rv | c, Bv); if (r) return r; }
    return 0;
}
int main(int argc, char **argv) {
    s = atoi(argv[1]); t = atoi(argv[2]); dR = atoi(argv[3]); dB = atoi(argv[4]); int a, b; sscanf(argv[5], "%d-%d", &a, &b); limit = atoi(argv[6]);
    for (n = a; n <= b; n++) {
        ALL = (n == 128) ? ~(W)0 : (((W)1 << n) - 1) & ~(W)1; wezly = 0; start = time(NULL);
        int r = dfs(1, 0, 0);
        printf("(%d,%d) n=%d: węzłów %lld, %s", s, t, n, wezly, r == 1 ? "JEST kryształ cykliczny" : r == 0 ? "brak (pełny przegląd)" : "PRZEKROCZONY CZAS");
        if (r == 1) { printf(", czerwone odległości:"); for (int d = 1; d <= n / 2; d++) if ((found >> d) & 1) printf(" %d", d); }
        printf("\n"); fflush(stdout);
    }
    return 0;
}

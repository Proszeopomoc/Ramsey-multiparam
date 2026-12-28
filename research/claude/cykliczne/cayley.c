// Claude, 29.12.2026: czy istnieje dobre (s,t)-kolorowanie K_n będące grafem Cayleya grupy G (kryształ na grupie G)?
// Czerwone krawędzie {x,y}: x^{-1}y ∈ S, S = S^{-1}. Przegląd DFS po klasach {g,g^{-1}} z odcięciem:
// klika czerwona K_s lub niebieska K_t przez jedynkę (graf przechodni wierzchołkowo) oraz okno stopni
// |S| <= dR, n-1-|S| <= dB (z R(s-1,t) i R(s,t-1)). Wynik dokładny (pełny przegląd) albo przekroczenie czasu.
// Wejście: "cyc n" (grupa cykliczna) albo plik z tablicami mnożenia z GAP (format: n id, potem n wierszy tablicy).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <time.h>
typedef uint64_t u64;
static int n, id, s, t, dR, dB, M[64][64], inv[64], cls[64][2], ncls; static u64 found; static long long wezly; static time_t start; static int limit;
static int klika(const u64 *adj, u64 cand, int k) {
    if (k == 0) return 1;
    while (cand) { if (__builtin_popcountll(cand) < k) return 0;
        int v = __builtin_ctzll(cand); cand &= cand - 1;
        if (klika(adj, cand & adj[v], k - 1)) return 1; }
    return 0;
}
static int maKlike(u64 S, int k) { // klika K_k przez jedynkę w grafie Cayleya Cay(G,S)  <=>  K_{k-1} na S
    if (__builtin_popcountll(S) < k - 1) return 0;
    u64 adj[64]; u64 T = S;
    while (T) { int x = __builtin_ctzll(T); T &= T - 1; u64 a = 0, U = S;
        while (U) { int y = __builtin_ctzll(U); U &= U - 1; if (S >> M[inv[x]][y] & 1) a |= 1ULL << y; }
        adj[x] = a; }
    return klika(adj, S, k - 1);
}
static int dfs(int i, u64 R, u64 B, int degR) {
    if (++wezly % 1000000 == 0 && difftime(time(NULL), start) > limit) return -1;
    int degB = (__builtin_popcountll(B));
    if (degR > dR || degB > dB) return 0;
    if (i == ncls) { found = R; return 1; }
    u64 c = 1ULL << cls[i][0] | 1ULL << cls[i][1]; int w = __builtin_popcountll(c), r;
    if (!(i == 0 && s == t)) { // przy s=t pierwszą klasę bez straty ogólności dajemy na czerwono (symetria kolorów)
        if (degB + w <= dB && !maKlike(B | c, t)) { r = dfs(i + 1, R, B | c, degR); if (r) return r; } }
    if (degR + w <= dR && !maKlike(R | c, s)) { r = dfs(i + 1, R | c, B, degR + w); if (r) return r; }
    return 0;
}
static void klasy(void) { int seen[64] = {0}; ncls = 0;
    for (int g = 0; g < n; g++) if (g != id && !seen[g]) { seen[g] = seen[inv[g]] = 1; cls[ncls][0] = g; cls[ncls][1] = inv[g]; ncls++; } }
static void jedna(const char *nazwa) {
    for (int g = 0; g < n; g++) for (int h = 0; h < n; h++) if (M[g][h] == id) inv[g] = h;
    klasy(); found = 0; wezly = 0; start = time(NULL);
    int r = dfs(0, 0, 0, 0);
    printf("(%d,%d) n=%d grupa %s: klas %d, węzłów %lld: %s", s, t, n, nazwa, ncls, wezly,
           r == 1 ? "JEST kryształ" : r == 0 ? "brak (pełny przegląd)" : "PRZEKROCZONY CZAS");
    if (r == 1) { printf(", S ="); for (int g = 0; g < n; g++) if (found >> g & 1) printf(" %d", g); }
    printf("\n"); fflush(stdout);
}
int main(int argc, char **argv) {
    s = atoi(argv[1]); t = atoi(argv[2]); dR = atoi(argv[3]); dB = atoi(argv[4]); limit = atoi(argv[6]);
    if (argv[5][0] == 'c') { // cyc:n1-n2
        int a, b; sscanf(argv[5], "cyc:%d-%d", &a, &b);
        for (n = a; n <= b; n++) { id = 0; for (int g = 0; g < n; g++) for (int h = 0; h < n; h++) M[g][h] = (g + h) % n; jedna("Z_n"); }
        return 0; }
    FILE *f = fopen(argv[5], "r"); char nazwa[64];
    while (fscanf(f, "%d %d %63s", &n, &id, nazwa) == 3) {
        for (int g = 0; g < n; g++) for (int h = 0; h < n; h++) if (fscanf(f, "%d", &M[g][h]) != 1) { printf("BŁĄD wczytywania %s\n", nazwa); return 1; }
        // kontrola: kwadrat łaciński, jedynka, łączność
        for (int g = 0; g < n; g++) { u64 r = 0, k = 0; for (int h = 0; h < n; h++) { r |= 1ULL << M[g][h]; k |= 1ULL << M[h][g]; }
            if (__builtin_popcountll(r) != n || __builtin_popcountll(k) != n || M[id][g] != g || M[g][id] != g) { printf("BŁĄD: %s nie jest grupą\n", nazwa); return 1; } }
        for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) for (int d = 0; d < n; d++)
            if (M[M[a][b]][d] != M[a][M[b][d]]) { printf("BŁĄD: %s nie jest łączne\n", nazwa); return 1; }
        jedna(nazwa); }
    return 0;
}

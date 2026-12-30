// Claude, 29.12.2026: eskalacja (pomysł M. Machury): dla każdej krawędzi e wymuszamy zmianę jej koloru i szukamy najmniejszej
// liczby k DODATKOWYCH zmian przywracających dobroć. Przeszukiwanie naprawy (dokładne): w bieżącym stanie znajdź złą klikę
// (zawiera przełożoną krawędź); każde dobre rozwiązanie musi zmienić jedną z jej krawędzi -> rozgałęzienie po tych krawędziach;
// pogłębianie iteracyjne k = 0..K. Wynik na krawędź: eskalacja 0..K albo >K. Raport: rozkład, średnia, parzystość 1+k.
// Użycie: eskalacja s t plik.g6 limit K
#include "../kwant/wspolne.h"
static void fl(int u, int v) { R[u] ^= 1ULL << v; R[v] ^= 1ULL << u; B[u] ^= 1ULL << v; B[v] ^= 1ULL << u; }
static int FU[16], FV[16], nf;                      // przełożone krawędzie
static int klq[16], kk;                             // znaleziona zła klika
static int znajdz(const u64 *adj, u64 c, int k, int *Q, int d) {   // klika rozmiaru k w c, zapis do Q[d..]
    if (k == 0) return 1;
    while (c) { if (__builtin_popcountll(c) < k) return 0; int v = __builtin_ctzll(c); c &= c - 1; Q[d] = v; if (znajdz(adj, c & adj[v], k - 1, Q, d + 1)) return 1; }
    return 0;
}
static int zla(void) {                              // 1 jeśli jest zła klika (zapisana w klq, kk)
    for (int i = 0; i < nf; i++) {
        int u = FU[i], v = FV[i], cz = R[u] >> v & 1; const u64 *adj = cz ? R : B; int k = cz ? s : t;
        klq[0] = u; klq[1] = v;
        if (znajdz(adj, adj[u] & adj[v], k - 2, klq, 2)) { kk = k; return 1; }
    }
    return 0;
}
static int flipped(int u, int v) { for (int i = 0; i < nf; i++) if ((FU[i] == u && FV[i] == v) || (FU[i] == v && FV[i] == u)) return 1; return 0; }
static int napraw(int budzet) {
    if (!zla()) return 1;
    if (budzet == 0) return 0;
    int Q[16], q = kk; memcpy(Q, klq, sizeof(int) * q);
    for (int i = 0; i < q; i++) for (int j = i + 1; j < q; j++) {
        int a = Q[i], b = Q[j]; if (flipped(a, b)) continue;
        fl(a, b); FU[nf] = a; FV[nf] = b; nf++;
        int ok = napraw(budzet - 1);
        nf--; fl(a, b);
        if (ok) return 1;
    }
    return 0;
}
int main(int argc, char **argv) {
    s = atoi(argv[1]); t = atoi(argv[2]); FILE *f = fopen(argv[3], "r"); long lim = atol(argv[4]); int K = atoi(argv[5]);
    int naKrawedz = argc > 6 && !strcmp(argv[6], "-e");   // -e: wypisz eskalacje kazdej krawedzi, wiersze E g u v k
    static char line[4096]; long H[20] = {0}, g = 0; int nn = 0;
    while (g < lim && fgets(line, sizeof line, f)) {
        line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue; czytaj_g6(line); odB(); nn = n; g++; long Hg[20] = {0};
        for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) {
            fl(u, v); nf = 1; FU[0] = u; FV[0] = v; int e = K + 1;
            for (int k = 0; k <= K; k++) if (napraw(k)) { e = k; break; }
            fl(u, v); nf = 0; H[e]++; Hg[e]++;
            if (naKrawedz) printf("E %ld %d %d %d\n", g - 1, u, v, e);
        }
        if (g <= 3) { printf("  graf %ld:", g); for (int k = 0; k <= K + 1; k++) if (Hg[k]) printf(" %s%d:%ld", k > K ? ">" : "", k > K ? K : k, Hg[k]); printf("\n"); }
    }
    long tot = 0; double sum = 0; for (int k = 0; k <= K + 1; k++) { tot += H[k]; sum += (double)k * H[k]; }
    printf("(%d,%d) n=%d grafów %ld: eskalacja krawędzi:", s, t, nn, g);
    for (int k = 0; k <= K + 1; k++) if (H[k]) printf(" %s%d:%ld (%.2f%%)", k > K ? ">" : "", k > K ? K : k, H[k], 100.0 * H[k] / tot);
    long par = 0, npar = 0; for (int k = 0; k <= K; k++) { if ((1 + k) % 2 == 0) par += H[k]; else npar += H[k]; }
    printf("\n   łączna zmiana 1+k: parzysta %ld, nieparzysta %ld (krawędzie z eskalacją ≤ %d)\n", par, npar, K);
    return 0;
}

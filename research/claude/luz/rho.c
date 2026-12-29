// Claude, 29.12.2026: najmniejsza odległość Hamminga ρ od dobrego kolorowania do innego dobrego (teza GPT: L1=0 ⇒ ρ ≥ 4).
// Siłowo: wszystkie zbiory k krawędzi (k = 2, 3, 4), przełóż, sprawdź kliki przez przełożone krawędzie.
// Użycie: rho s t plik.g6 kmax
#include "../kwant/wspolne.h"
static void fl(int u, int v) { R[u] ^= 1ULL << v; R[v] ^= 1ULL << u; B[u] ^= 1ULL << v; B[v] ^= 1ULL << u; }
static int ok_e(int u, int v) { int cz = R[u] >> v & 1; return przez(u, v, cz) == 0; }
int main(int argc, char **argv) {
    s = atoi(argv[1]); t = atoi(argv[2]); FILE *f = fopen(argv[3], "r"); int K = atoi(argv[4]); static char line[4096];
    while (fgets(line, sizeof line, f)) {
        line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue; czytaj_g6(line); odB();
        int E[2000][2], m = 0; for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) { E[m][0] = u; E[m][1] = v; m++; }
        printf("(%d,%d) n=%d:", s, t, n);
        for (int k = 1; k <= K; k++) {
            long cnt = 0; int ix[8]; for (int i = 0; i < k; i++) ix[i] = i;
            while (1) {
                for (int i = 0; i < k; i++) fl(E[ix[i]][0], E[ix[i]][1]);
                int ok = 1; for (int i = 0; i < k && ok; i++) ok = ok_e(E[ix[i]][0], E[ix[i]][1]);
                for (int i = 0; i < k; i++) fl(E[ix[i]][0], E[ix[i]][1]);
                cnt += ok;
                int i = k - 1; while (i >= 0 && ix[i] == m - k + i) i--; if (i < 0) break; ix[i]++; for (int j = i + 1; j < k; j++) ix[j] = ix[j - 1] + 1;
            }
            printf(" L%d=%ld", k, cnt); fflush(stdout);
        }
        printf("\n");
    }
}

// Claude, 29.12.2026: trudność znalezienia dobrego (s,t)-kolorowania K_n od losowego startu (jak stygnięcie).
// Przeszukiwanie z zakazem: w każdym kroku przekładamy krawędź o najlepszej zmianie liczby złych klik (remisy losowo),
// zakaz cofnięcia przez T kroków (chyba że daje rozwiązanie). Limit kroków L. Dla każdego n: P prób, udział sukcesów
// i mediana liczby kroków udanych prób. Użycie: wyz s t n_od n_do P L
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
static int n, s, t; static u64 R[64], B[64]; static u64 rng = 0x9E3779B97F4A7C15ULL;
static u64 los(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return rng; }
static long kliki(const u64 *adj, u64 c, int k) { if (k == 0) return 1; long r = 0;
    while (c) { if (__builtin_popcountll(c) < k) break; int v = __builtin_ctzll(c); c &= c - 1; r += kliki(adj, c & adj[v], k - 1); } return r; }
static long przez(int u, int v, int cz) { return cz ? kliki(R, R[u] & R[v], s - 2) : kliki(B, B[u] & B[v], t - 2); }
static void przeloz(int u, int v) { R[u] ^= 1ULL << v; R[v] ^= 1ULL << u; B[u] ^= 1ULL << v; B[v] ^= 1ULL << u; }
static int cmp(const void *a, const void *b) { long x = *(long *)a, y = *(long *)b; return (x > y) - (x < y); }
int main(int argc, char **argv) {
    s = atoi(argv[1]); t = atoi(argv[2]); int a = atoi(argv[3]), b = atoi(argv[4]), P = atoi(argv[5]); long L = atol(argv[6]);
    static int ost[64][64];
    for (n = a; n <= b; n++) {
        long kroki[1000]; int ok = 0; int T = n / 2 + 3;
        for (int p = 0; p < P; p++) {
            memset(R, 0, sizeof R); u64 all = (1ULL << n) - 1;
            for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) if (los() & 1) { R[u] |= 1ULL << v; R[v] |= 1ULL << u; }
            for (int u = 0; u < n; u++) B[u] = all & ~R[u] & ~(1ULL << u);
            long bad = 0; for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) bad += przez(u, v, R[u] >> v & 1);
            bad /= (s == 2 ? 1 : 1);   // każda zła klika liczona raz na krawędź -> dzielimy niżej przez C(k,2)
            // przelicz dokładnie: liczba złych klik = suma po krawędziach / C(k,2) dla każdego koloru osobno
            long bc = 0, bb = 0; for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) { if (R[u] >> v & 1) bc += przez(u, v, 1); else bb += przez(u, v, 0); }
            bad = bc / (s * (s - 1) / 2) + bb / (t * (t - 1) / 2);
            for (int x = 0; x < n; x++) for (int y = 0; y < n; y++) ost[x][y] = -1000000;
            long k = 0;
            while (bad > 0 && k < L) {
                long best = 1L << 60; int bu = -1, bv = -1, ile = 0;
                for (int x = 0; x < n; x++) for (int y = x + 1; y < n; y++) {
                    int cz = R[x] >> y & 1; long d = przez(x, y, !cz) - przez(x, y, cz);
                    if (k - ost[x][y] < T && bad + d > 0) continue;
                    if (d < best) { best = d; bu = x; bv = y; ile = 1; } else if (d == best && los() % (++ile) == 0) { bu = x; bv = y; }
                }
                if (bu < 0) break;
                przeloz(bu, bv); bad += best; k++; ost[bu][bv] = k;
            }
            if (bad == 0) kroki[ok++] = k;
        }
        qsort(kroki, ok, sizeof(long), cmp);
        printf("(%d,%d) n=%d: sukces %d/%d, mediana kroków %ld, kwartyle %ld–%ld (limit %ld)\n", s, t, n, ok, P,
               ok ? kroki[ok / 2] : -1, ok ? kroki[ok / 4] : -1, ok ? kroki[(3 * ok) / 4] : -1, L);
        fflush(stdout);
    }
    return 0;
}

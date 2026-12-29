// Claude, 29.12.2026: energia (n+1)-ego atomu. Do dobrego kolorowania K_n dokładamy wierzchołek v; S = jego czerwoni sąsiedzi.
// Złe kliki przez v: czerwone K_{s-1} w S + niebieskie K_{t-1} poza S. Minimalizacja po S przeszukiwaniem z zakazem
// (restarty), wynik = najmniejsza znaleziona liczba (górne oszacowanie minimum; 0 = graf rozszerza się do n+1).
// Użycie: atom s t plik.g6 ile_grafów
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
static int n, s, t; static u64 R[64], B[64]; static u64 rng = 0x2545F4914F6CDD1DULL;
static u64 los(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return rng; }
static long kliki(const u64 *adj, u64 c, int k) { if (k == 0) return 1; long r = 0;
    while (c) { if (__builtin_popcountll(c) < k) break; int v = __builtin_ctzll(c); c &= c - 1; r += kliki(adj, c & adj[v], k - 1); } return r; }
static long f(u64 S, u64 all) { return kliki(R, S, s - 1) + kliki(B, all & ~S, t - 1); }
int main(int argc, char **argv) {
    s = atoi(argv[1]); t = atoi(argv[2]); int ile = atoi(argv[4]); FILE *fp = fopen(argv[3], "r"); char line[4096]; int g = 0;
    long hist[100000] = {0}; long mx = 0; double suma = 0;
    while (fgets(line, sizeof line, fp) && g < ile) {
        if (line[0] < 63) continue; g++; n = line[0] - 63; memset(R, 0, sizeof R); int p = 1, bit = 5;
        for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) { int b = ((line[p] - 63) >> bit) & 1; if (--bit < 0) { bit = 5; p++; } if (b) { R[i] |= 1ULL << j; R[j] |= 1ULL << i; } }
        u64 all = (1ULL << n) - 1; for (int i = 0; i < n; i++) B[i] = all & ~R[i] & ~(1ULL << i);
        long best = 1L << 60;
        for (int rs = 0; rs < 8 && best > 0; rs++) {
            u64 S = los() & all; long cur = f(S, all); int ost[64]; for (int i = 0; i < 64; i++) ost[i] = -1000;
            for (int it = 0; it < 4000 && best > 0; it++) {
                long bd = 1L << 60; int bx = -1, ilew = 0;
                for (int x = 0; x < n; x++) {
                    u64 S2 = S ^ (1ULL << x); long d;
                    if (S >> x & 1) d = -kliki(R, S & R[x], s - 2) + kliki(B, all & ~S2 & B[x], t - 2);
                    else d = kliki(R, S & R[x], s - 2) - kliki(B, all & ~S & B[x] & ~(1ULL << x), t - 2);
                    if (it - ost[x] < 6 && cur + d >= best) continue;
                    if (d < bd) { bd = d; bx = x; ilew = 1; } else if (d == bd && los() % (++ilew) == 0) bx = x;
                }
                if (bx < 0) break;
                S ^= 1ULL << bx; cur += bd; ost[bx] = it; if (cur < best) best = cur;
            }
        }
        if (best < 100000) hist[best]++; if (best > mx) mx = best; suma += best;
    }
    printf("(%d,%d) %s: grafów %d, n+1 = %d; najmniejsza energia dołożonego atomu: śr. %.2f, rozkład (energia:grafów):", s, t, argv[3], g, n + 1, suma / g);
    for (long e = 0; e <= mx && e < 100000; e++) if (hist[e]) printf(" %ld:%ld", e, hist[e]);
    printf("\n"); return 0;
}

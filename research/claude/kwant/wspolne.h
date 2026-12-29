// Claude, 29.12.2026: wspólne procedury (kliki na bitach, wczytywanie g6) dla krotnosc.c, histereza.c, cieplo.c.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef uint64_t u64;
static int n, s, t; static u64 R[64], B[64]; static u64 rng = 0x9E3779B97F4A7C15ULL;
static u64 los(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return rng; }
static double losd(void) { return (los() >> 11) * (1.0 / 9007199254740992.0); }
static long kliki(const u64 *adj, u64 c, int k) { if (k == 0) return 1; long r = 0;
    while (c) { if (__builtin_popcountll(c) < k) break; int v = __builtin_ctzll(c); c &= c - 1; r += kliki(adj, c & adj[v], k - 1); } return r; }
static long przez(int u, int v, int cz) { return cz ? kliki(R, R[u] & R[v], s - 2) : kliki(B, B[u] & B[v], t - 2); }
static void przeloz(int u, int v) { R[u] ^= 1ULL << v; R[v] ^= 1ULL << u; B[u] ^= 1ULL << v; B[v] ^= 1ULL << u; }
static u64 ALL(void) { return n == 64 ? ~0ULL : (1ULL << n) - 1; }
static void odB(void) { u64 a = ALL(); for (int i = 0; i < n; i++) B[i] = a & ~R[i] & ~(1ULL << i); }
static long zle(void) { long bc = 0, bb = 0; for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) { if (R[u] >> v & 1) bc += przez(u, v, 1); else bb += przez(u, v, 0); }
    return bc / (s * (s - 1) / 2) + bb / (t * (t - 1) / 2); }
static long czerwone(void) { long c = 0; for (int i = 0; i < n; i++) c += __builtin_popcountll(R[i]); return c / 2; }
static int czytaj_g6(const char *line) { n = line[0] - 63; memset(R, 0, sizeof R); int p = 1, bit = 5;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) { int b = ((line[p] - 63) >> bit) & 1; if (--bit < 0) { bit = 5; p++; } if (b) { R[i] |= 1ULL << j; R[j] |= 1ULL << i; } }
    odB(); return n; }
static void losowe(void) { memset(R, 0, sizeof R); for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) if (los() & 1) { R[u] |= 1ULL << v; R[v] |= 1ULL << u; } odB(); }

// Klika grafu Paleya P_p (Claude i M. Machura, 28.12.2026). P_p: wierzchołki Z_p, p ≡ 1 mod 4, krawędź gdy x−y jest
// niezerową resztą kwadratową. Graf jest wierzchołkowo przechodni, więc ω(P_p) = 1 + ω(sąsiedztwa 0).
// Dokładne przeszukiwanie z ograniczeniem przez kolorowanie zachłanne (algorytm typu Tomita). Wyjście: p ω(P_p).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXW 64
typedef struct { uint64_t w[MAXW]; } bs;
int m, W, best; bs *adj;
static int cnt(const bs *a) { int c = 0; for (int i = 0; i < W; i++) c += __builtin_popcountll(a->w[i]); return c; }
static void expand(bs P, int size) {
  // kolorowanie zachłanne P, by ograniczyć
  int order[4096], col[4096], n = 0; bs Q = P; int c = 0;
  while (cnt(&Q)) {
    c++; bs R = Q;
    while (cnt(&R)) {
      int v = -1; for (int i = 0; i < W; i++) if (R.w[i]) { v = i * 64 + __builtin_ctzll(R.w[i]); break; }
      R.w[v >> 6] &= ~(1ULL << (v & 63)); Q.w[v >> 6] &= ~(1ULL << (v & 63));
      for (int i = 0; i < W; i++) R.w[i] &= ~adj[v].w[i];
      order[n] = v; col[n] = c; n++;
    }
  }
  for (int k = n - 1; k >= 0; k--) {
    if (size + col[k] <= best) return;
    int v = order[k]; bs NP; for (int i = 0; i < W; i++) NP.w[i] = P.w[i] & adj[v].w[i];
    if (!cnt(&NP)) { if (size + 1 > best) best = size + 1; }
    else expand(NP, size + 1);
    P.w[v >> 6] &= ~(1ULL << (v & 63));
  }
}
int main(int argc, char **argv) {
  int pmax = atoi(argv[1]);
  for (int p = 5; p <= pmax; p += 4) {
    int prime = 1; for (int d = 2; d * d <= p; d++) if (p % d == 0) { prime = 0; break; }
    if (!prime) continue;
    char *qr = calloc(p, 1); for (int x = 1; x < p; x++) qr[(long)x * x % p] = 1;
    int nb[4096]; m = 0; for (int x = 1; x < p; x++) if (qr[x]) nb[m++] = x;
    W = (m + 63) / 64; if (W > MAXW) { fprintf(stderr, "za duże p\n"); return 1; }
    adj = calloc(m, sizeof(bs));
    for (int i = 0; i < m; i++) for (int j = 0; j < m; j++) if (i != j && qr[((nb[i] - nb[j]) % p + p) % p]) adj[i].w[j >> 6] |= 1ULL << (j & 63);
    bs P; memset(&P, 0, sizeof P); for (int i = 0; i < m; i++) P.w[i >> 6] |= 1ULL << (i & 63);
    best = 0; expand(P, 0);
    printf("%d %d\n", p, best + 1); fflush(stdout);
    free(qr); free(adj);
  }
}

/* Claude, 31.12.2026: τ(B) = najmniejszy zbiór trafiający wszystkie czerwone K4 w B (krawędź = czerwona), β(B) = |B| − τ =
   największy podzbiór B bez czerwonej K4. Wejście: linie g6 (graf B); wyjście: n τ β liczba_K4. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned int u32;
int main(void) {
  char buf[4096]; static u32 K[200000];
  while (fgets(buf, sizeof buf, stdin)) {
    int n = buf[0] - 63; u32 adj[32] = {0}; int bits[1024], nb = 0;
    for (int i = 1; buf[i] >= 63; i++) for (int j = 5; j >= 0; j--) bits[nb++] = ((buf[i] - 63) >> j) & 1;
    int k = 0; for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) { if (bits[k]) { adj[i] |= 1u << j; adj[j] |= 1u << i; } k++; }
    int nk = 0;
    for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) if (adj[a] >> b & 1)
      for (int c = b + 1; c < n; c++) if ((adj[a] >> c & 1) && (adj[b] >> c & 1))
        for (int d = c + 1; d < n; d++) if ((adj[a] >> d & 1) && (adj[b] >> d & 1) && (adj[c] >> d & 1))
          K[nk++] = (1u << a) | (1u << b) | (1u << c) | (1u << d);
    int tau = n;
    for (u32 H = 0; H < (1u << n); H++) {
      int p = __builtin_popcount(H); if (p >= tau) continue;
      int ok = 1; for (int i = 0; i < nk; i++) if (!(K[i] & H)) { ok = 0; break; }
      if (ok) tau = p;
    }
    printf("%d %d %d %d\n", n, tau, n - tau, nk); fflush(stdout);
  }
  return 0;
}

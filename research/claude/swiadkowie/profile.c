/* Claude, 31.12.2026: przestrzeń profili (laboratorium praw). A = czerwone sąsiedztwo v (graf z g6, krawędź = czerwona).
   Profil x ∈ B: S ⊆ A = czerwoni sąsiedzi x w A. Warunki udowodnione (Lean: Swiadek, Maksymalne, Czworka):
     (1) S zawiera czerwoną klikę rozmiaru w (świadek: w = s−2; (5,5): trójkąt, (4,5): krawędź),
     (2) A∖S nie zawiera niebieskiej kliki rozmiaru t−1 (z x dałaby niebieską K_t),
     (3) S nie zawiera czerwonej kliki rozmiaru s−1 (z x dałaby czerwoną K_s; dla A bez czerwonej K_{s−1} — automatycznie).
   Wypisuje: liczbę dopuszczalnych profili, rozkład |S|, oraz ile par profili może współistnieć (para (S,T) dopuszczalna,
   jeśli istnieje kolor krawędzi xy: czerwony wymaga, by S∩T nie zawierał czerwonej K_{s−2}; niebieski — by A∖(S∪T) nie zawierał niebieskiej K_{t−2}).
   Użycie: ./profile s t < A.g6 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned int u32;
int n; u32 adj[32];
static u32 *kl[3][6]; static int nk[3][6]; /* kl[kol][r]: maski klik rozmiaru r w kolorze kol (1 czerwony, 0 niebieski) */
static void kliki(int kol, int r) {
  int cap = 1 << 16, cnt = 0; u32 *L = malloc(cap * sizeof(u32));
  int idx[8]; int k = 0; idx[0] = -1;
  while (k >= 0) {
    idx[k]++;
    if (idx[k] >= n) { k--; continue; }
    int ok = 1, a = idx[k];
    for (int j = 0; j < k; j++) { int b = idx[j]; int e = (adj[a] >> b) & 1; if (e != kol) { ok = 0; break; } }
    if (!ok) continue;
    if (k == r - 1) { u32 m = 0; for (int j = 0; j < r; j++) m |= 1u << idx[j]; if (cnt == cap) { cap *= 2; L = realloc(L, cap * sizeof(u32)); } L[cnt++] = m; }
    else { k++; idx[k] = idx[k - 1]; }
  }
  kl[kol][r] = L; nk[kol][r] = cnt;
}
static int zawiera(u32 m, int kol, int r) { if (r <= 0) return 1; u32 *L = kl[kol][r]; for (int i = 0; i < nk[kol][r]; i++) if ((L[i] & m) == L[i]) return 1; return 0; }
int main(int argc, char **argv) {
  int s = atoi(argv[1]), t = atoi(argv[2]); char buf[4096];
  if (!fgets(buf, sizeof buf, stdin)) return 1;
  n = buf[0] - 63; int bit = 0, k = 1;
  int bits[1024]; for (int i = 1; buf[i] >= 63; i++) for (int j = 5; j >= 0; j--) bits[bit++] = ((buf[i] - 63) >> j) & 1;
  memset(adj, 0, sizeof adj); k = 0;
  for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) { if (bits[k]) { adj[i] |= 1u << j; adj[j] |= 1u << i; } k++; }
  for (int r = 1; r <= 5; r++) { kliki(1, r); kliki(0, r); }
  u32 full = (n == 32) ? 0xffffffffu : ((1u << n) - 1);
  unsigned long long seed = 12345;
  int w = s - 2; long long ile = 0, roz[33] = {0}; int cap = 1 << 20, cnt = 0; u32 *P = malloc(cap * sizeof(u32));
  for (u32 S = 0; ; S++) {
    if (zawiera(S, 1, w) && !zawiera(full & ~S, 0, t - 1) && !zawiera(S, 1, s - 1)) {
      ile++; roz[__builtin_popcount(S)]++;
      /* losowa próba (reservoir sampling, ustalone ziarno) */
      if (cnt < 4000) P[cnt++] = S;
      else { seed = seed * 6364136223846793005ULL + 1442695040888963407ULL; unsigned long long r = (seed >> 33) % (unsigned long long)ile; if (r < 4000) P[r] = S; }
    }
    if (S == full) break;
  }
  printf("n=%d s=%d t=%d czerwonych K%d w A: %d, niebieskich K%d: %d\n", n, s, t, w, nk[1][w], t - 1, nk[0][t - 1]);
  printf("dopuszczalnych profili: %lld z %llu\n|S|:", ile, (unsigned long long)full + 1);
  for (int i = 0; i <= n; i++) if (roz[i]) printf(" %d:%lld", i, roz[i]);
  printf("\n");
  /* pary (na próbie do 4000 profili) */
  int m = cnt < 4000 ? cnt : 4000; long long pr = 0, pc = 0, pn = 0, pz = 0;
  for (int i = 0; i < m; i++) for (int j = i; j < m; j++) {
    int cz = !zawiera(P[i] & P[j], 1, s - 2), ni = !zawiera(full & ~(P[i] | P[j]), 0, t - 2);
    pr++; if (cz && ni) pz++; else if (cz) pc++; else if (ni) pn++;
  }
  printf("pary (losowa proba %d profili): %lld; tylko czerwona: %lld, tylko niebieska: %lld, obie: %lld, zadna: %lld\n", m, pr, pc, pn, pz, pr - pc - pn - pz);
  return 0;
}

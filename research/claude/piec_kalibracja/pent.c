// Kalibracja pięciokątów na grafach (5,5,42) (Claude, 28.12.2026).
// Indukowany pięciokąt: 5 wierzchołków, których czerwony graf (= krawędzie g6) to cykl C5 (niebieski to wtedy też C5).
// Dla każdego grafu: liczba pięciokątów, maksymalna liczba rozłącznych (dokładne przeszukiwanie z limitem),
// histogram 8 typów wzoru podłączenia (wierzchołek spoza pięciokąta: zbiór czerwonych sąsiadów w pięciokącie
// z dokładnością do obrotów/odbić cyklu): k0 k1 k2s k2d k3s k3d k4 k5 (s = sąsiednie na cyklu, d = nie,
// dla 3: s = brakujące dwa sąsiednie). Na stderr: szkielet 20 wierzchołków (4 rozłączne pięciokąty) w graph6.
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
typedef uint64_t u64;
int n; u64 A[64]; int P[200000][5]; int np; u64 Pm[200000];
long nodes; int best, bestsel[10], cur[10];
static void dfs(int start, u64 used, int depth) {
  if (++nodes > 20000000) return;
  if (depth > best) { best = depth; memcpy(bestsel, cur, sizeof cur); }
  if (depth + __builtin_popcountll(~used & ((1ULL << n) - 1)) / 5 <= best) return;
  for (int i = start; i < np; i++) if (!(Pm[i] & used)) { cur[depth] = i; dfs(i + 1, used | Pm[i], depth + 1); if (best >= 8) return; }
}
int main() {
  char l[2000]; long H[8] = {0}; int g = 0;
  while (fgets(l, 2000, stdin)) {
    if (l[0] < 63) continue; n = l[0] - 63; memset(A, 0, sizeof A); int bt[3000], nb = 0, k = 0;
    for (char *p = l + 1; *p >= 63; p++) { int v = *p - 63; for (int q = 5; q >= 0; q--) bt[nb++] = (v >> q) & 1; }
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) if (bt[k++]) { A[i] |= 1ULL << j; A[j] |= 1ULL << i; }
    np = 0;
    int s[5];
    for (s[0] = 0; s[0] < n; s[0]++) for (s[1] = s[0] + 1; s[1] < n; s[1]++) for (s[2] = s[1] + 1; s[2] < n; s[2]++)
    for (s[3] = s[2] + 1; s[3] < n; s[3]++) for (s[4] = s[3] + 1; s[4] < n; s[4]++) {
      u64 m = 0; for (int a = 0; a < 5; a++) m |= 1ULL << s[a];
      int ok = 1; for (int a = 0; a < 5 && ok; a++) if (__builtin_popcountll(A[s[a]] & m) != 2) ok = 0;
      if (!ok) continue;
      // 2-regularny na 5 wierzchołkach i spójny = C5 (2-regularny na 5 to C5 albo C3+? niemożliwe: C3 + C2 nie istnieje)
      int cyc[5]; cyc[0] = s[0]; u64 nb2 = A[s[0]] & m; cyc[1] = __builtin_ctzll(nb2);
      for (int t = 2; t < 5; t++) { u64 c = A[cyc[t-1]] & m & ~(1ULL << cyc[t-2]); cyc[t] = __builtin_ctzll(c); }
      memcpy(P[np], cyc, sizeof cyc); Pm[np] = m; np++;
      for (int x = 0; x < n; x++) if (!(m >> x & 1)) {
        int bits = 0; for (int t = 0; t < 5; t++) if (A[x] >> cyc[t] & 1) bits |= 1 << t;
        int c = __builtin_popcountll(bits), cls;
        int adj = 0; for (int t = 0; t < 5; t++) if ((bits >> t & 1) && (bits >> ((t + 1) % 5) & 1)) adj = 1;
        if (c == 0) cls = 0; else if (c == 1) cls = 1; else if (c == 2) cls = adj ? 2 : 3;
        else if (c == 3) { int nbm = (~bits) & 31, a2 = 0; for (int t = 0; t < 5; t++) if ((nbm >> t & 1) && (nbm >> ((t + 1) % 5) & 1)) a2 = 1; cls = a2 ? 4 : 5; }
        else if (c == 4) cls = 6; else cls = 7;
        H[cls]++;
      }
    }
    best = 0; nodes = 0; dfs(0, 0, 0);
    printf("graf %d: pięciokątów %d, maks. rozłącznych %d%s\n", g, np, best, nodes > 20000000 ? " (limit, dolne oszacowanie)" : "");
    if (best >= 4) {  // szkielet: 4 pierwsze pięciokąty upakowania, wierzchołki w kolejności pięciokątów
      int vs[20]; for (int a = 0; a < 4; a++) for (int t = 0; t < 5; t++) vs[5*a+t] = P[bestsel[a]][t];
      int bits[200], q = 0; for (int j = 1; j < 20; j++) for (int i = 0; i < j; i++) bits[q++] = A[vs[i]] >> vs[j] & 1;
      while (q % 6) bits[q++] = 0; fputc(63 + 20, stderr);
      for (int i = 0; i < q; i += 6) { int v = 0; for (int t = 0; t < 6; t++) v = v * 2 + bits[i + t]; fputc(63 + v, stderr); }
      fputc('\n', stderr);
    }
    g++;
  }
  long T = 0; for (int i = 0; i < 8; i++) T += H[i];
  const char *nm[8] = {"k0", "k1", "k2s", "k2d", "k3s", "k3d", "k4", "k5"};
  printf("wzory podłączenia (wszystkie pary pięciokąt, wierzchołek):");
  for (int i = 0; i < 8; i++) printf(" %s=%.2f%%", nm[i], 100.0 * H[i] / T); printf("\n");
}

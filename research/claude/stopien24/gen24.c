// Wykluczenie stopnia 24 w grafach (5,5,42) (Claude, 28.12.2026).
// Wierzchołek v o czerwonym stopniu 24: czerwone sąsiedztwo N_r (24 wierzchołki) to (4,5,24)-graf z katalogu,
// niebieskie N_b (17 wierzchołków) nieznane. Zmienne: krawędzie z co najmniej jednym końcem w N_b (wierzchołki 24..40),
// prawda = czerwony. Klauzule: brak czerwonej i niebieskiej K5 na 41 wierzchołkach N_r ∪ N_b oraz brak niebieskiej K4
// w N_b (z v dałaby niebieską K5). Czerwona K5 z v wymagałaby czerwonej K4 w N_r, której nie ma.
// Wejście: jedna linia graph6 (24 wierzchołki). Wyjście: DIMACS na stdout.
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#define N 41
int R[24][24], var[N][N], nv = 0;
static char buf[1 << 26]; static int bl = 0; long ncl = 0;
static void lit(int x) { bl += sprintf(buf + bl, "%d ", x); }
static void end(void) { bl += sprintf(buf + bl, "0\n"); ncl++; }
int main(void) {
  char l[256]; if (!fgets(l, 256, stdin)) return 1;
  int n = l[0] - 63; if (n != 24) { fprintf(stderr, "n=%d\n", n); return 1; }
  int bits[400], nb = 0, k = 0;
  for (char *p = l + 1; *p >= 63; p++) { int v = *p - 63; for (int q = 5; q >= 0; q--) bits[nb++] = (v >> q) & 1; }
  for (int j = 1; j < 24; j++) for (int i = 0; i < j; i++) { R[i][j] = R[j][i] = bits[k++]; }
  for (int j = 24; j < N; j++) for (int i = 0; i < j; i++) { var[i][j] = var[j][i] = ++nv; }
  int s[5];
  for (s[0] = 0; s[0] < N; s[0]++) for (s[1] = s[0] + 1; s[1] < N; s[1]++) for (s[2] = s[1] + 1; s[2] < N; s[2]++)
  for (s[3] = s[2] + 1; s[3] < N; s[3]++) for (s[4] = s[3] + 1; s[4] < N; s[4]++) {
    if (s[4] < 24) continue;  // całe w N_r: ustalone i dobre
    for (int col = 1; col >= 0; col--) {  // col=1: zakaz czerwonej K5, col=0: zakaz niebieskiej
      int ok = 1, lits[10], nl = 0;
      for (int a = 0; a < 5 && ok; a++) for (int b = a + 1; b < 5; b++) {
        int x = s[a], y = s[b];
        if (y < 24) { if (R[x][y] != col) { ok = 0; break; } }
        else lits[nl++] = col ? -var[x][y] : var[x][y];
      }
      if (ok) { for (int i = 0; i < nl; i++) lit(lits[i]); end(); }
    }
  }
  for (s[0] = 24; s[0] < N; s[0]++) for (s[1] = s[0] + 1; s[1] < N; s[1]++) for (s[2] = s[1] + 1; s[2] < N; s[2]++)
  for (s[3] = s[2] + 1; s[3] < N; s[3]++) {
    for (int a = 0; a < 4; a++) for (int b = a + 1; b < 4; b++) lit(var[s[a]][s[b]]);
    end();
  }
  printf("p cnf %d %ld\n", nv, ncl); fwrite(buf, 1, bl, stdout);
}

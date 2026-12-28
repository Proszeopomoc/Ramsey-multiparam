// Pilot (Claude, 28.12.2026): czy szkielet 20 wierzchołków (4 rozłączne pięciokąty, wycięty ze znanego grafu (5,5,42))
// rozszerza się do (5,5)-dobrego grafu na n wierzchołkach? Wierzchołki 0..19 = szkielet (ustalony), 20..n-1 wolne.
// Zmienne: krawędzie z końcem ≥ 20 (prawda = czerwony). Klauzule: brak jednokolorowej K5 (5-zbiory poza samym szkieletem).
// Łamanie symetrii: wiersze wolnych wierzchołków (sąsiedztwo ze szkieletem) leksykograficznie nierosnąco.
// Użycie: szkielet n < linia_g6_szkieletu > plik.cnf
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
int R[20][20], var[64][64], nv = 0, n; long ncl = 0;
static char *buf; static long bl = 0;
static void lit(int x) { bl += sprintf(buf + bl, "%d ", x); }
static void end(void) { bl += sprintf(buf + bl, "0\n"); ncl++; }
int main(int argc, char **argv) {
  n = atoi(argv[1]); buf = malloc(1L << 28);
  char l[256]; if (!fgets(l, 256, stdin)) return 1;
  int bits[400], nb = 0, k = 0;
  for (char *p = l + 1; *p >= 63; p++) { int v = *p - 63; for (int q = 5; q >= 0; q--) bits[nb++] = (v >> q) & 1; }
  for (int j = 1; j < 20; j++) for (int i = 0; i < j; i++) { R[i][j] = R[j][i] = bits[k++]; }
  for (int j = 20; j < n; j++) for (int i = 0; i < j; i++) { var[i][j] = var[j][i] = ++nv; }
  int s[5];
  for (s[0] = 0; s[0] < n; s[0]++) for (s[1] = s[0] + 1; s[1] < n; s[1]++) for (s[2] = s[1] + 1; s[2] < n; s[2]++)
  for (s[3] = s[2] + 1; s[3] < n; s[3]++) for (s[4] = s[3] + 1; s[4] < n; s[4]++) {
    if (s[4] < 20) continue;
    for (int col = 1; col >= 0; col--) {
      int ok = 1, lits[10], nl = 0;
      for (int a = 0; a < 5 && ok; a++) for (int b = a + 1; b < 5; b++) {
        int x = s[a], y = s[b];
        if (y < 20) { if (R[x][y] != col) { ok = 0; break; } }
        else lits[nl++] = col ? -var[x][y] : var[x][y];
      }
      if (ok) { for (int i = 0; i < nl; i++) lit(lits[i]); end(); }
    }
  }
  for (int r = 20; r + 1 < n; r++) {   // wiersz r >=lex wiersz r+1 na kolumnach 0..19
    int e[21]; for (int t = 0; t <= 20; t++) e[t] = ++nv;
    lit(e[0]); end();
    for (int t = 0; t < 20; t++) {
      int a = var[t][r], b = var[t][r + 1];
      lit(-e[t]); lit(a); lit(-b); end();
      lit(-e[t]); lit(-a); lit(-b); lit(e[t + 1]); end();
      lit(-e[t]); lit(a); lit(b); lit(e[t + 1]); end();
    }
  }
  printf("p cnf %d %ld\n", nv, ncl); fwrite(buf, 1, bl, stdout);
}

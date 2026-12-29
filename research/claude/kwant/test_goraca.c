// Claude, 29.12.2026: test licznika energii (wspolne.h) przy T = ∞ — propozycja GPT: dokładna średnia i wariancja
// liczby jednobarwnych K5 w losowym 2-kolorowaniu K_n: <E> = C(n,5)p, Var = C(n,5)[p(1-p)+p²(30C(n-5,2)+155(n-5))], p=1/512.
#include "wspolne.h"
int main(int argc, char **argv) {
    s = 5; t = 5; n = atoi(argv[1]); long N = atol(argv[2]); double S1 = 0, S2 = 0;
    for (long i = 0; i < N; i++) { losowe(); double E = zle(); S1 += E; S2 += E * E; }
    double m = S1 / N, v = S2 / N - m * m;
    printf("n=%d N=%ld: srednia %.3f (+-%.3f), wariancja %.1f\n", n, N, m, sqrt(v / N), v);
}

// Claude, 29.12.2026: ciepło właściwe. Metropolis na 2-kolorowaniach K_n, energia = złe kliki. Chłodzenie od T=3 do 0.05,
// na każdym T: R przemiatań (przemiatanie = C(n,2) prób) i pomiar <E>, <E^2>. C(T) = Var(E)/T² na krawędź.
// Wypisuje T z pikiem C, wartość piku i <E> przy najniższym T (resztkowa energia). Użycie: cieplo s t n_od n_do R
#include "wspolne.h"
int main(int argc, char **argv) {
    s = atoi(argv[1]); t = atoi(argv[2]); int a = atoi(argv[3]), b = atoi(argv[4]), RR = atoi(argv[5]);
    for (n = a; n <= b; n++) {
        losowe(); long E = zle(); int m = n * (n - 1) / 2; double Tbest = 0, Cbest = -1, Elow = 0; char prof[4096] = ""; int pl = 0;
        for (double T = 3.0; T > 0.049; T *= 0.93) {
            double se = 0, se2 = 0; long cnt = 0;
            for (int r = 0; r < 2 * RR; r++) for (int k = 0; k < m; k++) {
                int u = los() % n, v; do v = los() % n; while (v == u);
                int cz = R[u] >> v & 1; long d = przez(u, v, !cz) - przez(u, v, cz);
                if (d <= 0 || losd() < exp(-d / T)) { przeloz(u, v); E += d; }
                if (r >= RR && k % 8 == 0) { se += E; se2 += (double)E * E; cnt++; }
            }
            double me = se / cnt, C = (se2 / cnt - me * me) / (T * T) / m;
            if (C > Cbest) { Cbest = C; Tbest = T; } Elow = me;
            if (pl < 4000) pl += snprintf(prof + pl, 4096 - pl, " %.2f:%.3f", T, C);
        }
        printf("(%d,%d) n=%d: pik C = %.4f przy T = %.3f; <E> przy T=0.05: %.2f\n  profil T:C%s\n", s, t, n, Cbest, Tbest, Elow, prof);
        fflush(stdout);
    }
    return 0;
}

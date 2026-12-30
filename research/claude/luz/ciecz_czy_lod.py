# Claude, 30.12.2026: które klasy znajduje wyszukiwanie lokalne — ciecz (rdzeń trywialny) czy lód (rdzeń zamrożony)?
# Użycie: python ciecz_czy_lod.py s t katalog.g6 rdzenie_katalogu.txt znalezione.g6 [...]
#   rdzenie_katalogu.txt = wyjście ./wyb s t katalog.g6 -g  (wiersze "G indeks L1 gwiazdki")
import sys, collections, math
import pynauty
s, t, kat, rdz = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
pliki = sys.argv[5:]

def g6(line):
    b = [ord(c) - 63 for c in line.strip()]; n = b[0]; bits = []
    for x in b[1:]: bits += [(x >> (5 - i)) & 1 for i in range(6)]
    adj = {i: [] for i in range(n)}; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: adj[i].append(j); adj[j].append(i)
            k += 1
    return n, adj

def info(line):
    n, adj = g6(line); g = pynauty.Graph(n, adjacency_dict=adj)
    return pynauty.certificate(g), pynauty.autgrp(g)[1], n

K = {}; aut = []
for i, l in enumerate(l for l in open(kat) if l.strip()):
    c, a, n = info(l); K[c] = i; aut.append(a)
m = n * (n - 1) // 2
ciecz = {}
for l in open(rdz):
    if l.startswith("G "):
        _, i, L1, gw = l.split(); ciecz[int(i)] = int(gw) == m
N = len(aut); nc = sum(ciecz.values())
w = [1 / a for a in aut]; W = sum(w); wc = sum(w[i] for i in range(N) if ciecz[i])
print(f"katalog ({s},{t},{n}): klas {N}, ciecz {nc} ({nc / N:.4f}); udział cieczy wśród kolorowań z etykietami "
      f"(waga n!/|Aut|) {wc / W:.4f}")
for p in pliki:
    traf = collections.Counter(); poza = 0; razem = 0
    for l in open(p):
        if not l.strip(): continue
        c, _, _ = info(l); razem += 1
        if c in K: traf[K[c]] += 1
        else: poza += 1
    tc = sum(v for i, v in traf.items() if ciecz[i])
    kl = len(traf); klc = sum(1 for i in traf if ciecz[i])
    print(f"{p}: trafień {razem} (spoza katalogu {poza}) | trafień w ciecz {tc} ({tc / max(1, razem):.4f}) | "
          f"różnych klas {kl}, w tym ciecz {klc}, lód {kl - klc} (lodu w katalogu {N - nc})")
    if razem: 
        ice_share = (razem - poza - tc) / max(1, razem - poza); ice_w = (W - wc) / W
        print(f"   udział lodu: w trafieniach {ice_share:.4f}, oczekiwany przy losowaniu równomiernym po kolorowaniach {ice_w:.4f}, "
              f"stosunek {ice_share / ice_w if ice_w else float('nan'):.3f} (1 = brak preferencji, < 1 = lód trudniej znaleźć)")
    lod = [(i, v) for i, v in traf.items() if not ciecz[i]]
    if lod: print("   klasy lodu trafione (indeks: trafień, |Aut|):", {i: (v, int(round(aut[i]))) for i, v in sorted(lod)})

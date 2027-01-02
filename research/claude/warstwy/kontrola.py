"""Kontrola: jak dobrze zaleznosc (ustalona z t<=5) zgadza sie z ZNANYMI DOLNYMI granicami dla t=6..15, i te same testy dla wiersza 4 oraz dla x innego niz 43."""
G={tuple(map(int,l.split()[:2])):tuple(map(int,l.split()[2:4])) for l in open('../schemat/granice.txt')}
d=lambda a,b:G[min(a,b),max(a,b)][0]
print('t   wiersz 5: wzor/znana dolna (blad%)   wiersz 4 z wiersza 3: 2R(3,t)-t / znana')
for t in range(6,16):
    a=(4-11*t+8*d(3,t)+d(4,t))/2;b=2*d(3,t)-t;print(t,a,d(5,t),f'{100*(a/d(5,t)-1):+.1f}%','  ',b,d(4,t),f'{100*(b/d(4,t)-1):+.1f}%')

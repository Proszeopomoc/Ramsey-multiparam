"""Niezalezne sprawdzenie (bez SAT): graf na 22 wierzcholkach, pary w kolejnosci leksykograficznej, 1 = czerwona."""
from itertools import combinations as C
b=list(map(int,open('kontrprzyklad22.txt').read().split()));m=22;assert len(b)==m*(m-1)//2
r={p:x for p,x in zip(C(range(m),2),b)}
assert not any(all(r[p] for p in C(S,2)) for S in C(range(m),4)),'czerwona K4'
assert not any(not any(r[p] for p in C(S,2)) for S in C(range(m),5)),'niebieska K5'
c=lambda i,j:sum(r[tuple(sorted((i,x)))]&r[tuple(sorted((j,x)))] for x in range(m) if x not in(i,j))
print('najwiecej wspolnych czerwonych sasiadow na czerwonej krawedzi:',max(c(*p) for p in r if r[p]),'| krawedzi',sum(b),'| stopnie',sorted(sum(r[p] for p in r if i in p) for i in range(m)))

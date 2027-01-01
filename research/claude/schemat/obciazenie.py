#!/usr/bin/env python3
"""Claude, 1.01.2027 (pomysl M. Machury: z tabeli 'dwie liczby minus kara' odczytac schemat wierzcholkow i wzor).
Schemat: kazdy krok po tabeli dzieli wierzcholki na czerwone (czesc p) i niebieskie (1-p). Waskie gardlo to pola (2,t) i (s,2), gdzie miesci sie t-1 i s-1.
Obciazenie L(n) = min_p max( (n-s+2) p^(s-2)/(t-1), (n-t+2)(1-p)^(t-2)/(s-1) )."""
R={(3,3):6,(3,4):9,(3,5):14,(3,6):18,(3,7):23,(3,8):28,(3,9):36,(4,4):18,(4,5):25}
G={}
for l in open('granice.txt'): a,b,x,y=map(int,l.split()); G[a,b]=(x,y)
def L(s,t,n):
    lo,hi=0.0,1.0
    for _ in range(100):
        p=(lo+hi)/2
        if (n-s+2)*p**(s-2)/(t-1)<(n-t+2)*(1-p)**(t-2)/(s-1): lo=p
        else: hi=p
    return (n-s+2)*p**(s-2)/(t-1),p
def n_z(s,t,lam):
    a,b=1.0,1e9
    for _ in range(200):
        m=(a+b)/2
        if L(s,t,m)[0]<lam: a=m
        else: b=m
    return a
if __name__=='__main__':
    print('pole | R | obciazenie przy R-1 | przy R | czesc czerwona p')
    w={}
    for k,r in R.items(): x,p=L(*k,r-1); w[k]=x; print(k,r,round(x,3),round(L(*k,r)[0],3),round(p,3))
    for r in (43,44,45,46): print('(5,5)',r,round(L(5,5,r-1)[0],4))
    sr=sum(w.values())/len(w); print('srednie',round(sr,3),'zakres',round(min(w.values()),3),round(max(w.values()),3))
    print('\nPRZEWIDYWANIE z pominieciem pola (srednie obciazenie pozostalych): pole, przewidziane R, prawda')
    for k in R:
        m=sum(v for q,v in w.items() if q!=k)/(len(w)-1); print(k,round(n_z(*k,m)+1,1),R[k])
    print('\nDALEJ: (5,5) i pola z granicami, przy srednim oraz skrajnych obciazeniach')
    ok=ile=0
    for k in sorted(G):
        if k in R or k[1]>12: continue
        a,b,c=(n_z(*k,z)+1 for z in (min(w.values()),sr,max(w.values()))); z=G[k][0]<=b<=G[k][1]; ok+=z; ile+=1; print(k,round(a),round(b),round(c),'granice',G[k],'' if z else '<<< POZA')
    print('w granicach',ok,'z',ile)

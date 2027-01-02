"""Claude, 2.01.2027: czy niedobor typu '25 zamiast 29' daje WIELKOSC kary? Graf idealny na n=p+q-1 (kara 0): stopnie d=p-1, m=q-1, limity wspolnych sasiadow a-1, b-1.
Z tozsamosci zliczajacej zapas Z = d*a+m*b-(d^2-d*m+m^2). Z<0: idealny graf niemozliwy (twierdzenie, prawo_liczb). Porownanie z prawdziwa kara."""
R={(3,3):6,(3,4):9,(3,5):14,(3,6):18,(3,7):23,(3,8):28,(3,9):36,(4,4):18,(4,5):25,(5,5):43}
t=lambda a,b:1 if min(a,b)==1 else max(a,b) if min(a,b)==2 else R[min(a,b),max(a,b)]
for (s,u),r in R.items():
    d,m,a,b=t(s-1,u)-1,t(s,u-1)-1,t(s-2,u),t(s,u-2); n0=d+m+1
    Z=d*a+m*b-(d*d-d*m+m*m)
    # o ile trzeba zmniejszyc n, zeby liczby przepuscily jakis podzial
    k=0
    while not any((n0-k)*D+D*(a-1)>=M*max(M-b,0)+2*D*D for D in range(d+1) for M in [n0-k-1-D] if 0<=M<=m): k+=1
    print(f'({s},{u}) kara {d+m+2-r}{" (zalozona)" if (s,u)==(5,5) else ""}: zapas Z={Z}, kara wymuszona samymi liczbami >= {k}')

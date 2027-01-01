#!/usr/bin/env python3
"""Claude, 1.01.2027: pelnych trojkatow >= 4*M4 - 3*T (M4 czworki, T trojkaty jednego koloru). Sprawdzenie na 328 klasach i prog dla dowolnego grafu."""
mi=10**9; w=[]
L=open('/tmp/k328.txt').read().split('\n')[1:]
def kl(a):
    t=m=p=0
    for i in range(42):
        x=a[i]&((1<<i)-1)
        while x:
            j=x.bit_length()-1; x^=1<<j; y=a[i]&a[j]; z=y&((1<<j)-1)
            while z:
                k=z.bit_length()-1; z^=1<<k; e=bin(y&a[k]).count('1'); t+=1; m+=e; p+=e==4
    return t,m//4,p
F=(1<<42)-1
for l in L:
    if not l.strip(): continue
    a=list(map(int,l.split())); b=[F&~x&~(1<<i) for i,x in enumerate(a)]; u,v=kl(a),kl(b); T,M,P=(u[i]+v[i] for i in range(3)); assert P>=4*M-3*T; w.append((T,M,P,4*M-3*T,v[2],u[2]))
print('klas',len(w)); [print(n,min(x[i] for x in w),'..',max(x[i] for x in w)) for i,n in enumerate(['trojkatow T','czworek M4','pelnych','wzor 4M4-3T','pelnych niebieskich','pelnych czerwonych'])]
print('dowolny dobry graf na 42: T od 2660; pelne trojkaty wymuszone, gdy M4 >=',3*2660//4+1,'; udowodnione M4 >= 1120')

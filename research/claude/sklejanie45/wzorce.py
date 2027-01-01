#!/usr/bin/env python3
"""Claude, 1.01.2027: ktore male wzorce T (podgrafy A, typu (3,5), k wierzcholkow) NIE daja sie przykleic do B z (4,4,m)?
Z tabeli: R(3,4)=9, wiec kazdy graf (3,5) na >=9 wierzcholkach zawiera niebieska czworke T0."""
import sys,time,random
from klej import *
T0=(4,[[0]*4 for _ in range(4)])
def bok(T,B,lim): return unsat(T,B,None,('W1','W2','N2','N3','N4'),lim)
if __name__=='__main__':
    random.seed(2); mm=[int(x) for x in sys.argv[1].split(',')]; czas=float(sys.argv[2])
    for m in mm:
        BB=czyt(f'r44_{m}.g6'); N=len(BB); random.shuffle(BB); t=time.time(); w=Counter(); il=0
        for B in BB:
            if time.time()-t>czas: break
            u=bok(T0,B,200000); w[{True:'NIE przykleja sie',False:'przykleja sie',None:'limit'}[u]]+=1; il+=1
        print(f'B (4,4,{m}): {N} grafow, sprawdzono {il}: niebieska czworka {dict(w)}, {time.time()-t:.0f}s',flush=True)

#!/usr/bin/env python3
"""Claude, 1.01.2027: (4,5): zapas liczenia osobno dla kazdego stopnia. Suma po wierzcholkach (f-g) musi byc 0, a f-g <= zapas(d)."""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from szczeble import *
for n in (27,26,25):
    o={}
    for d in range(max(0,n-18),14):
        a=zak(3,5,d); b=zak(4,4,n-1-d); g=(n-1)*(n-2)/2-1.5*d*(n-1-d); o[d]=(a[0]+b[0]-g,a[1]+b[1]-g,f'e35={a}',f'n44={b}')
    print('n=',n); [print('   stopien',d,'niebieski',n-1-d,'f-g od',x[0],'do',x[1],x[2],x[3]) for d,x in o.items()]

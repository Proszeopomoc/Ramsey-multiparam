"""Claude, 1.01.2027. Czy kazdy graf (4,5,m) ma czerwona krawedz o 4 wspolnych czerwonych sasiadach ("pelna krawedz")?
Wierzcholek v0 o NAJWIEKSZYM czerwonym stopniu d; jego czerwone sasiedztwo A = jeden z grafow (3,5,d) o stopniach <=3 (pelna lista). Tozsamosc zliczajaca daje d z zakresu, reszta grafu dowolna.
python3 prog22.py m d nr [limit_s]  ;  python3 prog22.py m d ile"""
import sys,time
from itertools import combinations as C
from garstka import listaA,pop
from pysat.solvers import Cadical153
from pysat.card import CardEnc,EncType
def buduj(m,d,A):
    v={};k=0
    for p in C(range(m),2):k+=1;v[p]=k
    e=lambda a,b:v[min(a,b),max(a,b)]; K=[]; zn={}
    for i in range(1,m): zn[e(0,i)]=i<=d
    for i,j in C(range(d),2): zn[e(i+1,j+1)]=bool(A[i]>>j&1)
    def dod(c):
        o=[]
        for l in c:
            if abs(l) in zn:
                if zn[abs(l)]==(l>0): return
            else:o.append(l)
        K.append(o)
    for S in C(range(m),4):dod([-v[p] for p in C(S,2)])
    for S in C(range(m),5):dod([v[p] for p in C(S,2)])
    for i,j in C(range(m),2): # pelna krawedz: najwyzej 3 wspolnych
        if zn.get(e(i,j))is False: continue
        w=[];st=0
        for x in range(m):
            if x in(i,j):continue
            a,b=e(i,x),e(j,x)
            if zn.get(a)is False or zn.get(b)is False:continue
            if zn.get(a)and zn.get(b):st+=1;continue
            k+=1;K.append([k]+[-y for y in(a,b)if y not in zn]);w.append(k)
        if st>3:K.append([-e(i,j)]if e(i,j)not in zn else[]);continue
        c=CardEnc.atmost(w,3-st,top_id=k,encoding=EncType.seqcounter)if len(w)>3-st else None
        if c:
            k=max(k,c.nv)
            for q in c.clauses:K.append(q+([-e(i,j)]if e(i,j)not in zn else[]))
    for i in range(1,m): # d jest najwiekszym stopniem, a blekitny stopien <=17
        w=[e(i,x)for x in range(m)if x!=i];f=[y for y in w if y not in zn];st=sum(zn.get(y,False)for y in w)
        for lit,g in((f,d-st),([-y for y in f],17-sum(zn.get(y)is False for y in w))):
            if len(lit)>g:
                c=CardEnc.atmost(lit,g,top_id=k,encoding=EncType.seqcounter);k=max(k,c.nv);K+=c.clauses
    # lamanie symetrii B: kolumny (wzgledem A) posortowane leksykograficznie
    for y in range(d+1,m-1):
        X=[e(i,y)for i in range(1,d+1)];Y=[e(i,y+1)for i in range(1,d+1)];pr=None
        for a,b in zip(X,Y):
            z=[-pr]if pr else[];K.append(z+[-a,b]);k+=1;n=k # n: rowne do tej pory
            K.append(z+[a,b,n]);K.append(z+[-a,-b,n]);pr=n
    return K,k
if __name__=='__main__':
    m,d=int(sys.argv[1]),int(sys.argv[2]);L=listaA(d)
    if sys.argv[3]=='ile':print(len(L));sys.exit()
    nr=int(sys.argv[3]);K,k=buduj(m,d,L[nr]);open(f'/tmp/p_{m}_{d}_{nr}.cnf','w').write(f'p cnf {k} {len(K)}\n'+''.join(' '.join(map(str,c))+' 0\n'for c in K))

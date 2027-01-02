"""Claude, 2.01.2027 (kontekst kar: M. Machura). Kara = lista rozmiarow n=p+q-1,...,R, ktore trzeba zabic. Szkielet: czerwona (s-2)-klika + t-1 wspolnych sasiadow (pelny uklad).
Poziom j: uwzgledniamy tylko zakazane kliki, ktore maja co najwyzej j wierzcholkow SPOZA szkieletu, plus limity z tabeli (stopnie, kliki szkieletu, pary: nowy + 1 ze szkieletu).
Najmniejszy poziom, na ktorym n ginie = jak gleboko siedzi dany szczebel kary. j=1: same ciagi; 2: pary; 9: wszystko. Wynik dotyczy grafow ZAWIERAJACYCH szkielet."""
import sys,time
from itertools import combinations as C
from multiprocessing import Process,Queue
from pysat.solvers import Cadical153
from pysat.card import CardEnc,EncType
R={(3,3):6,(3,4):9,(3,5):14,(3,6):18,(3,7):23,(3,8):28,(3,9):36,(4,4):18,(4,5):25}
def r(a,b):
    a,b=min(a,b),max(a,b); return 0 if a<=0 else 1 if a==1 else b if a==2 else R[a,b]
def model(s,t,n,poz):
    k0=s-2;m=k0+t-1;v={};K=[];top=0
    for p in C(range(n),2):top+=1;v[p]=top
    e=lambda a,b:v[min(a,b),max(a,b)];red=lambda i,j:min(i,j)<k0
    nowe=range(m,n);sz=range(m)
    def karty(lit,g):
        nonlocal top
        if g<0:K.append([]);return
        if len(lit)>g:
            c=CardEnc.atmost(lit,g,top_id=top,encoding=EncType.seqcounter);top=max(top,c.nv);K.extend(c.clauses)
    for i,j in C(sz,2):K.append([e(i,j)] if red(i,j) else [-e(i,j)])
    kr=[X for i in range(s+1) for X in C(sz,i) if all(red(a,b) for a,b in C(X,2))];kn=[Y for i in range(t+1) for Y in C(sz,i) if all(not red(a,b) for a,b in C(Y,2))]
    for q,zb,zn in ((s,kr,-1),(t,kn,1)):
        for j in range(1,min(poz,q)+1):
            for X in zb:
                if len(X)==q-j:
                    for N in C(nowe,j):K.append([zn*e(a,b) for a in X for b in N]+[zn*e(a,b) for a,b in C(N,2)])
    def iloczyn(L):
        nonlocal top
        if len(L)==1:return L[0]
        top+=1;K.append([top]+[-l for l in L]);return top
    for X in kr:
        for Y in kn:
            if set(X)&set(Y) or not X+Y or len(X)+len(Y)>3:continue
            g=r(s-len(X),t-len(Y))-1
            juz=sum(1 for i in sz if i not in X+Y and all(red(i,a) for a in X) and all(not red(i,b) for b in Y))
            karty([iloczyn([e(a,x) for a in X]+[-e(b,x) for b in Y]) for x in nowe],g-juz)
    for x in nowe:
        O=[y for y in range(n) if y!=x];karty([e(x,y) for y in O],r(s-1,t)-1);karty([-e(x,y) for y in O],r(s,t-1)-1)
        if poz>=2:
            for a in sz:
                P=[y for y in O if y!=a]
                for zx,zl,S,T in ((1,1,s-2,t),(-1,-1,s,t-2)): # oba tego samego koloru i para (x,a) tego koloru
                    g=r(S,T)-1;L=[iloczyn([zx*e(x,y),zx*e(a,y)]) for y in P]
                    if g<0:K.append([-zx*e(x,a)]);continue
                    if len(L)>g:
                        c=CardEnc.atmost(L,g,top_id=top,encoding=EncType.seqcounter);top=max(top,c.nv);K.extend([cl+[-zx*e(x,a)] for cl in c.clauses])
    for x in range(m,n-1):
        pr=None
        for i in range(m):
            a,b=e(i,x),e(i,x+1);z=[-pr] if pr else [];K.append(z+[-a,b]);top+=1;K.append(z+[a,b,top]);K.append(z+[-a,-b,top]);pr=top
    return K
def rob(q,a):
    K=model(*a)
    if any(not c for c in K):q.put(False);return
    q.put(Cadical153(bootstrap_with=K).solve())
def pole(s,t,lim,tylko=None):
    p,q=r(s-1,t),r(s,t-1);o=[]
    for n in ([tylko] if tylko else range(p+q-1,r(s,t)-2,-1)):
        w='';t0=time.time()
        for j in (1,2,3,4,9):
            if j<9 and j>=max(s,t):continue
            Q=Queue();P=Process(target=rob,args=(Q,(s,t,n,j)));P.start()
            try:x=Q.get(timeout=lim)
            except Exception:x=None
            P.kill();P.join()
            if x is False:w=f'ginie na poziomie {j if j<9 else "pelnym"}';break
            if x is None:w=f'poziom {j}: limit czasu';break
            w='istnieje graf' if j==9 else f'przechodzi poziom {j}'
        print(f'({s},{t}) szczebel {p+q-n} n={n}: {w} [{time.time()-t0:.0f}s]',flush=True)
if __name__=='__main__':
    lim=float(sys.argv[1])
    for a in sys.argv[2:]:b=list(map(int,a.split(',')));pole(b[0],b[1],lim,*b[2:])

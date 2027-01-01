#!/usr/bin/env python3
"""Claude, 1.01.2027: drugie pietro tabeli (pomysl M. Machury: liczyc na liczbach). Para wierzcholkow (u,v) dzieli graf na 4 pola tabeli.
Zmienne: ile jest par kazdego rodzaju (kolor, rozmiary a=rr, b=rb, c=br, d=bb) i srednie liczby czerwonych krawedzi w polach i miedzy polami.
Rownania: kazdy podgraf na 3 i 4 wierzcholkach policzony od strony czerwonych i niebieskich par daje te sama liczbe; zgodnosc ze stopniami. Nierownosci: liczby z tabeli i zakresy krawedzi malych pol."""
import io,contextlib,sys,time,numpy as np
from itertools import combinations,permutations
from math import comb
from scipy.sparse import coo_matrix
from scipy.optimize import linprog
with contextlib.redirect_stdout(io.StringIO()): from szczeble import zak,E,r as RR
for m in range(3): E[4,4,m]=(0,comb(m,2)); E[3,4,m]=(0,comb(m,2)); E[3,5,m]=(0,comb(m,2)); E[3,3,m]=(0,comb(m,2))
def kl4():
    P=list(combinations(range(4),2)); ix={p:i for i,p in enumerate(P)}; rep={}; kl={}
    for x in range(64):
        k=min(sum(1<<ix[tuple(sorted((q[a],q[b])))] for i,(a,b) in enumerate(P) if x>>i&1) for q in permutations(range(4))); kl[x]=rep.setdefault(k,len(rep))
    ce={kl[x]:bin(x).count('1') for x in range(64)}; return kl,ce,len(rep)
KL,CE,NK=kl4() # krawedzie: 01,02,03,12,13,23 ; u=0,v=1,x=2,y=3
def klasa(k,cx,cy,z): # k kolor uv; cx=(ux,vx)
    return KL[k|cx[0]<<1|cy[0]<<2|cx[1]<<3|cy[1]<<4|z<<5]
KOM=[(1,1),(1,0),(0,1),(0,0)] # rr, rb(u czerw, v nieb), br, bb
def sprawdz(s,t,n,ekstra=None,lim=300):
    cap=lambda k,cu,cv:None
    def typ(k,cu,cv): # typ pola (s',t') dla pary koloru k i komorki
        S,T=s,t
        if k: # uv czerwona
            S-= 2 if cu and cv else 1 if cu or cv else 0; T-= 1 if (not cu) or (not cv) else 0
        else: T-= 2 if not cu and not cv else 1 if (not cu) or (not cv) else 0; S-= 1 if cu or cv else 0
        return S,T
    mx={(k,c):RR(*typ(k,*c))-1 if min(typ(k,*c))>=1 else 0 for k in (0,1) for c in KOM}
    Dx=RR(s-1,t)-1; Dn=n-1-(RR(s,t-1)-1); zakres=range(max(0,Dn),min(n-1,Dx)+1)
    typy=[]
    for k in (1,0):
        for a in range(mx[k,(1,1)]+1):
            for b in range(mx[k,(1,0)]+1):
                if (k+a+b) not in zakres: continue
                for c in range(mx[k,(0,1)]+1):
                    if (k+a+c) not in zakres: continue
                    d=n-2-a-b-c
                    if 0<=d<=mx[k,(0,0)]: typy.append((k,(a,b,c,d)))
    # zmienne na typ: w, 4 wewn., 6 miedzy => 11
    V=11; N=len(typy)*V; xd={d:N+i for i,d in enumerate(zakres)}; M=N+len(xd); n4=M; M+=NK; n3=M; M+=4
    pary=list(combinations(range(4),2)); eq=[];beq=[];ub=[];bub=[]
    EQ4={(q,k):{} for q in range(NK) for k in (0,1)}; EQ3={(q,k):{} for q in range(4) for k in (0,1)}; ST={(d,k):{} for d in zakres for k in (0,1)}; SA={d:{} for d in zakres}; SB={d:{} for d in zakres}; SU={}
    def dod(D,i,v): D[i]=D.get(i,0)+v
    def le(row,rhs=0): ub.append(row);bub.append(rhs)
    for ti,(k,z) in enumerate(typy):
        o=ti*V; w=o; e=[o+1+i for i in range(4)]; x={p:o+5+i for i,p in enumerate(pary)}; x.update({(q,p):x[p,q] for p,q in pary})
        dod(SU,w,1)
        for i in range(4): # 3 wierzch: liczba czerwonych = k+cu+cv
            dod(EQ3[k+sum(KOM[i]),k],w,z[i])
        for i in range(4):
            q1=klasa(k,KOM[i],KOM[i],1);q0=klasa(k,KOM[i],KOM[i],0); dod(EQ4[q1,k],e[i],1); dod(EQ4[q0,k],w,comb(z[i],2)); dod(EQ4[q0,k],e[i],-1)
        for p,q in pary:
            q1=klasa(k,KOM[p],KOM[q],1);q0=klasa(k,KOM[p],KOM[q],0); dod(EQ4[q1,k],x[p,q],1); dod(EQ4[q0,k],w,z[p]*z[q]); dod(EQ4[q0,k],x[p,q],-1)
        du=k+z[0]+z[1]; dv=k+z[0]+z[2]; dod(ST[du,k],w,.5); dod(ST[dv,k],w,.5)
        if k: dod(SA[du],w,.5*z[0]); dod(SA[dv],w,.5*z[0])
        else: dod(SB[du],w,.5*z[2]); dod(SB[dv],w,.5*z[1])
        for i in range(4):
            T=typ(k,*KOM[i]); g=zak(*T,z[i]) if min(T)>=2 else (0,0)
            if g is None: g=(0,comb(z[i],2))
            le({e[i]:1,w:-g[1]}); le({e[i]:-1,w:g[0]})
        for p,q in pary: le({x[p,q]:1,w:-z[p]*z[q]})
        for rr_,inn in ((0,(1,2)),(1,(2,1))): # korzen u lub v: czerwone sasiedztwo i niebieskie jako grafy z tabeli
            A=(0,1 if rr_==0 else 2); B=(2 if rr_==0 else 1,3)
            sa=z[A[0]]+z[A[1]]+k; g=zak(s-1,t,sa) or (0,comb(sa,2)); c0=z[0] if k else 0
            le({e[A[0]]:1,e[A[1]]:1,x[A]:1,w:c0-g[1]}); le({e[A[0]]:-1,e[A[1]]:-1,x[A]:-1,w:g[0]-c0})
            sb=z[B[0]]+z[B[1]]+(0 if k else 1); g=zak(s,t-1,sb) or (0,comb(sb,2)); c0=0 if k else z[B[0]]
            le({e[B[0]]:1,e[B[1]]:1,x[B]:1,w:c0-g[1]}); le({e[B[0]]:-1,e[B[1]]:-1,x[B]:-1,w:g[0]-c0})
        for i in range(4): # wierzcholek y w komorce i: stopien oraz komorki par (korzen,y)
            if z[i]==0: continue
            st={w:sum(KOM[i])*z[i],e[i]:2}; 
            for j in range(4):
                if j!=i: st[x[i,j]]=1
            r1=dict(st); r1[w]=r1[w]-max(zakres)*z[i]; le(r1); r2={a:-b for a,b in st.items()}; r2[w]=r2[w]+min(zakres)*z[i]; le(r2)
            for ro in (0,1):
                kol=KOM[i][ro]; dr=KOM[i][1-ro]
                for cr in (0,1): # kolor korzen-sasiad
                    J=[j for j in range(4) if KOM[j][ro]==cr]
                    cz={w:(dr*z[i] if k==cr else 0)}; lic=sum(z[j] for j in J)
                    for j in J:
                        if j==i: cz[e[i]]=cz.get(e[i],0)+2
                        else: cz[x[i,j]]=cz.get(x[i,j],0)+1
                    c1=mx[kol,(cr,1)]; q=dict(cz); q[w]=q.get(w,0)-c1*z[i]; le(q)
                    c0=mx[kol,(cr,0)]; raz=lic+(1 if k==cr else 0)-(1 if kol==cr else 0) # sasiedzi koloru cr korzenia poza y
                    q={a:-b for a,b in cz.items()}; q[w]=q.get(w,0)+raz*z[i]-c0*z[i]; le(q)
    for (q,k),D in EQ4.items():
        m=CE[q] if k else 6-CE[q]; D=dict(D); D[n4+q]=-m; eq.append(D);beq.append(0)
    for (q,k),D in EQ3.items():
        m=q if k else 3-q; D=dict(D); D[n3+q]=-m; eq.append(D);beq.append(0)
    eq.append({n4+q:1 for q in range(NK)});beq.append(comb(n,4)); eq.append({n3+q:1 for q in range(4)});beq.append(comb(n,3)); eq.append(SU);beq.append(comb(n,2)); eq.append({v:1 for v in xd.values()});beq.append(n)
    for (d,k),D in ST.items():
        D=dict(D); D[xd[d]]=D.get(xd[d],0)-.5*(d if k else n-1-d); eq.append(D);beq.append(0)
    for d in zakres:
        g=zak(s-1,t,d); D=dict(SA[d]); le({**D,xd[d]:-g[1]}) ; le({**{a:-b for a,b in D.items()},xd[d]:g[0]})
        g=zak(s,t-1,n-1-d); D=dict(SB[d]); le({**D,xd[d]:-g[1]}) ; le({**{a:-b for a,b in D.items()},xd[d]:g[0]})
    def mac(L):
        I,J,W=[],[],[]
        for i,D in enumerate(L):
            for j,v in D.items():
                if v: I.append(i);J.append(j);W.append(v)
        return coo_matrix((W,(I,J)),shape=(len(L),M)).tocsr()
    sk=1.0; t0=time.time(); res=linprog(np.zeros(M),A_ub=mac(ub),b_ub=bub,A_eq=mac(eq),b_eq=beq,bounds=(0,None),method='highs',options=dict(time_limit=lim))
    o={0:'PRZEPUSZCZA',2:'WYKLUCZONE',1:'limit'}.get(res.status,res.message); print(f'({s},{t}) n={n}: rodzajow par {len(typy)}, nierownosci {len(ub)}: {o} ({time.time()-t0:.0f}s)',flush=True); return res,typy
if __name__=='__main__':
    for s,t,N in ((3,4,(9,8)),(4,4,(18,17)),(4,5,(30,29,28,27,26,25,24))):
        for n in N:
            try: sprawdz(s,t,n)
            except Exception as ex: print(s,t,n,type(ex).__name__,ex)

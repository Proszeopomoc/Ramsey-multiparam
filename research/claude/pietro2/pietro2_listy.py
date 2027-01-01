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
    # powiazanie z listami: dla u o stopniu d: czerwone pary (u,v) z rr=a: tyle ile wierzcholkow stopnia a w A; krawedzie: trojkaty itd.
    L35={};L44={}
    for d in zakres: L35[d]=HA[d]; L44[d]=HB[n-1-d]
    LA={d:{} for d in zakres}; LB={d:{} for d in zakres} # (d)->(wiersz cechy)->kolumny
    for ti,(k,z) in enumerate(typy):
        o=ti*V
        for ro in (0,1):
            du=k+z[0]+z[1+ro]; inn=1+ro; dru=2-ro
            if k: # v w A: stopien w A = a ; czerwone krawedzie w N_A(v) = e_rr ; w A poza N(v): komorka (u czerw, v nieb)
                i=z[0]; dod(LA[du].setdefault(i,{}),o,1.); dod(LA[du].setdefault(9+i,{}),o+1,1.); dod(LA[du].setdefault(18+i,{}),o+1+inn,1.)
            else: # v w B: stopien w B = komorka (u nieb, v czerw) = dru ; krawedzie w niej ; i w bb
                i=z[dru]; dod(LB[du].setdefault(i,{}),o,1.); dod(LB[du].setdefault(9+i,{}),o+1+dru,1.); dod(LB[du].setdefault(18+i,{}),o+4,1.)
    def mac(L,M):
        I,J,W=[],[],[]
        for i,D in enumerate(L):
            for j,v in D.items():
                if v: I.append(i);J.append(j);W.append(v)
        return coo_matrix((W,(I,J)),shape=(len(L),M)).tocsr()
    wier=[];ind=[]
    for d in zakres:
        for LL,H,zn in ((LA,L35,'A'),(LB,L44,'B')):
            for i in range(27):
                D=dict(LL[d].get(i,{}))
                if D or H[d][:,i].any(): wier.append(D); ind.append((zn,d,i))
    if GRAF is not None:
        A=GRAF; X=np.zeros(M); tx={q:i for i,q in enumerate(typy)}
        for d in A.sum(1): X[xd[int(d)]]+=1
        for u in range(n):
            for v in range(n):
                if u==v: continue
                k=int(A[u,v]); I=[[y for y in range(n) if y not in (u,v) and (A[u,y],A[v,y])==c] for c in KOM]
                o=tx[k,tuple(map(len,I))]*V; X[o]+=.5
                for q in range(4): X[o+1+q]+=.5*A[np.ix_(I[q],I[q])].sum()/2
                for q,(a_,b_) in enumerate(pary): X[o+5+q]+=.5*A[np.ix_(I[a_],I[b_])].sum()
        for q in combinations(range(n),4): X[n4+KL[sum(int(A[a_,b_])<<i for i,(a_,b_) in enumerate(combinations(q,2)))]]+=1
        for a_,b_,c_ in combinations(range(n),3): X[n3+int(A[a_,b_]+A[a_,c_]+A[b_,c_])]+=1
        r1=max(abs(mac(eq,M)@X-np.array(beq))); r2=max(mac(ub,M)@X-np.array(bub))
        W=mac(wier,M)@X; cel=np.zeros(len(wier)); pos={k:i for i,k in enumerate(ind)}; zle=0
        for u in range(n):
            d=int(A[u].sum())
            for zn,S in (('A',[y for y in range(n) if A[u,y]]),('B',[y for y in range(n) if y!=u and not A[u,y]])):
                B=A[np.ix_(S,S)]; h=np.zeros(27)
                for y in range(len(S)):
                    N1=[z for z in range(len(S)) if B[y,z]]; N0=[z for z in range(len(S)) if z!=y and not B[y,z]]; g=len(N1); h[g]+=1; h[9+g]+=B[np.ix_(N1,N1)].sum()/2; h[18+g]+=B[np.ix_(N0,N0)].sum()/2
                H=(L35 if zn=='A' else L44)[d]; zle+=not (H==h).all(1).any()
                for i in np.nonzero(h)[0]: cel[pos[zn,d,int(i)]]+=h[i]
        print(f'kontrola n={n}: rownania {r1:.2g}, nierownosci {r2:.2g}, wiersze list {abs(W-cel).max():.2g}, histogramow spoza listy {zle}',flush=True); return
    rng=np.random.default_rng(0); kol=[]
    for d in zakres:
        for zn,H in (('A',L35[d]),('B',L44[d])):
            for j in set(rng.integers(0,len(H),60).tolist()): kol.append((zn,d,j))
    Aeq0=mac(eq,M); t0=time.time(); Aub=mac(ub,M)
    from scipy.sparse import hstack,vstack,csr_matrix,identity
    S=csr_matrix((len(ub),0)); wi={k:i for i,k in enumerate(ind)}
    for it in range(60):
        nk=len(kol); nw=len(wier)
        # wiersze: suma_kolumn = x_d ; cecha: lewa - suma w_j h_j + s+ - s- = 0 ; min suma s
        I,J,W=[],[],[]
        for c,(zn,d,j) in enumerate(kol):
            h=(L35 if zn=='A' else L44)[d][j]
            for i in np.nonzero(h)[0]: I.append(wi[zn,d,int(i)]);J.append(c);W.append(-float(h[i]))
        H1=coo_matrix((W,(I,J)),shape=(nw,nk)).tocsr(); W0=mac(wier,M)
        sumy=[];I,J,W=[],[],[]
        zz=[(zn,d) for d in zakres for zn in 'AB']
        for c,(zn,d,j) in enumerate(kol): I.append(zz.index((zn,d)));J.append(c);W.append(1.)
        H2=coo_matrix((W,(I,J)),shape=(len(zz),nk)).tocsr(); X2=coo_matrix(([-1.]*len(zz),(range(len(zz)),[xd[d] for _,d in zz])),shape=(len(zz),M)).tocsr()
        A_eq=vstack([hstack([Aeq0,csr_matrix((Aeq0.shape[0],nk+2*nw))]),hstack([W0,H1,identity(nw),-identity(nw)]),hstack([X2,H2,csr_matrix((len(zz),2*nw))])]).tocsr(); b=list(beq)+[0]*(nw+len(zz)); A_ub=hstack([Aub,csr_matrix((Aub.shape[0],nk+2*nw))]).tocsr(); c=np.concatenate([np.zeros(M+nk),np.ones(2*nw)])
        res=linprog(c,A_ub=A_ub,b_ub=bub,A_eq=A_eq,b_eq=b,bounds=(0,None),method='highs',options=dict(time_limit=lim))
        if res.status==2: print(f'({s},{t}) n={n}: WYKLUCZONE juz bez list ({time.time()-t0:.0f}s)',flush=True); return
        if res.status: print('status',res.status,res.message); return
        y=res.eqlin.marginals; yw=y[len(beq):len(beq)+nw]; yz=y[len(beq)+nw:]; now=0; zred=0
        for q,(zn,d) in enumerate(zz):
            H=(L35 if zn=='A' else L44)[d]; v=np.zeros(27)
            for i in range(27):
                if (zn,d,i) in wi: v[i]=yw[wi[zn,d,i]]
            rc=H@v-yz[q]   # koszt zredukowany = 0 - (-h.y + yz)
            zz_j=np.argsort(rc)[:15]
            for j in zz_j:
                if rc[j]<-1e-7 and (zn,d,int(j)) not in kol: kol.append((zn,d,int(j))); now+=1
            zred=min(zred,rc.min())
        if res.fun<1e-6: print(f'({s},{t}) n={n}: PRZEPUSZCZA (kolumn {nk}, krokow {it+1}, {time.time()-t0:.0f}s)',flush=True); return
        if now==0: print(f'({s},{t}) n={n}: WYKLUCZONE, niezgodnosc {res.fun:.4g} (kolumn {nk}, krokow {it+1}, {time.time()-t0:.0f}s)',flush=True); return
        if it%5==4: print('   krok',it+1,'niezgodnosc',round(res.fun,4),flush=True)
    print('limit krokow',res.fun)
def wcz(p):
    o={}
    for l in open(p): x=list(map(int,l.split())); o.setdefault(x[0],[]).append(x[1:])
    return {k:np.array(v,float) for k,v in o.items()}
HA=wcz('/tmp/h35.txt'); HB=wcz('/tmp/h44.txt')
GRAF=None
if __name__=='__main__':
    import gzip
    L=gzip.open('../../../data/r45_24.g6.gz','rt').read().split()
    for q in (0,1000,200000,352365):
        l=L[q]; n=ord(l[0])-63; A=np.zeros((n,n)); b=[(ord(c)-63)>>(5-i)&1 for c in l[1:] for i in range(6)]; k=0
        for j in range(1,n):
            for i in range(j): A[i,j]=A[j,i]=b[k]; k+=1
        if any(A[np.ix_(c,c)].sum()==12 for c in combinations(range(n),4)): A=1-A-np.eye(n)
        for m in (24,):
            GRAF=A[:m,:m]
            sprawdz(4,5,m)
    GRAF=None
    for n in map(int,sys.argv[1:]): sprawdz(4,5,n)

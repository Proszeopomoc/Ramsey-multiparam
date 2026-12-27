# Zegar dla każdego wierzchołka: jego rząd kolorów odczytany względem jego miejsca na okręgu (przesunięcie k = 1..41).
# Porównujemy go z zegarem wspólnym (większość), szukamy przesunięcia fazy s, przy którym pasuje najlepiej, i sprawdzamy sąsiadów.
import numpy as np, networkx as nx, sys
def load(g6,uk):
    G=[nx.to_numpy_array(nx.from_graph6_bytes(l.strip())) for l in open(g6,'rb') if l.strip()]
    P=[[int(x) for x in l.split('|')[1].split()] for l in open(uk)]
    return G,P
def analiza(A,p):
    n=len(p); L=np.array([[A[p[i],p[(i+k)%n]] for k in range(1,n)] for i in range(n)])  # n x (n-1)
    g=(L.mean(0)>0.5).astype(int)
    g=((g+g[::-1])>=1).astype(int) if False else g
    agr=(L==g).mean(1)
    sh=[];best=[]
    for i in range(n):
        sc=[]
        for s in range(-4,5):
            gs=np.array([g[(k-s-1)%n] if 0<=(k-s-1)%n<n-1 else 0 for k in range(1,n)])
            sc.append((L[i]==gs).mean())
        sh.append(int(np.argmax(sc))-4); best.append(max(sc))
    sync=np.array([(L[i]==L[(i+1)%n]).mean() for i in range(n)])
    return agr,np.array(sh),np.array(best),sync,L
for g6,uk,name in (('/tmp/kat/g60.g6','/tmp/kat/uk60.txt','(5,5,42)'),('/tmp/kat/los60.g6','/tmp/kat/ukl.txt','losowe')):
    G,P=load(g6,uk); A_=[];S_=[];B_=[];Y_=[];Z=[]
    for A,p in zip(G,P):
        a,s,b,y,L=analiza(A,p); A_.append(a.mean());S_.append((s!=0).mean());B_.append(b.mean());Y_.append(y.mean());Z.append(np.abs(s).max())
    print(f'{name:10s} grafów {len(G)} | zgodność zegara wierzchołka z zegarem wspólnym {np.mean(A_):.3f} | po dopasowaniu fazy {np.mean(B_):.3f} | wierzchołków z przesuniętą fazą {np.mean(S_):.2f} | zgodność z sąsiadem na okręgu {np.mean(Y_):.3f}')
G,P=load('/tmp/kat/g60.g6','/tmp/kat/uk60.txt')
# najlepszy graf (największa zgodność) szczegółowo
fits=[float(l.split()[0]) for l in open('/tmp/kat/uk60.txt')]; j=int(np.argmax(fits))
a,s,b,y,L=analiza(G[j],P[j])
print('najlepszy graf nr',j+1,'zgodność',fits[j])
print('fazy wierzchołków kolejno po okręgu:',' '.join(f'{x:+d}' for x in s))
print('zgodność zegara każdego wierzchołka:',' '.join(f'{x:.2f}' for x in a))
print('czerwonych na wierzchołek:',' '.join(str(int(x)) for x in L.sum(1)))
print('---')
cnt=[];mins=[]
for idx,(A,p) in enumerate(zip(G,P)):
    a,s,b,y,L=analiza(A,p); st=np.where(a<0.65)[0]; cnt.append(len(st)); mins.append(a.min())
print('obcych (zgodność <0,65) na graf:',np.bincount(cnt),' najniższa zgodność min/śr',np.min(mins).round(2),np.mean(mins).round(2))
# graf 19 bez obcego wierzchołka: czy reszta to idealny zegar na 41?
A,p=G[j],P[j]; a,*_=analiza(A,p); out=p[int(np.argmin(a))]
q=[v for v in p if v!=out]; n=41
M=np.array([[A[q[i],q[(i+k)%n]] for k in range(1,n)] for i in range(n)])
g=(M.mean(0)>0.5).astype(int); print('graf',j+1,'bez obcego: zgodność 41 zegarów z jednym wspólnym',(M==g).mean().round(3),'| idealnych wierzchołków',int(((M==g).mean(1)==1).sum()),'z 41')

# Equal spacing, exact: edges at distance 1, non-edges at one common distance d.
# Classical MDS: points exist iff B = -1/2 H D2 H is PSD; dimension = rank(B).
import numpy as np, itertools, networkx as nx
def circ(n,S): return n,[(i,j) for i in range(n) for j in range(i+1,n) if min((j-i)%n,(i-j)%n) in S]
def paley(p):
    qr={(x*x)%p for x in range(1,p)}; return p,[(i,j) for i in range(p) for j in range(i+1,p) if (j-i)%p in qr]
def scan(n,E):
    A=np.zeros((n,n)); 
    for i,j in E: A[i,j]=A[j,i]=1
    J=np.ones((n,n)); I=np.eye(n); H=I-J/n; out=[]
    for d in np.linspace(0.3,3,2701):
        D2=A*1+(J-I-A)*d*d; B=-0.5*H@D2@H; w=np.linalg.eigvalsh(B)
        if w.min()>-1e-9: out.append((d,int((w>1e-9).sum())))
    return out
cases=[('R(3,3)=6','C5',circ(5,{1})),('R(3,4)=9','C8(1,4)',circ(8,{1,4})),('R(3,5)=14','C13(1,5)',circ(13,{1,5})),('R(4,4)=18','Paley17',paley(17)),('R(5,5)>37','Paley37',paley(37))]
for R,name,(n,E) in cases:
    for col,EE in (('czerwony',E),('niebieski',[p for p in itertools.combinations(range(n),2) if p not in set(E)])):
        o=scan(n,EE)
        if not o: print(f'{R:10s} {name:8s} {col:9s}: brak układu z dwiema odległościami'); continue
        mind=min(r for _,r in o); ds=[d for d,r in o if r==mind]
        far=[ (d,r) for d,r in o if d>1]
        print(f'{R:10s} {name:8s} {col:9s}: min wymiar={mind} (d={ds[0]:.4f}..{ds[-1]:.4f}); z d>1: '+(f'wymiar {min(r for _,r in far)} przy d={[d for d,r in far if r==min(r for _,r in far)][0]:.4f}' if far else 'niemożliwe'))

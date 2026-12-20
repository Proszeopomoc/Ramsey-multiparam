# Squares (4-cycles) in critical graphs: what is actually true, measured on complete data.
# Red C4 count = sum over pairs of C(codeg_red, 2) / 2.
import networkx as nx, numpy as np, itertools, random
def circ(n,S): return nx.Graph([(i,j) for i in range(n) for j in range(i+1,n) if (j-i)%n in S or (i-j)%n in S])
def data(G):
    A=nx.to_numpy_array(G); n=len(A); C=A@A; iu=np.triu_indices(n,1)
    cod=C[iu]; red=A[iu]>0
    m=int(A.sum()//2); T=int(np.trace(A@A@A)//6)
    C4=int(sum(c*(c-1)//2 for c in cod.astype(int))//2)
    return dict(n=n,m=m,T=T,C4=C4,
        cod_red=cod[red].astype(int), cod_blue=cod[~red].astype(int))
def load(f,k=None):
    L=open(f).read().split()
    if k: random.seed(0); L=random.sample(L,min(k,len(L)))
    return [nx.from_graph6_bytes(s.encode()) for s in L]
fams=[("(3,3) n=5",[circ(5,{1})]),("(3,4) n=8",load('data/r34_8.g6')),
      ("(3,5) n=13",[circ(13,{1,5,8,12})]),("(4,4) n=17",[circ(17,{1,2,4,8,9,13,15,16})]),
      ("(3,6) n=17",load('data/r36_17.g6')),("(3,7) n=22",load('data/r37_22.g6',40)),
      ("(4,5) n=24",load('data/r45_24.g6',40)),("(4,6) n=35",load('data/r46_35some.g6',40)),
      ("(5,5) n=42",load('data/r55_42some.g6',40))]
out=[]
def say(x): print(x,flush=True); out.append(x)
say("Measured on complete/large samples of each critical family:")
say(" family      |  n |  m  |  T  |  C4  | red codeg range | blue codeg range | C4 / (n*C(d,2))")
for name,Gs in fams:
    D=[data(G) for G in Gs]
    n=D[0]['n']; m=int(np.mean([d['m'] for d in D])); T=int(np.mean([d['T'] for d in D]))
    C4=int(np.mean([d['C4'] for d in D]))
    rl=min(d['cod_red'].min() for d in D); rh=max(d['cod_red'].max() for d in D)
    bl=min(d['cod_blue'].min() for d in D); bh=max(d['cod_blue'].max() for d in D)
    dbar=2*m/n; ref=n*dbar*(dbar-1)/2
    say(f" {name:12s}| {n:2d} | {m:3d} | {T:3d} | {C4:4d} |   {rl:2d} .. {rh:2d}        |   {bl:2d} .. {bh:2d}        | {C4/ref:.3f}")
say("")
say("The last column is C4 divided by the number of 2-paths — i.e. the average")
say("'how often does a 2-path close into a square'.  If that ratio were bounded")
say("above by something provable, it would be exactly the missing inequality.")
open('results/kwadraty.txt','w').write("\n".join(out)+"\n")

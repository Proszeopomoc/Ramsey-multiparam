# Points exactly equidistant = regular simplex: n points, ALL pairs at the same distance.
# Hard fact: n equidistant points need exactly n-1 dimensions (3D allows at most 4).
# Our two-distance picture has red = 1, blue = b; b = 1 would BE the simplex.
# So (b - 1) measures how far a graph is from perfect equal spacing. Test it on all
# graphs of every family against degree-matched random controls.
import networkx as nx, numpy as np, random
def bval(G):
    n=G.number_of_nodes(); A=nx.to_numpy_array(G); J=np.eye(n)-1/n
    mu=np.linalg.eigvalsh(J@A@J).min()
    return float(np.sqrt(abs(mu)/(abs(mu)-1)))
def circ(n,S): return nx.Graph([(i,j) for i in range(n) for j in range(i+1,n) if (j-i)%n in S or (i-j)%n in S])
def load(f,k=None):
    L=open(f).read().split()
    if k: random.seed(11); L=random.sample(L,min(k,len(L)))
    return [nx.from_graph6_bytes(s.encode()) for s in L]
def ctrl(Gs): return [nx.Graph(nx.random_degree_sequence_graph([d for _,d in G.degree()],seed=i,tries=50)) for i,G in enumerate(Gs)]
fams=[('(3,5) n=13',[circ(13,{1,5,8,12})]),('(4,4) n=17',[circ(17,{1,2,4,8,9,13,15,16})]),
      ('(3,6) n=17',load('data/r36_17.g6')),('(3,7) n=22',load('data/r37_22.g6',120)),
      ('(4,5) n=24',load('data/r45_24.g6',150)),('(4,6) n=35',load('data/r46_35some.g6')),
      ('(5,5) n=42',load('data/r55_42some.g6'))]
out=[]
def say(x): print(x,flush=True); out.append(x)
say("Distance from a perfect simplex, b - 1 (0 = all points exactly equidistant):")
say("family      | graphs | real b-1 min..max      | random b-1 min..max     | separated?")
for name,Gs in fams:
    R=np.array([bval(G) for G in Gs])-1; Q=np.array([bval(G) for G in ctrl(Gs)])-1
    sep='YES' if R.max()<Q.min() or R.min()>Q.max() else 'no'
    say(f"{name:11s} | {len(Gs):6d} | {R.min():.4f}..{R.max():.4f}      | {Q.min():.4f}..{Q.max():.4f}     | {sep}")
say("\nHard geometric limit: k equidistant points need k-1 dimensions.")
for d in [2,3,4,5,10,41]:
    say(f"  in {d:2d} dimensions at most {d+1:2d} points can be exactly equidistant")
say("  a (5,5) graph on 42 points would need 41 dimensions for perfect equal spacing")
open('results/simpleks.txt','w').write("\n".join(out)+"\n")

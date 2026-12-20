# "Square or rectangle?" — for each critical Ramsey graph, embed it with rigid
# distances (red = 1, blue = b) and measure how stretched the result is:
# aspect = spread along the 1st principal axis / spread along the 3rd.
# aspect = 1 means a perfect "square" (equal in all directions), > 1 a "rectangle".
import networkx as nx, numpy as np, random, itertools
def aspect(G,k=3):
    n=G.number_of_nodes(); A=nx.to_numpy_array(G); J=np.eye(n)-1/n
    mu=np.linalg.eigvalsh(J@A@J).min(); b2=abs(mu)/(abs(mu)-1)
    D2=np.where(A>0,1.0,b2); np.fill_diagonal(D2,0); B=-0.5*J@D2@J
    w=np.sort(np.maximum(np.linalg.eigvalsh(B),0))[::-1]
    return float(w[0]/w[k-1]), float(w[0]/w[1])
def circ(n,S): return nx.Graph([(i,j) for i in range(n) for j in range(i+1,n) if (j-i)%n in S or (i-j)%n in S])
fams=[("R(3,3) n=5",[circ(5,{1})]),("R(3,4) n=8",[nx.from_graph6_bytes(s.encode()) for s in open('data/r34_8.g6').read().split()]),
      ("R(3,5) n=13",[circ(13,{1,5,8,12})]),("R(4,4) n=17",[circ(17,{1,2,4,8,9,13,15,16})]),
      ("R(3,6) n=17",[nx.from_graph6_bytes(s.encode()) for s in open('data/r36_17.g6').read().split()])]
L=open('data/r37_22.g6').read().split(); random.seed(1)
fams.append(("R(3,7) n=22",[nx.from_graph6_bytes(s.encode()) for s in random.sample(L,30)]))
L=open('data/r45_24.g6').read().split()
fams.append(("R(4,5) n=24",[nx.from_graph6_bytes(s.encode()) for s in random.sample(L,30)]))
fams.append(("R(4,6) n=35",[nx.from_graph6_bytes(s.encode()) for s in open('data/r46_35some.g6').read().split()[:30]]))
fams.append(("R(5,5) n=42",[nx.from_graph6_bytes(s.encode()) for s in open('data/r55_42some.g6').read().split()[:30]]))
out=[]
def say(x): print(x,flush=True); out.append(x)
say("Shape of the rigid embedding: 1.00 = perfectly 'square' (same spread every way).")
say("family       n  | 1st/3rd axis | 1st/2nd axis | shape")
for name,Gs in fams:
    a=np.mean([aspect(G)[0] for G in Gs]); b=np.mean([aspect(G)[1] for G in Gs])
    say(f"{name:13s}  | {a:6.3f}       | {b:6.3f}       | {'kwadrat' if a<1.15 else 'prostokat'}")
say("\nSame for the small solid figures we built:")
import subprocess
P=(1+5**0.5)/2
def nrm(V):
    V=np.array(V,float); return V/np.linalg.norm(V,axis=1).max()
ico=nrm([s for x in [(0,1,P),(0,1,-P),(0,-1,P),(0,-1,-P)] for s in [x,(x[1],x[2],x[0]),(x[2],x[0],x[1])]])
G=nx.Graph(); G.add_nodes_from(range(12))
for i in range(12):
    for j in range(i+1,12):
        if abs(np.linalg.norm(ico[i]-ico[j])-1.051462)<1e-5: G.add_edge(i,j)
a,b=aspect(G); say(f"dwudziestoscian  | {a:6.3f}       | {b:6.3f}       | {'kwadrat' if a<1.15 else 'prostokat'}")
open('results/kwadrat_prostokat.txt','w').write("\n".join(out)+"\n")

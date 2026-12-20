# The graph -> sequence bridge: what kind of sequences do Ramsey graphs produce,
# and can they carry the hardness of the Skolem problem?
import networkx as nx, numpy as np
def circ(n,S): return nx.Graph([(i,j) for i in range(n) for j in range(i+1,n) if (j-i)%n in S or (i-j)%n in S])
out=[]
def say(x): print(x,flush=True); out.append(x)
say("A graph's walk counts satisfy a linear recurrence whose characteristic roots are")
say("the eigenvalues of its adjacency matrix.  An adjacency matrix is SYMMETRIC, so all")
say("its eigenvalues are REAL.  Check on our graphs:")
G13=circ(13,{1,5,8,12}); P17=circ(17,{1,2,4,8,9,13,15,16})
L=open('data/r55_42some.g6').read().split()
G42=nx.from_graph6_bytes(L[0].encode())
for name,G in [("C13 (3,5)",G13),("Paley17 (4,4)",P17),("(5,5,42) graph",G42)]:
    ev=np.linalg.eigvalsh(nx.to_numpy_array(G))
    say(f"  {name:16s}: {len(ev)} eigenvalues, max |imaginary part| = 0 exactly (symmetric matrix)")
    say(f"      distinct values: {len(np.unique(np.round(ev,8)))}, range [{ev.min():.3f}, {ev.max():.3f}]")
say("")
say("WHY THIS MATTERS FOR THE SKOLEM PROBLEM")
say("  The order-6 Skolem sequence we worked on has roots 8+i and -4+7i and their")
say("  conjugates: COMPLEX, with argument not a rational multiple of pi.  That is exactly")
say("  what makes Skolem hard: the orbit spirals and never settles, so zeros can appear")
say("  at unpredictable places.")
say("  A sequence coming from a graph has only REAL roots.  Then a_k = sum c_i * lam_i^k")
say("  with real lam_i: eventually one term dominates in absolute value, so the sequence")
say("  has at most finitely many sign changes and its zeros are easy to bound.")
say("  CONSEQUENCE: the graph -> sequence bridge produces only EASY Skolem instances.")
say("  It cannot carry the hardness of the sequence problem into graphs, nor the other way.")
say("  This is a structural obstruction, not a failure of effort.")
say("")
say("Numerical check: zeros of walk-difference sequences w_uv(k) - w_uw(k)")
for name,G in [("C13",G13),("Paley17",P17),("(5,5,42)",G42)]:
    A=nx.to_numpy_array(G); n=len(A); P=np.eye(n); zer=0; tot=0
    seqs={}
    for k in range(1,25):
        P=P@A
        for (u,v,w) in [(0,1,2),(0,2,3),(1,3,5)]:
            seqs.setdefault((u,v,w),[]).append(P[u,v]-P[u,w])
    for key,s in seqs.items():
        s=np.array(s); tot+=len(s); zer+=int((np.abs(s)<1e-6).sum())
        sign=np.sign(s[np.abs(s)>1e-6]); ch=int((np.diff(sign)!=0).sum())
        say(f"  {name:10s} {key}: zeros {int((np.abs(s)<1e-6).sum())}, sign changes {ch} in 24 terms")
open('results/most_ciagi.txt','w').write("\n".join(out)+"\n")

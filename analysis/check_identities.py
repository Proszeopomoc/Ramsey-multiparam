# Numerical verification of the second-moment identities on random colourings.
import itertools, random, networkx as nx
from math import comb
def check(G):
    n=G.number_of_nodes(); V=list(G.nodes()); A={v:set(G[v]) for v in V}
    d={v:len(A[v]) for v in V}; b={v:n-1-d[v] for v in V}
    TR=TB=K4R=K4B=0; sx2=sy2=0; tR={v:0 for v in V}; tB={v:0 for v in V}
    redends=0; blueends=0
    for u,w in itertools.combinations(V,2):
        if w in A[u]:
            x=len((A[u]&A[w])-{u,w}); sx2+=x*x
            redends+=x*(d[u]-1-x)+x*(d[w]-1-x)
        else:
            y=sum(1 for z in V if z not in (u,w) and z not in A[u] and z not in A[w]); sy2+=y*y
            blueends+=y*(b[u]-1-y)+y*(b[w]-1-y)
    for t in itertools.combinations(V,3):
        e=[t[1] in A[t[0]], t[2] in A[t[0]], t[2] in A[t[1]]]
        if all(e):
            TR+=1
            for z in t: tR[z]+=1
        elif not any(e):
            TB+=1
            for z in t: tB[z]+=1
    for q in itertools.combinations(V,4):
        es=[y in A[x] for x,y in itertools.combinations(q,2)]
        if all(es): K4R+=1
        elif not any(es): K4B+=1
    A_l=n*TR-sum(d[v]*tR[v] for v in V)+sx2-4*K4R
    A_r=sum(comb(b[v],3) for v in V)-blueends//2-4*K4B
    B_l=sum(d[v]*tB[v] for v in V)+sy2-(2*n-3)*TB-4*K4B
    B_r=sum(comb(d[v],3) for v in V)-redends//2-4*K4R
    return A_l==A_r, B_l==B_r
if __name__=="__main__":
    res=[check(nx.gnp_random_graph(random.Random(i).randint(6,13),random.Random(i).random(),seed=i)) for i in range(40)]
    print("identity A holds on", sum(a for a,_ in res),"/40;  identity B holds on", sum(b for _,b in res),"/40")

# Focus: the icosahedron for (5,5) and the octahedron+edge-midpoints figure for (4,5).
import itertools, numpy as np, networkx as nx
P=(1+5**0.5)/2
def nrm(V):
    V=np.array(V,float); return V/np.linalg.norm(V,axis=1).max()
ico=nrm([s for a in [(0,1,P),(0,1,-P),(0,-1,P),(0,-1,-P)] for s in [a,(a[1],a[2],a[0]),(a[2],a[0],a[1])]])
octa=nrm([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)])
def mids(V):
    D=[(np.linalg.norm(V[i]-V[j]),i,j) for i in range(len(V)) for j in range(i+1,len(V))]
    m=min(d for d,_,_ in D)
    return np.array([(V[i]+V[j])/2 for d,i,j in D if abs(d-m)<1e-9])
def classes(V):
    n=len(V); C={}; vals=[]
    for i in range(n):
        for j in range(i+1,n):
            d=round(float(np.linalg.norm(V[i]-V[j])),6)
            if d not in vals: vals.append(d)
            C[(i,j)]=d
    return C,sorted(vals)
def graph(V,C,red):
    n=len(V); G=nx.Graph(); G.add_nodes_from(range(n))
    for (i,j),d in C.items():
        if d in red: G.add_edge(i,j)
    return G
def cl(G): return max(len(c) for c in nx.find_cliques(G)) if G.number_of_edges() else 1
def best(V,label):
    C,vals=classes(V); n=len(V); res=[]
    for m in range(1<<len(vals)):
        red={v for k,v in enumerate(vals) if m>>k&1}
        G=graph(V,C,red); H=nx.complement(G)
        res.append((cl(G)+cl(H),cl(G),cl(H),sorted(red)))
    res.sort()
    print(f"\n{label}: {n} points, distances {vals}")
    for tot,r,b,red in res[:4]:
        print(f"   red = {red}  -> no red K{r+1}, no blue K{b+1}   (R({r+1},{b+1}) > {n})")
    return vals
v1=best(ico,"Dwudziestoscian (icosahedron)")
v2=best(np.vstack([octa,mids(octa)]),"Osmioscian + srodki krawedzi")
# structure of the icosahedron's best colouring
C,vals=classes(ico)
G=graph(ico,C,{vals[0]})
print("\nIcosahedron, red = shortest distance (the 30 edges):")
print("  red graph = the icosahedron's edge graph: 5-regular, 12 vertices, max clique",cl(G))
print("  blue graph = complement: ",cl(nx.complement(G)),"max clique; blue = 'middle' + 'diameter' distances")
print("  so R(4,4) > 12 from a single icosahedron.")

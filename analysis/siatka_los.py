# Larger lattices: too many distance classes to enumerate, so sample random
# red/blue splits of the distance classes and keep the best.
import subprocess, random, itertools, numpy as np, sys
def grid(X,Y,Z): return [(a,b,c) for a in range(X) for b in range(Y) for c in range(Z)]
def classes(P):
    D={}
    for i,p in enumerate(P):
        for j,q in enumerate(P):
            if i<j: D[(i,j)]=sum((p[k]-q[k])**2 for k in range(3))
    return D, sorted(set(D.values()))
def cliq(adj,n,k):
    # does a clique of size k exist?  simple pruned search
    def ext(cand,sz):
        if sz==k: return True
        if sz+len(cand)<k: return False
        for idx,v in enumerate(cand):
            if ext([u for u in cand[idx+1:] if adj[v][u]],sz+1): return True
        return False
    return ext(list(range(n)),0)
def test(X,Y,Z,s,t,tries=4000,seed=0):
    P=grid(X,Y,Z); n=len(P); D,V=classes(P); rnd=random.Random(seed)
    best=None
    for _ in range(tries):
        m={v:rnd.random()<0.5 for v in V}
        red=[[False]*n for _ in range(n)]
        for (i,j),d in D.items():
            red[i][j]=red[j][i]=m[d]
        blue=[[(i!=j) and not red[i][j] for j in range(n)] for i in range(n)]
        if cliq(red,n,s) or cliq(blue,n,t): continue
        return True,[v for v in V if m[v]]
    return False,None
for (X,Y,Z) in [(7,7,1),(8,8,1),(6,6,2),(5,5,3),(4,4,4),(9,9,1),(10,10,1)]:
    ok,r=test(X,Y,Z,5,5)
    print(f"grid {X}x{Y}x{Z}: {X*Y*Z:3d} points -> R(5,5) > {X*Y*Z}? {'YES, red distances '+str(r) if ok else 'not found in 4000 random splits'}",flush=True)

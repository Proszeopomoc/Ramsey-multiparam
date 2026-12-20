# Grafy K42 z inwolucja bez punktow stalych: 42 = 21 par. A = [[B,C],[C,B]] => spektrum = spec(B+C) u spec(B-C)
import sys, collections
from pynauty import Graph, autgrp, certificate
from sympy import Matrix, symbols
sys.path.insert(0,'analysis')
from pierwsze_grafy import g6
x=symbols('x')
L=[l for l in open('data/r55_42some.g6') if l.strip()]
stats=collections.Counter(); certs=set(); inner=collections.Counter(); ok_all=True
exoo_src=open('lean/RamseyCore/Exoo42.lean').read()
for l in L:
    A=g6(l); n=42
    G=Graph(n, adjacency_dict={v:[u for u in range(n) if A[v][u]] for v in range(n)})
    gens,_,_,orbits,norb=autgrp(G)
    if not gens: continue
    s=gens[0]; reps=[]; seen=set()
    for v in range(n):
        if v not in seen: reps.append(v); seen|={v,s[v]}
    B=Matrix(21,21,lambda i,j: A[reps[i]][reps[j]])
    C=Matrix(21,21,lambda i,j: A[reps[i]][s[reps[j]]])
    cp=Matrix(A).charpoly(x).as_expr()
    ok=(cp-((B+C).charpoly(x).as_expr()*(B-C).charpoly(x).as_expr())).expand()==0
    ok_all&=ok
    inner[sum(A[v][s[v]] for v in reps)]+=1
    Q=B+C  # wagi 0,1,2 miedzy parami
    stats[tuple(sorted(collections.Counter(int(Q[i,j]) for i in range(21) for j in range(i+1,21)).items()))]+=1
    # iloraz jako graf kolorowany krawedziowo -> certyfikat izomorfizmu (podzial wag na 2 grafy)
    E1={i:[j for j in range(21) if j!=i and Q[i,j]>=1] for i in range(21)}
    E2={i:[j for j in range(21) if j!=i and Q[i,j]==2] for i in range(21)}
    adj={i:E1[i]+[i+21] for i in range(21)}
    for i in range(21): adj[i+21]=[j+21 for j in E2[i]]
    certs.add(certificate(Graph(42,adjacency_dict=adj,vertex_coloring=[set(range(21)),set(range(21,42))])))
print("spektrum = spec(B+C) u spec(B-C) dla wszystkich:", ok_all)
print("krawedzi wewnatrz par (v, s(v)) [ile par jest czerwonych]:", dict(inner))
print("rozklad wag ilorazu (0,1,2) miedzy parami:", dict(stats))
print("roznych ilorazow 21-wierzcholkowych (dokladnie, z dokl. do izomorfizmu grafu wazonego):", len(certs))

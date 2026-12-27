# Ile grafów (4,5,24) z pełnego katalogu to dokładne zegary (cyrkulanty)? Wszystkie zbiory odległości S ⊆ {1..12}.
import itertools, networkx as nx, pynauty
n=24
def bad(A,k):  # czy jest klika rozmiaru k
    return any(len(c)>=k for c in nx.find_cliques(A))
cs=set(); good=0
for m in range(1<<12):
    S={d+1 for d in range(12) if m>>d&1}
    G=nx.Graph(); G.add_nodes_from(range(n))
    G.add_edges_from((i,j) for i in range(n) for j in range(i+1,n) if min(j-i,n-j+i) in S)
    if bad(G,4) or bad(nx.complement(G),5): continue
    good+=1; cs.add(pynauty.certificate(pynauty.Graph(n,adjacency_dict={v:list(G[v]) for v in G})))
print('zbiorów S dających zegar (4,5) na 24:',good,' różnych grafów:',len(cs))
F='/mnt/user-data/uploads/ramsey-claude/research/claude/stopnie/r45_24.g6'
hit=0;tot=0
for l in open(F,'rb'):
    l=l.strip()
    if not l: continue
    tot+=1; G=nx.from_graph6_bytes(l)
    if pynauty.certificate(pynauty.Graph(n,adjacency_dict={v:list(G[v]) for v in G})) in cs: hit+=1
print('w katalogu',tot,'grafów, z tego dokładnych zegarów:',hit)

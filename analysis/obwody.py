# Version 1: layers by steps from a centre (BFS in one colour). For each layer:
# is it a closed perimeter (Hamiltonian cycle in that colour)? how do layers connect?
# Control: random graphs with the same degree sequence.
import subprocess, random, collections, networkx as nx, json, sys
HAM=subprocess.Popen(['analysis/c/ham'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
def ham(G,S):
    S=list(S); k=len(S)
    if k<3: return None
    idx={u:i for i,u in enumerate(S)}
    masks=[sum(1<<idx[w] for w in G[u] if w in idx) for u in S]
    HAM.stdin.write(f"{k} "+" ".join(map(str,masks))+"\n"); HAM.stdin.flush()
    return HAM.stdout.readline().strip()=='1'
def layers(G,v):
    dist=nx.single_source_shortest_path_length(G,v); L=collections.defaultdict(list)
    for u,d in dist.items():
        if d>0: L[d].append(u)
    return [L[d] for d in sorted(L)], len(dist)<G.number_of_nodes()
def profile(Gs, centres=6):
    out=collections.Counter(); nlay=collections.Counter(); hamc=collections.Counter(); tot=collections.Counter()
    links=[]
    for G in Gs:
        for colour in ('R','B'):
            H=G if colour=='R' else nx.complement(G)
            for v in random.Random(0).sample(list(H),centres):
                L,disc=layers(H,v); nlay[(colour,len(L),disc)]+=1
                for i,S in enumerate(L):
                    h=ham(H,S)
                    if h is not None: tot[(colour,i+1)]+=1; hamc[(colour,i+1)]+=h
                if len(L)>=2:
                    links.append(min(sum(1 for w in H[u] if w in set(L[0])) for u in L[1]))
    return dict(nlay), {k:f"{hamc[k]}/{tot[k]}" for k in sorted(tot)}, (min(links),sum(links)/len(links)) if links else None
def load(f,k):
    L=open(f).read().split(); random.seed(1)
    return [nx.from_graph6_bytes(s.encode()) for s in random.sample(L,min(k,len(L)))]
def control(Gs):
    return [nx.Graph(nx.random_degree_sequence_graph([d for _,d in G.degree()],seed=i,tries=50)) for i,G in enumerate(Gs)]
res={}
def circ(n,S): return nx.Graph([(i,j) for i in range(n) for j in range(i+1,n) if (j-i)%n in S or (i-j)%n in S])
for name,Gs in [('C13 (3,5)',[circ(13,{1,5,8,12})]),('Paley17 (4,4)',[circ(17,{1,2,4,8,9,13,15,16})]),
                ('(4,5,24)',load('data/r45_24.g6',20)),('(5,5,42)',load('data/r55_42some.g6',20))]:
    for tag,GG in [('real',Gs),('random same degrees',control(Gs))]:
        p=profile(GG, centres=min(6,GG[0].number_of_nodes()))
        res[f"{name} {tag}"]=str(p)
        print(f"{name:14s} {tag:20s} layers(colour,count,disconnected): {p[0]}\n{'':36s} closed perimeter per layer: {p[1]}   min/avg links of layer-2 vertex to layer 1: {p[2]}",flush=True)
json.dump(res,open('results/obwody_v1.json','w'),indent=1)

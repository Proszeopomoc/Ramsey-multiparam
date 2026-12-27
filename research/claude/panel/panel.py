import numpy as np, networkx as nx, random, subprocess, json, pynauty
random.seed(11); rng=np.random.default_rng(11)
D='/home/claude/ramsey-multiparam/data/'
def load(f,k=None):
    L=[l.strip() for l in open(f,'rb') if l.strip()]
    if k and len(L)>k: L=random.sample(L,k)
    return [nx.from_graph6_bytes(x) for x in L]
def rS(A):
    n=len(A); M=A-(1-A-np.eye(n)); w=np.sort(np.linalg.eigvalsh(M)); s=np.diff(w); a,b=s[:-1],s[1:]; m=np.maximum(a,b); ok=m>1e-9
    return np.mean(np.minimum(a,b)[ok]/m[ok]) if ok.any() else 0.0
def ctrl(G):
    H=G.copy()
    try: nx.double_edge_swap(H,nswap=40*H.number_of_nodes(),max_tries=10**6,seed=int(rng.integers(1e9)))
    except Exception: pass
    return H
def arr(G): return nx.to_numpy_array(G,nodelist=sorted(G))
fam=[('(3,3)',3,3,6,'/tmp/full/c5.g6'),('(3,4)',3,4,9,D+'r34_8.g6'),('(3,5)',3,5,14,D+'r35_13.g6'),('(3,6)',3,6,18,D+'r36_17.g6'),('(3,7)',3,7,23,D+'r37_22.g6'),
     ('(3,9)',3,9,36,D+'r39_35.g6'),('(4,4)',4,4,18,D+'r44_17.g6'),('(4,5)',4,5,25,'/tmp/r45/s2000.g6'),('(4,6)',4,6,None,D+'r46_35some.g6'),('(5,5)',5,5,None,D+'r55_42some.g6')]
luka={'(3,3)':0,'(3,4)':0,'(3,5)':0,'(3,6)':1,'(3,7)':1,'(3,9)':0,'(4,4)':0,'(4,5)':0,'(4,6)':'≥2','(5,5)':1}
lad={'(3,3)':0,'(3,4)':1,'(3,5)':0,'(3,6)':2,'(3,7)':2,'(3,9)':1,'(4,4)':0,'(4,5)':7,'(4,6)':'3–7','(5,5)':'4–7'}
rows=[]
for name,s,t,R,f in fam:
    G=load(f,150); n=G[0].number_of_nodes()
    deg=[d for g in G for _,d in g.degree()]
    sym=np.mean([pynauty.autgrp(pynauty.Graph(n,adjacency_dict={v:list(g[v]) for v in g}))[1]>1 for g in G])
    r=np.mean([rS(arr(g)) for g in G]); rc=np.mean([rS(arr(ctrl(g))) for g in G for _ in range(max(1,60//len(G)))])
    # ostrość: porządek w ostatnich 10%
    m9=max(2,round(0.9*n)); sub=[nx.convert_node_labels_to_integers(g.subgraph(random.sample(range(n),m9))) for g in G for _ in range(max(1,60//len(G)))]
    r9=np.mean([rS(arr(g)) for g in sub]); rc9=np.mean([rS(arr(ctrl(g))) for g in sub])
    gap=rc-r; gap9=rc9-r9; ostr=(gap-gap9)/gap if gap>0.01 else float('nan')
    # łańcuch: najlepsza zgodność (lan2) na próbce do 40
    with open('/tmp/full/t.g6','wb') as o:
        for g in G[:40]: o.write(nx.to_graph6_bytes(g,header=False))
    fit=[float(l.split()[0]) for l in subprocess.run(['/tmp/lan/lan2','100000'],stdin=open('/tmp/full/t.g6'),capture_output=True,text=True).stdout.split('\n') if l]
    with open('/tmp/full/c.g6','wb') as o:
        for g in G[:40]: o.write(nx.to_graph6_bytes(ctrl(g),header=False))
    fitc=[float(l.split()[0]) for l in subprocess.run(['/tmp/lan/lan2','100000'],stdin=open('/tmp/full/c.g6'),capture_output=True,text=True).stdout.split('\n') if l]
    lanc=(max(fit)-max(fitc))/(1-max(fitc)) if max(fitc)<1 else float('nan')
    row=dict(rodzina=name,s=s,t=t,R=R,n=n,grafow_w_probce=len(G),stopnie=f'{min(deg)}–{max(deg)}',symetryczne=round(float(sym),2),r=round(float(r),3),r_losowe=round(float(rc),3),odstep=round(float(gap),3),ostrosc=round(float(ostr),2) if ostr==ostr else None,lancuch_nadwyzka=round(float(lanc),2) if lanc==lanc else None,luka_zegara=luka[name],ladunek=lad[name])
    rows.append(row); print(row,flush=True)
json.dump(rows,open('/tmp/full/panel.json','w'),ensure_ascii=False,indent=1)

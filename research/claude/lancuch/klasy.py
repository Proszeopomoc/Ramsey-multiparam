import subprocess, numpy as np, networkx as nx, pynauty, os
D='/home/claude/ramsey-multiparam/data'
fam=[('(3,4)','r34_8','R=9'),('(3,5)','r35_13','R=14'),('(4,4)','r44_17','R=18'),('(3,6)','r36_17','R=18'),('(3,7)','r37_22','R=23'),('(3,9)','r39_35','R=36'),('(5,5)','r55_42some','43–46'),('(4,6)','r46_35some','36–40')]
def fit(path,circ):
    a=['/tmp/lan/lan2','150000']+(['c'] if circ else [])
    out=subprocess.run(a,stdin=open(path),capture_output=True,text=True).stdout.split('\n')
    return np.array([float(l.split()[0]) for l in out if l])
rows=[]
for name,f,st in fam:
    p=f'{D}/{f}.g6'; G=[nx.from_graph6_bytes(l.strip()) for l in open(p,'rb') if l.strip()]
    n=G[0].number_of_nodes()
    lin=fit(p,0); cir=fit(p,1)
    aut=[pynauty.autgrp(pynauty.Graph(n,adjacency_dict={v:list(H[v]) for v in H}))[1] for H in G]
    deg=[d for H in G for _,d in H.degree()]
    with open('/tmp/lan/rr.g6','wb') as o:
        for i in range(30):
            H=G[i%len(G)].copy(); nx.double_edge_swap(H,nswap=40*n,max_tries=10**6,seed=i); o.write(nx.to_graph6_bytes(H,header=False))
    rl=fit('/tmp/lan/rr.g6',0); rc=fit('/tmp/lan/rr.g6',1)
    rows.append((name,n,st,len(G),min(deg),max(deg),np.mean(np.array(aut)>1),cir.max(),cir.min(),rc.max(),lin.max(),lin.min(),rl.max(),np.mean(lin>rl.max()),np.mean(cir>rc.max())))
    print(rows[-1],flush=True)
import json; json.dump(rows,open('/tmp/lan/klasy.json','w'))

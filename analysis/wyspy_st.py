# Dla rodziny (s,t): uruchom silnik do glebokosci D i podaj wyspy przy kazdym d (z dokladnoscia do izomorfizmu).
import sys, subprocess, collections, time
sys.path.insert(0,'analysis')
from pierwsze_grafy import g6
from pynauty import Graph, certificate
f,s,t,Dmax=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4])
L=[l.strip() for l in open(f) if l.strip()]
G=[g6(l) for l in L]; n=len(G[0])
def cert(A): return certificate(Graph(n,adjacency_dict={v:[u for u in range(n) if A[v][u]] for v in range(n)}))
idx={cert(A):k for k,A in enumerate(G)}
print(f"rodzina ({s},{t}) n={n}: {len(G)} grafow",flush=True)
for D in range(int(sys.argv[5]) if len(sys.argv)>5 else 1,Dmax+1):
    t0=time.time()
    out=subprocess.run(['/tmp/silnik',s,t,str(D)],input="\n".join(L)+"\n",capture_output=True,text=True).stdout
    par=list(range(len(G)))
    def fd(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    nowe=0; cache={}
    for line in out.splitlines():
        p=line.split(); k=int(p[0]); key=(k,tuple(sorted(p[1:])))
        A=[r[:] for r in G[k]]
        for e in p[1:]:
            a,b=map(int,e.split('-')); A[a][b]=A[b][a]=1-A[a][b]
        c=cert(A)
        if c not in idx: nowe+=1; continue
        par[fd(k)]=fd(idx[c])
    comps=sorted(collections.Counter(fd(x) for x in range(len(G))).values(),reverse=True)
    print(f"  d<={D}: wysp {len(comps)} {comps[:10]}{'...' if len(comps)>10 else ''}  spoza katalogu: {nowe}  [{time.time()-t0:.0f}s]",flush=True)
    if len(comps)==1: break
# kim sa male wyspy?
from pynauty import autgrp
groups=collections.defaultdict(list)
for x in range(len(G)): groups[fd(x)].append(x)
for r,mem in sorted(groups.items(),key=lambda kv:-len(kv[1])):
    auts=[]
    for x in mem:
        A=G[x]; g=autgrp(Graph(n,adjacency_dict={v:[u for u in range(n) if A[v][u]] for v in range(n)}))
        auts.append(round(g[1]*10**g[2]))
    print(f"  wyspa {len(mem):4} grafow: |Aut| = {dict(sorted(collections.Counter(auts).items()))}")

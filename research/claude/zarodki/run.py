# Polowanie na zarodki (GitHub Actions). Losowe zarodki: k czystych odległości (k = 9…12) z losowymi kolorami na Z_n, reszta cięciw wolna.
# Dla każdego zarodka CaDiCaL z limitem; wypisuje „WYNIK n k status czas zarodek”, a przy SAT „GRAF n graph6” (sprawdzony brak K5).
import sys, itertools, random, subprocess, time, json
n,shard,hours=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); lim=30; h=n//2
E={}; c=0
for e in itertools.combinations(range(n),2): c+=1; E[e]=c
body=[]
for Q in itertools.combinations(range(n),5):
    vs=[E[p] for p in itertools.combinations(Q,2)]; body.append(' '.join(str(-v) for v in vs)+' 0'); body.append(' '.join(map(str,vs))+' 0')
body='\n'.join(body)+'\n'; nc=body.count('\n')
rng=random.Random(1000*n+shard); end=time.time()+hours*3600; cnt={}
def k5free(G):
    import networkx as nx
    return max(len(q) for q in nx.find_cliques(G))<5 and max(len(q) for q in nx.find_cliques(nx.complement(G)))<5
while time.time()<end:
    k=rng.choice([9,10,11,12]); seed={d:rng.randint(0,1) for d in rng.sample(range(1,h+1),k)}
    units=[f'{v if seed[min(j-i,n-j+i)] else -v} 0' for (i,j),v in E.items() if min(j-i,n-j+i) in seed]
    with open('/tmp/q.cnf','w') as f: f.write(f'p cnf {c} {nc+len(units)}\n'); f.write(body); f.write('\n'.join(units)+'\n')
    t=time.time()
    try: r=subprocess.run(['/tmp/cadical/build/cadical','-q','/tmp/q.cnf'],capture_output=True,text=True,timeout=lim).stdout
    except subprocess.TimeoutExpired: r=''
    st='SAT' if 's SATISFIABLE' in r else ('UNSAT' if 's UNSATISFIABLE' in r else 'TIMEOUT')
    cnt[(k,st)]=cnt.get((k,st),0)+1
    print('WYNIK',n,k,st,round(time.time()-t,1),json.dumps(sorted(seed.items())),flush=True)
    if st=='SAT':
        import networkx as nx
        m=set(int(x) for l in r.split('\n') if l.startswith('v') for x in l[2:].split() if int(x)>0)
        G=nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(e for e,v in E.items() if v in m)
        print('GRAF',n,k5free(G),nx.to_graph6_bytes(G,header=False).decode().strip(),flush=True)
print('PODSUMOWANIE',n,shard,json.dumps({f'{a}:{b}':v for (a,b),v in sorted(cnt.items())}))

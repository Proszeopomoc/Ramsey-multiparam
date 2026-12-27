# Sygnał po krawędziach: jak szybko „ciepło” wyrównuje się osobno w czerwonym i niebieskim kolorze.
# Miara: luka widmowa błądzenia losowego 1-|λ2| (większa = szybciej i równiej) i spójność algebraiczna Fiedlera.
import numpy as np, networkx as nx
G=[nx.to_numpy_array(nx.from_graph6_bytes(l.strip())) for l in open('/home/claude/ramsey-multiparam/data/r55_42some.g6','rb') if l.strip()]
n=42
def miary(A):
    out=[]
    for X in (A,1-A-np.eye(n)):
        d=X.sum(1); L=np.diag(d)-X; f=np.sort(np.linalg.eigvalsh(L))[1]
        P=X/np.sqrt(np.outer(d,d)); w=np.sort(np.abs(np.linalg.eigvalsh(P)))[::-1]; out+= [f,1-w[1]]
    return out  # fiedler_red, gap_red, fiedler_blue, gap_blue
def stat(name,M):
    M=np.array(M); fr=np.minimum(M[:,0],M[:,2]); gp=np.minimum(M[:,1],M[:,3])
    print(f'{name:28s} Fiedler(słabszy kolor) {fr.min():6.2f} {fr.mean():6.2f} {fr.max():6.2f} | luka(słabszy kolor) {gp.min():.3f} {gp.mean():.3f} {gp.max():.3f}')
    return fr,gp
rng=np.random.default_rng(5)
def gnp():
    A=np.triu((rng.random((n,n))<0.5).astype(float),1);return A+A.T
a=stat('328 grafów (5,5,42)',[miary(A) for A in G])
b=stat('losowe G(42,1/2)',[miary(gnp()) for _ in range(328)])
c=stat('losowe 21-regularne',[miary(nx.to_numpy_array(nx.random_regular_graph(21,n,seed=int(s)))) for s in range(328)])
# losowe o tych samych stopniach co graf (5,5,42): przestawianie krawędzi
d=[]
for i,A in enumerate(G):
    H=nx.from_numpy_array(A); nx.double_edge_swap(H,nswap=3000,max_tries=10**6,seed=i); d.append(miary(nx.to_numpy_array(H,nodelist=range(n))))
d=stat('te same stopnie, losowo',d)
print('ile losowych (te same stopnie) ma Fiedler ≥ najgorszy z 328:', (d[0]>=a[0].min()).mean())
print('ile losowych (21-reg) ma Fiedler ≥ najgorszy z 328:', (c[0]>=a[0].min()).mean())
print('luka: ile losowych (te same stopnie) ma lukę ≥ najgorszej z 328:', (d[1]>=a[1].min()).mean(), ' ≥ średniej z 328:', (d[1]>=a[1].mean()).mean())

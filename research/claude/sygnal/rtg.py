import numpy as np, networkx as nx, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
G=[nx.to_numpy_array(nx.from_graph6_bytes(l.strip())) for l in open('/home/claude/ramsey-multiparam/data/r55_42some.g6','rb') if l.strip()]
rng=np.random.default_rng(1)
def rnd():
    A=np.triu((rng.random((42,42))<0.5).astype(float),1);return A+A.T
R=[rnd() for _ in range(328)]
def S(A): return A-(1-A-np.eye(42))   # macierz Seidela: czerwone +1, niebieskie -1
def order(A):
    w,v=np.linalg.eigh(S(A)); a=np.arctan2(v[:,-1],v[:,-2]); return np.argsort(a)
def spec(A): return np.linalg.eigvalsh(S(A))
es=np.array([spec(A) for A in G]); er=np.array([spec(A) for A in R])
print('Seidel: max|λ| ekstremalne',np.abs(es).max(1).mean().round(2),'losowe',np.abs(er).max(1).mean().round(2))
print('rozrzut widma (std) ekstremalne',es.std(1).mean().round(3),'losowe',er.std(1).mean().round(3))
# ile energii w 2 najsilniejszych wektorach (miara „ukrytego okręgu”)
def top2(A): w=np.linalg.eigvalsh(S(A)); w2=np.sort(w**2)[::-1]; return w2[:2].sum()/w2.sum()
t_g=np.array([top2(A) for A in G]); t_r=np.array([top2(A) for A in R])
print('udział 2 najsilniejszych składowych: ekstremalne',t_g.min().round(3),t_g.mean().round(3),t_g.max().round(3),'losowe',t_r.min().round(3),t_r.mean().round(3),t_r.max().round(3))
fig,ax=plt.subplots(2,3,figsize=(12,8.6),dpi=110)
cm=matplotlib.colors.ListedColormap(['#2f6fd6','#ffffff','#d63a2f'])
def show(a,A,o,t):
    M=S(A)[np.ix_(o,o)]; a.imshow(M,cmap=cm,vmin=-1,vmax=1); a.set_title(t,fontsize=10); a.axis('off')
show(ax[0,0],G[41],np.arange(42),'Graf (5,5,42) nr 42: zwykła kolejność')
show(ax[0,1],G[41],order(G[41]),'Ten sam graf „prześwietlony”\n(kolejność z widma)')
show(ax[0,2],R[0],order(R[0]),'Losowy graf, ta sama metoda')
show(ax[1,0],G[0],order(G[0]),'Graf (5,5,42) nr 1, prześwietlony')
show(ax[1,1],G[200],order(G[200]),'Graf (5,5,42) nr 201, prześwietlony')
a=ax[1,2]; a.hist(er.ravel(),bins=60,alpha=.6,color='gray',density=True,label='losowe'); a.hist(es.ravel(),bins=60,alpha=.7,color='#d63a2f',density=True,label='328 grafów (5,5,42)'); a.legend(fontsize=8); a.set_title('Widmo („zdjęcie RTG”) wszystkich grafów',fontsize=10)
plt.tight_layout(); plt.savefig('rtg.png')

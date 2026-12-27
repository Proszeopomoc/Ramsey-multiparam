import numpy as np, networkx as nx, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
G=[nx.to_numpy_array(nx.from_graph6_bytes(l.strip())) for l in open('/home/claude/ramsey-multiparam/data/r55_42some.g6','rb') if l.strip()]
n=42; S=lambda A:A-(1-A-np.eye(n))
def ordered(A):
    M=S(A); w,v=np.linalg.eigh(M); o=np.argsort(np.arctan2(v[:,-1],v[:,-2])); return M[np.ix_(o,o)]
Ms=[ordered(A) for A in G]
all656=sum(Ms)+sum(-M+0 for M in Ms)  # graf + dopełnienie
print('656 nałożone wprost: max |średnia| =',np.abs(all656/656-np.diag(np.diag(all656/656))).max())
def prof(M):  # średni kolor w funkcji odległości na „zegarze”
    p=np.zeros(22);c=np.zeros(22)
    for i in range(n):
        for j in range(n):
            if i!=j: d=min(abs(i-j),n-abs(i-j)); p[d]+=M[i,j]; c[d]+=1
    return p[1:]/c[1:]
P=np.array([prof(M) for M in Ms])
# każdemu grafowi wybieramy kolor (graf lub dopełnienie) zgodny z grafem 1
ref=P[0]; sg=np.sign(P@ref); P=P*sg[:,None]
ref=Ms[0]
def best(M,s):
    M=M*s; best=(-1e9,None)
    for fl in (False,True):
        X=M[::-1,::-1] if fl else M
        for k in range(n):
            Y=np.roll(np.roll(X,k,0),k,1); sc=(Y*ref).sum()
            if sc>best[0]: best=(sc,Y)
    return best[1]
avg=sum(best(M,s) for M,s in zip(Ms,sg))/len(Ms)
print('profil średni (d=1..21):',np.round(P.mean(0),2))
print('zgodność między grafami (średnia |profil|):',np.abs(P.mean(0)).mean().round(3))
S41={1,5,8,12,13,14,17,18,19,20}
fig,ax=plt.subplots(1,3,figsize=(13,4.6),dpi=110)
ax[0].imshow(all656/656,cmap='bwr',vmin=-1,vmax=1);ax[0].set_title('Wszystkie 656 nałożone wprost\n(graf i dopełnienie się znoszą)',fontsize=10);ax[0].axis('off')
ax[1].imshow(avg,cmap='bwr',vmin=-1,vmax=1);ax[1].set_title('328 dopasowanych (obrót, odbicie,\nwybór koloru) i nałożonych',fontsize=10);ax[1].axis('off')
d=np.arange(1,22);ax[2].bar(d,P.mean(0),color=['#d63a2f' if x>0 else '#2f6fd6' for x in P.mean(0)])

ax[2].set_ylim(-1,1);ax[2].set_xlabel('odległość na zegarze');ax[2].set_title('Średni kolor wg odległości\n(czerwone słupki: graf; szare: losowe)',fontsize=10)
plt.tight_layout();plt.savefig('nalozenie.png')
rng=np.random.default_rng(2)
def rnd():
    A=np.triu((rng.random((n,n))<0.5).astype(float),1);return A+A.T
PR=[];
for _ in range(328):
    p=prof(ordered(rnd())); PR.append(p*np.sign(p@P.mean(0)))
PR=np.array(PR);print('losowe profil:',np.round(PR.mean(0),2));print('losowe zgodność:',np.abs(PR.mean(0)).mean().round(3))
ax[2].plot(d,PR.mean(0),'o-',color='gray',ms=3);plt.savefig('nalozenie.png')

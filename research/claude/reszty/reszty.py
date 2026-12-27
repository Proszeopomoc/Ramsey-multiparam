# 1) Tożsamość „całkowa”: R(s,t) = C(s+t−2, s−1) − Σ c(i,j)·[liczba ścieżek z (i,j) do (s,t)], c = reszta.
# 2) Przeszukanie prostych wzorów na resztę c(s,t) i test przewidywania.
import itertools, math
from collections import Counter
R={}
for t in range(1,20): R[(1,t)]=R[(t,1)]=1; R[(2,t)]=R[(t,2)]=t
for (s,t),v in {(3,3):6,(3,4):9,(3,5):14,(3,6):18,(3,7):23,(3,8):28,(3,9):36,(4,4):18,(4,5):25}.items(): R[(s,t)]=R[(t,s)]=v
c=lambda s,t: R[(s-1,t)]+R[(s,t-1)]-R[(s,t)]
def calka(s,t,cc):
    tot=math.comb(s+t-2,s-1)
    for i in range(3,s+1):
        for j in range(3,t+1):
            if (i,j) in cc: tot-=cc[(i,j)]*math.comb((s-i)+(t-j),s-i)
    return tot
cc={k:c(*k) for k in R if k[0]>=3 and k[1]>=3}
print('kontrola wzoru całkowego:',all(calka(s,t,cc)==R[(s,t)] for (s,t) in cc))
for x in (4,7):
    cc2=dict(cc); cc2[(5,5)]=x; print(f'  R(5,5) przy reszcie c(5,5)={x}: {calka(5,5,cc2)}; wkład reszt (3,4),(4,3): {2*1*math.comb(3,2)}, (4,5),(5,4): {2*7*1}')
# --- przeszukanie wzorów
known=[(s,t) for (s,t) in sorted(cc) if s<=t]
open_={(3,10):{5,6},(4,6):set(range(3,8)),(5,5):set(range(4,8))}
def feats(s,t,Ra,Rb):
    return {'s':s,'t':t,'s+t':s+t,'s*t':s*t,'t-s':t-s,'Ra':Ra,'Rb':Rb,'Ra+Rb':Ra+Rb,'par':int(Ra%2==0 and Rb%2==0),'min':min(Ra,Rb),'max':max(Ra,Rb),'C':math.comb(s+t-2,s-1),'s2':s*s,'t2':t*t}
def F(s,t):
    Ra=R.get((s-1,t)); Rb=R.get((s,t-1)); return feats(s,t,Ra,Rb)
FK={k:F(*k) for k in known}; FO={k:F(*k) for k in open_}
names=list(FK[known[0]].keys())
surv=[]
for f1,f2 in itertools.combinations_with_replacement(names,2):
    for a in range(-3,4):
        for b in range(-3,4):
            for k in (1,2,3,4,6):
                for c0 in range(-12,13):
                    g=lambda d:(a*d[f1]+(b*d[f2] if f2!=f1 else 0)+c0)//k
                    if all(g(FK[x])==cc[x] for x in known):
                        surv.append((f1,f2,a,b,k,c0,{o:g(FO[o]) for o in FO}))
print('wzorów zgodnych ze wszystkimi 9 dokładnymi resztami:',len(surv))
ok=[w for w in surv if all(w[6][o] in open_[o] for o in open_)]
print('…i zgodnych z granicami (3,10),(4,6),(5,5):',len(ok))
print('przewidywane R(5,5) przez te wzory:',Counter(50-w[6][(5,5)] for w in ok))
# test przewidywania: wybierz wzór na 8 punktach, przewiduj 9.
hits=0
for out in known:
    tr=[x for x in known if x!=out]; preds=Counter()
    for f1,f2 in itertools.combinations_with_replacement(names,2):
        for a in range(-3,4):
            for b in range(-3,4):
                for k in (1,2,3,4,6):
                    for c0 in range(-12,13):
                        g=lambda d:(a*d[f1]+(b*d[f2] if f2!=f1 else 0)+c0)//k
                        if all(g(FK[x])==cc[x] for x in tr): preds[g(FK[out])]+=1
    best=preds.most_common(1)[0] if preds else (None,0)
    print(f'  bez {out}: wzorów {sum(preds.values())}, najczęstsza przepowiednia reszty {best[0]} (prawda {cc[out]})')
    hits+= best[0]==cc[out]
print('trafione przepowiednie:',hits,'z',len(known))

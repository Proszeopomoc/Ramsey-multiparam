exec(open('/tmp/res/reszty.py').read().split("# --- przeszukanie wzorów")[0])
import itertools
from collections import Counter
known=[(s,t) for (s,t) in sorted(cc) if s<=t]
open_={(3,10):{5,6},(4,6):set(range(3,8)),(5,5):set(range(4,8))}
def F(s,t):
    Ra=R.get((s-1,t)); Rb=R.get((s,t-1))
    return {'s':s,'t':t,'s+t':s+t,'st':s*t,'Ra':Ra,'Rb':Rb,'par':int(Ra%2==0 and Rb%2==0),'Ra%3':Ra%3,'Rb%3':Rb%3,'Ra%4':Ra%4,'Rb%4':Rb%4,'(Ra+Rb)%4':(Ra+Rb)%4,'C':math.comb(s+t-2,s-1),'t2':t*t,'s2':s*s,'1':1}
FK={k:F(*k) for k in known}; FO={k:F(*k) for k in open_}
names=[n for n in FK[known[0]] if n!='1']
co=range(-2,3)
fits=[]
import numpy as np
X=lambda ks,fs:np.array([[FK[k][f] for f in fs] for k in ks])
y=np.array([cc[k] for k in known])
for fs in itertools.combinations(names,3):
    M=X(known,fs)
    for a in co:
        for b in co:
            for d in co:
                v=M@np.array([a,b,d])
                for k in (1,2,3,4):
                    # stała c0 dobrana: (v+c0)//k == y dla wszystkich
                    for c0 in range(-30,31):
                        if np.array_equal((v+c0)//k,y):
                            fits.append((fs,(a,b,d),k,c0))
print('wzorów 3-składnikowych zgodnych z 9 dokładnymi resztami:',len(fits))
pred=Counter(); okc=0
for fs,cf,k,c0 in fits:
    p={o:(sum(cf[i]*FO[o][fs[i]] for i in range(3))+c0)//k for o in FO}
    if all(p[o] in open_[o] for o in open_): okc+=1; pred[50-p[(5,5)]]+=1
print('zgodnych też z granicami (3,10),(4,6),(5,5):',okc,' przewidywane R(5,5):',dict(pred))

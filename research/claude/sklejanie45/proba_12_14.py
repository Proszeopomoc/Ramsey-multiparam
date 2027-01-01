import io,contextlib,time,random
with contextlib.redirect_stdout(io.StringIO()): from klej import *
random.seed(5); AA=A35(12); BB=czyt('r44_14.g6'); t=time.time(); w=Counter()
while time.time()-t<100:
    a=random.randrange(12); u=unsat(AA[a],random.choice(BB),None,('W1','W2','N2','N3','N4'),100000); w[u]+=1
print('12+14 przy n=27:',{str(k):v for k,v in w.items()},'na pare',round((time.time()-t)/sum(w.values()),2),'s')

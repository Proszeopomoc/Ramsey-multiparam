from sprawdz import *
print('\n=== DALEKO ===')
for n,f in REG.items():
    R,P,e=plansza(f,20)
    z2=[(s,t) for s in range(4,21) for t in range(s+1,21) if R[s,t]-R[s-1,t]<2*t-3]
    z3=[s for s in range(4,21) if R[s,s]-R[s-1,s]<2*s-3]
    Q,_,e=plansza(f,1500,3)
    br=next(((t,Q[3,t],round(sh0)) for t in range(4,1501) if (3,t) in Q and Q[3,t]>(sh0:=(t-1)/(((t-1)*log(t-1)-(t-1)+1)/(t-2)**2))+1),None)
    sp=next((t for t in range(4,1501) if (3,t) in Q and Q[3,t]-Q[3,t-1]<3),None)
    print(n,'przyrost w dol za maly:',z2[:5],z3[:5],'| wiersz 3: dzielenie przez 0',e,'lamie Shearera od',br,'przyrost<3 od',sp,'| R(3,t) dla 50,100,200:',[Q.get((3,t)) for t in(50,100,200)])

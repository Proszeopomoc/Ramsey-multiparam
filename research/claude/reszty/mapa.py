# Ładunki (reszty) c(s,t) = R(s−1,t) + R(s,t−1) − R(s,t) z oficjalnej tabeli (Radziszowski DS1.18, 2026; tabele Ia i Ib).
L={};U={}
def put(s,t,lo,hi): L[(s,t)]=L[(t,s)]=lo; U[(s,t)]=U[(t,s)]=hi
for t in range(1,13): put(1,t,1,1); put(2,t,t,t)
for t,v in zip(range(3,13),[(6,6),(9,9),(14,14),(18,18),(23,23),(28,28),(36,36),(40,41),(47,50),(53,59)]): put(3,t,*v)
for t,v in zip(range(4,11),[(18,18),(25,25),(36,40),(49,58),(59,79),(73,105),(92,135)]): put(4,t,*v)
for t,v in zip(range(5,11),[(43,46),(59,85),(80,133),(101,193),(133,282),(149,381)]): put(5,t,*v)
for t,v in zip(range(6,11),[(102,160),(115,270),(134,423),(183,651),(204,944)]): put(6,t,*v)
print('s,t | ładunek możliwy [min,max] | ładunek wymuszony samymi oficjalnymi górnymi granicami (Ua+Ub−U)')
rows=[]
for s in range(3,7):
    for t in range(s,13):
        if (s,t) not in L or (s-1,t) not in L or (s,t-1) not in L: continue
        cmin=max(0,L[(s-1,t)]+L[(s,t-1)]-U[(s,t)]); cmax=U[(s-1,t)]+U[(s,t-1)]-L[(s,t)]
        par= 1 if (L[(s-1,t)]==U[(s-1,t)] and L[(s,t-1)]==U[(s,t-1)] and L[(s-1,t)]%2==0 and L[(s,t-1)]%2==0) else 0
        cmin=max(cmin,par)
        wym=U[(s-1,t)]+U[(s,t-1)]-U[(s,t)]
        rows.append((s,t,cmin,cmax,wym)); print(f'({s},{t}): [{cmin},{cmax}]  | {wym}')
import json; json.dump(rows,open('mapa.json','w'))

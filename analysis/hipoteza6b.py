# How much room does counting leave above each assumed value?  Keep the hypothesis for
# all smaller families, lift it for R(6,t) itself, and find where the sieve stops.
import sys; sys.argv=['x']
exec(open('hipoteza6.py').read().split('out={}')[0])
import json
up={(6,3):18,(6,4):40,(6,5):85,(6,6):160,(6,7):270,(6,8):423,(6,9):651}   # known upper bounds (survey)
res={}
for t in [3,4,5,6,7,8,9]:
    saved=L.get((min(6,t),max(6,t)))
    key=(min(6,t),max(6,t)); L.pop(key,None)
    E.cache_clear()
    m=saved-1
    while E(6,t,m) is not None: m+=1
    L[key]=saved; E.cache_clear()
    res[f"R(6,{t})"]=dict(assumed=saved, sieve_allows_up_to=m-1, sieve_bound=m, known_upper=up[(6,t)])
    print(f"R(6,{t}): assumed {saved} | counting alone (with the other assumed values) allows graphs up to {m-1} vertices -> R(6,{t}) <= {m} | known upper bound {up[(6,t)]}",flush=True)
json.dump(res,open('../results/hipoteza6b.json','w'),indent=1)

# Czy da się poprawić najwyżej k krawędzi zegara S na 43, tak by nie było żadnej jednokolorowej K5?
import sys, itertools
from pysat.card import CardEnc, EncType
n=43;S={1,2,3,6,8,9,10,12,14,17,21};k=int(sys.argv[1])
d=lambda a,b:min(abs(a-b),n-abs(a-b))
V={};c=0
for e in itertools.combinations(range(n),2): c+=1;V[e]=c
red={e:(d(*e) in S) for e in V}
lit=lambda e: V[e] if not red[e] else -V[e]   # literał „krawędź jest czerwona po poprawce” zapisany przez zmienną flip f_e: czerwona = red XOR f
cl=[]
for q in itertools.combinations(range(n),5):
    es=list(itertools.combinations(q,2))
    # nie wszystkie czerwone: OR over e of (krawędź niebieska) ; niebieska ⇔ (red and f) or (not red and not f)
    cl.append([ (V[e] if red[e] else -V[e]) for e in es])   # niebieska po poprawce
    cl.append([ (-V[e] if red[e] else V[e]) for e in es])   # czerwona po poprawce
card=CardEnc.atmost(lits=list(V.values()),bound=k,top_id=c,encoding=EncType.seqcounter)
cl+=card.clauses
with open(sys.argv[2],'w') as o:
    o.write(f'p cnf {card.nv} {len(cl)}\n'); o.write(''.join(' '.join(map(str,x))+' 0\n' for x in cl))

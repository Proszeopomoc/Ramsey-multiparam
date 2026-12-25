# Szukamy grafu G bez K6, w którym KAŻDE ułożenie w R^3 ma dwa spleciona rozłączne trójkąty.
# Kryterium wystarczające (jak u Conwaya–Gordona): λ(G) = Σ lk mod 2 po parach rozłącznych trójkątów.
# λ jest niezmiennikiem, gdy dla każdej pary rozłącznych krawędzi e,f liczba par trójkątów (T1∋e, T2∋f, rozłącznych) jest parzysta.
# Wtedy liczymy λ w jednym ułożeniu prostoliniowym (krzywa momentów); λ=1 => G wymusza splot trójkątów.
import itertools, sys, random
from fractions import Fraction
def pos(n): return [(t, t*t, t*t*t) for t in range(1,n+1)]
def sub(a,b): return (a[0]-b[0],a[1]-b[1],a[2]-b[2])
def dot(a,b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def cr(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def seg_tri(p,q,A,B,C):
    # czy odcinek pq przecina trójkąt ABC (ogólne położenie, liczby całkowite)
    nrm=cr(sub(B,A),sub(C,A)); dp=dot(nrm,sub(p,A)); dq=dot(nrm,sub(q,A))
    if (dp>0)==(dq>0) or dp==0 or dq==0: return False
    # punkt przecięcia X = p + t(q-p), t=dp/(dp-dq); sprawdź po tej samej stronie krawędzi
    t=Fraction(dp,dp-dq); X=tuple(p[i]+t*(q[i]-p[i]) for i in range(3))
    s=[dot(cr(sub(V,U),sub(X,U)),nrm) for U,V in ((A,B),(B,C),(C,A))]
    return all(x>0 for x in s) or all(x<0 for x in s)
def lk2(P,T1,T2):
    A,B,C=(P[v] for v in T1); c=0
    for u,v in ((T2[0],T2[1]),(T2[1],T2[2]),(T2[2],T2[0])):
        c+=seg_tri(P[u],P[v],A,B,C)
    return c%2
def analyze(n,E):
    Es=set(E); adj={v:set() for v in range(n)}
    for a,b in E: adj[a].add(b); adj[b].add(a)
    tri=[t for t in itertools.combinations(range(n),3) if all(tuple(sorted(x)) in Es for x in itertools.combinations(t,2))]
    pairs=[(s,t) for s,t in itertools.combinations(tri,2) if not set(s)&set(t)]
    if not pairs: return None
    # niezmienniczość
    from collections import Counter
    N=Counter()
    for s,t in pairs:
        for e in itertools.combinations(s,2):
            for f in itertools.combinations(t,2):
                N[frozenset((e,f))]+=1
    if any(v%2 for v in N.values()): return 'nie-niezm'
    P=pos(n)
    lam=sum(lk2(P,s,t) for s,t in pairs)%2
    return lam
def has_k6(n,Es):
    return any(all(tuple(sorted(x)) in Es for x in itertools.combinations(S,2)) for S in itertools.combinations(range(n),6))
if __name__=='__main__':
    # kontrola: K6
    K6=list(itertools.combinations(range(6),2)); print('K6 λ =',analyze(6,K6))
    found=[]
    for n,maxmiss in ((7,7),(8,6),(9,5)):
        all_e=list(itertools.combinations(range(n),2)); cnt=0; inv=0
        for k in range(1,maxmiss+1):
            for miss in itertools.combinations(all_e,k):
                if miss[0]!=(0,1): continue   # bez straty ogólności: brak krawędzi 01 (redukuje symetrie)
                E=[e for e in all_e if e not in miss]; Es=set(E)
                if has_k6(n,Es): continue
                cnt+=1; r=analyze(n,E)
                if r in (0,1): inv+=1
                if r==1: found.append((n,miss)); print('ZNALEZIONO n=%d brak=%s'%(n,miss),flush=True); break
            if found and found[-1][0]==n: break
        print(f'n={n}: grafów bez K6 sprawdzono {cnt}, z niezmiennikiem {inv}',flush=True)
